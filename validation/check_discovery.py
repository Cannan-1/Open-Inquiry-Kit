"""Check CLI-native discovery without a model request. Run against an installed project."""
import argparse
import json
import subprocess
import signal
from pathlib import Path

def main(project):
    child = subprocess.Popen(["codex","app-server","--listen","stdio://"], cwd=project, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    def send(obj):
        child.stdin.write(json.dumps(obj)+"\n")
        child.stdin.flush()
    def receive(req):
        while line := child.stdout.readline():
            obj=json.loads(line)
            if obj.get("id")==req:
                if "error" in obj: raise RuntimeError(obj["error"])
                return obj["result"]
        raise RuntimeError("server closed")
    def expired(*_):
        raise TimeoutError("app-server did not respond")
    signal.signal(signal.SIGALRM,expired)
    signal.alarm(20)
    try:
        send({"method":"initialize","id":1,"params":{"clientInfo":{"name":"local-skill-check","version":"1"}}})
        receive(1)
        send({"method":"initialized"})
        send({"method":"skills/list","id":2,"params":{"cwds":[str(project)],"forceReload":True}})
        entries=receive(2)["data"]
        match=[s for row in entries for s in row["skills"] if s["name"]=="open-inquiry" and s["enabled"] and Path(s["path"]).resolve()==project/".agents/skills/open-inquiry/SKILL.md"]
        if len(match)!=1: raise RuntimeError("enabled local skill not uniquely found")
        print(json.dumps({k:match[0].get(k) for k in ("name","path","scope","enabled")},indent=2))
    finally:
        signal.alarm(0)
        child.terminate()
        try: child.wait(timeout=3)
        except subprocess.TimeoutExpired:
            child.kill()
            child.wait()
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("project",type=Path)
    main(p.parse_args().project.resolve())
