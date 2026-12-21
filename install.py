#!/usr/bin/env python3
"""Install or upgrade the project-local open-inquiry skill. Python 3.10+, no network."""
import argparse
from pathlib import Path
import shutil
import tempfile


def tree_contents(tree):
    return {
        p.relative_to(tree).as_posix(): p.read_bytes()
        for p in sorted(tree.rglob("*"))
        if p.is_file() and "__pycache__" not in p.parts
    }


def summarize_diff(src_map, dest_map):
    added = sorted(set(src_map) - set(dest_map))
    removed = sorted(set(dest_map) - set(src_map))
    changed = sorted(k for k in set(src_map) & set(dest_map) if src_map[k] != dest_map[k])
    lines = []
    for path in added:
        lines.append(f"  + {path} (new in kit)")
    for path in removed:
        lines.append(f"  - {path} (only in target)")
    for path in changed:
        lines.append(f"  ~ {path} (modified)")
    return lines


def atomic_copy(src, dest):
    parent = dest.parent
    parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=parent) as staging:
        candidate = Path(staging) / src.name
        shutil.copytree(src, candidate, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        if dest.exists():
            backup = Path(staging) / f"{src.name}.old"
            dest.rename(backup)
            try:
                candidate.rename(dest)
            except Exception:
                backup.rename(dest)
                raise
        else:
            candidate.rename(dest)


def install(project, target_subdir=".agents/skills", with_card=False, upgrade=False, diff_only=False, lang="en"):
    target = Path(target_subdir)
    if target.is_absolute() or ".." in target.parts:
        raise SystemExit(f"--target must be a project-relative path without '..': {target_subdir}")
    kit_root = Path(__file__).resolve().parent
    src = kit_root / "skills" / "open-inquiry"
    project_root = project.resolve()
    if not diff_only:
        project_root.mkdir(parents=True, exist_ok=True)
    dest = project_root / target_subdir / src.name
    if not dest.resolve().is_relative_to(project_root) or dest.is_symlink() or dest.resolve() == src.resolve():
        raise SystemExit("Use a separate target inside the research project.")
    src_map = tree_contents(src)

    if dest.exists():
        if not dest.is_dir():
            raise SystemExit(f"Target exists and is not a directory: {dest}")
        dest_map = tree_contents(dest)
        if src_map == dest_map:
            print(f"Already up to date: {dest}")
            if diff_only:
                return
        else:
            diff_lines = summarize_diff(src_map, dest_map)
            if diff_only:
                print(f"Differences between kit and {dest}:")
                print("\n".join(diff_lines))
                return
            if not upgrade:
                details = "\n".join(diff_lines)
                raise SystemExit(
                    f"Existing skill differs: {dest}\n{details}\n"
                    "Re-run with --diff to inspect or --upgrade to replace safely."
                )
            atomic_copy(src, dest)
            print(f"Upgraded: {dest}")
    else:
        if diff_only:
            print(f"Not installed yet: {dest}")
            return
        atomic_copy(src, dest)
        print(f"Installed: {dest}")

    if with_card:
        card_dest = project_root / "problem-card.md"
        card_src = src / "assets" / ("problem-card.template.zh-CN.md" if lang == "zh" else "problem-card.template.md")
        if card_dest.exists():
            print(f"Kept existing problem card: {card_dest}")
        else:
            shutil.copy2(card_src, card_dest)
            print(f"Created problem card template: {card_dest}")

    print("\nNext steps:")
    print(f"  1. Edit {project_root / 'problem-card.md'} with your open problem, hard conditions, and budget.")
    print(f"  2. cd {project_root}")
    print("  3. Launch your research client and send:")
    print("     Use $open-inquiry to investigate and deliver per problem-card.md. Begin execution.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Target research project directory.")
    parser.add_argument("--target", default=".agents/skills",
                        help="Project-relative skills directory (default: .agents/skills; path-compatible option e.g. .claude/skills).")
    parser.add_argument("--with-card", action="store_true",
                        help="Copy the structured problem-card.md template into the project if absent.")
    parser.add_argument("--upgrade", action="store_true",
                        help="Atomically upgrade an existing differing open-inquiry installation.")
    parser.add_argument("--diff", action="store_true",
                        help="Show file differences against an existing installation without modifying files.")
    parser.add_argument("--lang", choices=["en", "zh"], default="en",
                        help="Template language used by --with-card (default: en).")
    args = parser.parse_args()
    install(
        args.project,
        target_subdir=args.target,
        lang=args.lang,
        with_card=args.with_card,
        upgrade=args.upgrade,
        diff_only=args.diff,
    )


if __name__ == "__main__":
    main()
