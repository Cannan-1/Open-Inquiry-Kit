"""Calculate the curves in the writing example from the archived rates."""
import json
import math
from pathlib import Path
from fractions import Fraction
import numpy as np

HERE = Path(__file__).resolve().parent


def spectrum(a):
    n = len(a)
    delta = np.roll(np.eye(n), -1, axis=0) - np.eye(n)
    h = delta.T @ np.diag(a) @ delta
    lam, v = np.linalg.eigh(h)
    u = np.exp(2j * np.pi * np.arange(n) / n)
    weights = np.abs(v.T @ u) ** 2 / n
    return lam[1:], weights[1:]


def plot():
    record = json.loads((HERE.parent / "validation/transfer/inquiry/first-check-output.json").read_bytes())
    a = [float(Fraction(x)) for x in record["profile_zero_based"]]
    lam, weights = spectrum(a)
    n = len(a)
    m = 4 * math.sin(math.pi / n) ** 2
    corr = lambda t: float(weights @ np.exp(-lam * t))
    assert n == 8 and sum(a) == 8
    assert abs(lam[0] - record["gap"]) < 1e-12
    assert abs(lam @ weights - m) < 1e-12
    assert abs(corr(0)-1) < 1e-12 and round(corr(10), 3) == .388
    assert round(math.exp(-m*10), 4) == .0029 and round(100*weights[0]) == 43
    assert round(1/lam[0], 2) == 100.38 and round(1/m, 2) == 1.71
    print(f"mean={m:.10f} gap={lam[0]:.11f} ratio={m/lam[0]:.5f} slow weight={weights[0]:.8f}")
    ink, blue = "#141414", "#274d73"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="662" height="177" viewBox="0 0 662 177">']
    def line(x,y,u,v,stroke=ink,width=1,dash=""):
        svg.append(f'<path d="M{x:.2f},{y:.2f}L{u:.2f},{v:.2f}" stroke="{stroke}" stroke-width="{width}" fill="none" stroke-dasharray="{dash or "none"}"/>')
    def dot(x,y,r,col,fill):
        svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" stroke="{col}" stroke-width="1.25" fill="{fill}"/>')
    def text(x,y,s,size=13,alignment="middle",color=ink,style="normal"):
        svg.append(f'<text x="{x}" y="{y}" text-anchor="{alignment}" font-family="Calibri,DengXian,sans-serif" font-style="{style}" font-size="{size}" fill="{color}">{s}</text>')
    for cx, split in [(55,False),(182,True)]:
        pts=[(cx+44*math.cos(-3*math.pi/8+i*math.pi/4),74+44*math.sin(-3*math.pi/8+i*math.pi/4)) for i in range(8)]
        for i,q in enumerate(pts):
            weak=split and a[i]<.5
            line(*q,*pts[(i+1)%8],blue if split else ink,1.8 if weak else 2.7,"4,4" if weak else "")
        for q in pts:
            dot(*q,3.65,blue if split else ink,"white")
        text(cx,79,"1.33" if split else "1",15,color=blue if split else ink)
        if split:
            text(cx,23,"0.01",13,color=blue)
            text(cx,140,"0.01",13,color=blue)
        text(cx,161,"两条慢边" if split else "均匀环",13,color=blue if split else ink)
    left, right, top, bottom=293,560,15,141
    def xy(t,val):
        return left+(right-left)*t/10,bottom-(bottom-top)*val
    for value in [0,.25,.5,.75,1]:
        x,y=xy(0,value)
        line(x,y,right,y,"#d3d3d3",.8)
        text(left-7,round(y+4,1),f"{value:g}",13,"end")
    line(left,top,left,bottom)
    line(left,bottom,right,bottom)
    for t in range(0,11,2):
        x,y=xy(t,0)
        line(x,y,x,y+4)
        text(round(x,1),y+17,str(t))
    text(left-24,top+4,"C(t)",14,"end",ink,"italic")
    text((left+right)/2,173,"时间 t",13)
    for fn,col,label in [(corr,blue,"两条慢边"),(lambda t:math.exp(-m*t),ink,"均匀环")]:
        points=" ".join("%.3f,%.3f"%xy(t/32,fn(t/32)) for t in range(321))
        svg.append(f'<polyline points="{points}" fill="none" stroke="{col}" stroke-width="2.2"/>')
        x,y=xy(10,fn(10))
        dot(x,y,2.2,col,col)
        text(right+9,round(y+4,2),label,13,"start",col)
    svg.append("</svg>")
    return "\n".join(svg)+"\n"


if __name__ == "__main__":
    (HERE / "correlation.svg").write_text(plot(), encoding="utf-8", newline="\n")
