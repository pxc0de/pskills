#!/usr/bin/env python3
"""Copy third-party skills into plugins/<plugin>/vendor/<upstream>/ from vendor.toml.

For each upstream this fetches only the listed paths at the pinned commit,
replaces the vendored copy, applies the recorded patches, copies the upstream
licence and writes NOTICE.md. Re-running it with no changes to vendor.toml
produces no diff, so `git diff` after a commit bump shows exactly what changed
upstream.

Usage: scripts/sync_vendor.py [--check]
  --check  exit 1 if the vendored files differ from what vendor.toml produces
"""

from __future__ import annotations

import argparse
import filecmp
import shutil
import subprocess
import sys
import tempfile
import tomllib
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

REPO = Path(__file__).resolve().parent.parent
MANIFEST = REPO / "vendor.toml"


@dataclass(frozen=True)
class Upstream:
    id: str
    repo: str
    commit: str
    author: str
    license: str
    license_file: str
    root: str = ""
    note: str = ""


@dataclass(frozen=True)
class Copy:
    plugin: str
    upstream: str
    src: str
    dest: str


@dataclass(frozen=True)
class Patch:
    plugin: str
    upstream: str
    path: str
    old: str
    new: str
    why: str


def load() -> tuple[dict[str, Upstream], list[Copy], list[Patch]]:
    data = tomllib.loads(MANIFEST.read_text())
    upstreams = {u["id"]: Upstream(**u) for u in data["upstream"]}
    copies: list[Copy] = []
    for entry in data["copy"]:
        if entry["upstream"] not in upstreams:
            raise SystemExit(f"vendor.toml: copy names unknown upstream {entry['upstream']!r}")
        srcs = entry["src"] if isinstance(entry["src"], list) else [entry["src"]]
        if "dest" in entry and len(srcs) != 1:
            raise SystemExit(f"vendor.toml: `dest` needs exactly one `src` ({entry['upstream']})")
        for src in srcs:
            if "dest" in entry:
                dest = entry["dest"]
            elif entry.get("flatten"):
                dest = f"skills/{PurePosixPath(src).name}"
            else:
                dest = src
            copies.append(Copy(entry["plugin"], entry["upstream"], src, dest))
    patches = [Patch(**p) for p in data.get("patch", [])]
    return upstreams, copies, patches


def git(*args: str, cwd: Path) -> None:
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True)


def fetch(upstream: Upstream, paths: list[str], into: Path) -> Path:
    """Sparse, blobless fetch of `paths` at the pinned commit. Returns the upstream root."""
    full = [f"{upstream.root}/{p}" if upstream.root else p for p in paths]
    full.append(upstream.license_file)
    git("init", "-q", cwd=into)
    git("remote", "add", "origin", f"https://github.com/{upstream.repo}.git", cwd=into)
    git("sparse-checkout", "set", "--no-cone", *(f"/{p}" for p in full), cwd=into)
    git("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", upstream.commit, cwd=into)
    git("checkout", "-q", "FETCH_HEAD", cwd=into)
    for p in full:
        if not (into / p).exists():
            raise SystemExit(f"{upstream.repo}@{upstream.commit[:7]}: missing {p}")
    return into / upstream.root if upstream.root else into


def notice(upstream: Upstream, copies: list[Copy], patches: list[Patch]) -> str:
    url = f"https://github.com/{upstream.repo}"
    lines = [
        f"# {upstream.id}",
        "",
        f"The files in this folder are copied from [{upstream.repo}]({url}) by {upstream.author},",
        f"at commit [`{upstream.commit[:7]}`]({url}/tree/{upstream.commit}). They are licensed under",
        f"{upstream.license}, and the full licence is in `LICENSE` in this folder. All credit for",
        "them goes to their authors. This repository's own MIT licence does not cover them.",
        "",
        *([upstream.note, ""] if upstream.note else []),
        "| Upstream path | Path here |",
        "| --- | --- |",
    ]
    root = f"{upstream.root}/" if upstream.root else ""
    lines += [f"| `{root}{c.src}` | `{c.dest}` |" for c in copies]
    lines += ["", "## Changes from upstream", ""]
    if patches:
        lines += [f"- `{p.path}`: {p.why}" for p in patches]
    else:
        lines.append("None. The files are byte-for-byte copies.")
    lines += ["", "Run `scripts/sync_vendor.py` to refresh these files. Do not edit them by hand.", ""]
    return "\n".join(lines)


def build(out: Path) -> None:
    upstreams, copies, patches = load()
    groups: dict[tuple[str, str], list[Copy]] = {}
    for c in copies:
        groups.setdefault((c.plugin, c.upstream), []).append(c)

    for (plugin, uid), group in sorted(groups.items()):
        upstream = upstreams[uid]
        target = out / "plugins" / plugin / "vendor" / uid
        with tempfile.TemporaryDirectory() as tmp:
            root = fetch(upstream, [c.src for c in group], Path(tmp))
            for c in group:
                src, dest = root / c.src, target / c.dest
                dest.parent.mkdir(parents=True, exist_ok=True)
                if src.is_dir():
                    shutil.copytree(src, dest, symlinks=False)
                else:
                    shutil.copy2(src, dest)
            shutil.copy2(Path(tmp) / upstream.license_file, target / "LICENSE")

        mine = [p for p in patches if (p.plugin, p.upstream) == (plugin, uid)]
        for p in mine:
            f = target / p.path
            text = f.read_text()
            if text.count(p.old) != 1:
                raise SystemExit(f"patch no longer applies to {plugin}/{uid}/{p.path}; update vendor.toml")
            f.write_text(text.replace(p.old, p.new))
        (target / "NOTICE.md").write_text(notice(upstream, group, mine))
        print(f"{plugin}/vendor/{uid}: {len(group)} path(s) at {upstream.commit[:7]}")


def same_tree(a: Path, b: Path) -> bool:
    cmp = filecmp.dircmp(a, b)
    if cmp.left_only or cmp.right_only or cmp.funny_files:
        return False
    _, mismatch, errors = filecmp.cmpfiles(a, b, cmp.common_files, shallow=False)
    return not mismatch and not errors and all(same_tree(a / d, b / d) for d in cmp.common_dirs)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="fail if vendored files are out of date")
    args = parser.parse_args()

    with tempfile.TemporaryDirectory() as tmp:
        build(Path(tmp))
        plugins = {p.parent.parent.name for p in Path(tmp).glob("plugins/*/vendor/*")}
        for plugin in sorted(plugins):
            fresh = Path(tmp) / "plugins" / plugin / "vendor"
            current = REPO / "plugins" / plugin / "vendor"
            if args.check:
                if not current.exists() or not same_tree(fresh, current):
                    print(f"plugins/{plugin}/vendor is out of date; run scripts/sync_vendor.py", file=sys.stderr)
                    return 1
            else:
                shutil.rmtree(current, ignore_errors=True)
                shutil.copytree(fresh, current)
    return 0


if __name__ == "__main__":
    sys.exit(main())
