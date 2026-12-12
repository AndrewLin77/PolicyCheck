"""Build a compact Tracker Radar index (one JSON file) from DuckDuckGo's tracker-radar repo.

The full repo is 12+ GB and one file name (domains/FR/com3.edgekey.net.json) cannot be checked
out on Windows, because COM3 is a reserved device name. This script therefore reads the files
straight from git objects when no checkout exists, and keeps only the fields the pipeline needs.

Get the data (only the US domains and the entities, about 80 MB):

    git clone --depth 1 --filter=blob:none --sparse \
        https://github.com/duckduckgo/tracker-radar.git data/raw/tracker_radar/tracker-radar
    cd data/raw/tracker_radar/tracker-radar
    git sparse-checkout set domains/US entities
    git backfill --sparse          # Git 2.49+: downloads just those files

Then:

    python scripts/build_tracker_index.py      # -> data/processed/tracker_radar/index_US.json
"""
import argparse
import json
import subprocess
import threading
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/duckduckgo/tracker-radar"


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True,
                          text=True, encoding="utf-8").stdout


def iter_git_files(repo: Path, prefixes: list[str]):
    """(path, parsed JSON) for every .json file under the prefixes at HEAD, read from git objects."""
    entries = []
    for line in _git(repo, "ls-tree", "-r", "HEAD", "--", *prefixes).splitlines():
        meta, path = line.split("\t", 1)
        _, kind, oid = meta.split()
        if kind == "blob" and path.endswith(".json"):
            entries.append((oid, path))
    proc = subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def feed():  # write in a thread so a full stdout pipe cannot block us
        for oid, _ in entries:
            proc.stdin.write(f"{oid}\n".encode())
        proc.stdin.close()

    threading.Thread(target=feed, daemon=True).start()
    for _, path in entries:
        header = proc.stdout.readline().decode().split()
        if len(header) < 3 or header[1] != "blob":
            raise RuntimeError(f"cannot read {path} from git ({' '.join(header)}); run `git backfill --sparse`")
        body = proc.stdout.read(int(header[2]))
        proc.stdout.read(1)  # trailing newline
        yield path, json.loads(body)
    proc.wait()


def iter_dir_files(repo: Path, prefixes: list[str]):
    for prefix in prefixes:
        for path in sorted((repo / prefix).glob("*.json")):
            yield f"{prefix}/{path.name}", json.loads(path.read_text(encoding="utf-8"))


def build(repo: Path, region: str) -> dict:
    prefixes = [f"domains/{region}", "entities"]
    checked_out = (repo / prefixes[0]).is_dir() and any((repo / prefixes[0]).glob("*.json"))
    files = iter_dir_files(repo, prefixes) if checked_out else iter_git_files(repo, prefixes)

    domains, entities = {}, {}
    for path, d in files:
        if path.startswith("domains/"):
            owner = d.get("owner") or {}
            domains[d["domain"]] = {
                "owner": owner.get("name") or None,             # legal entity, e.g. "Google LLC"
                "categories": sorted(d.get("categories") or []),
                "prevalence": d.get("prevalence", 0.0),         # share of crawled sites loading it
                "sites": d.get("sites", 0),
                "fingerprinting": d.get("fingerprinting", 0),   # 0-3
                "cookies": d.get("cookies", 0.0),
            }
        else:
            entities[d["name"]] = {"display_name": d.get("displayName") or d["name"],
                                   "domains": sorted(d.get("properties") or [])}

    source = {"repo": REPO_URL, "region": region,
              "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    if (repo / ".git").exists():
        commit, date = _git(repo, "log", "-1", "--format=%H %cs").split()
        source.update(commit=commit, commit_date=date)
    return {"source": source, "domains": domains, "entities": entities}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default=ROOT / "data/raw/tracker_radar/tracker-radar", type=Path)
    ap.add_argument("--region", default="US")
    ap.add_argument("--out", default=None, type=Path)
    args = ap.parse_args()
    out = args.out or ROOT / f"data/processed/tracker_radar/index_{args.region}.json"

    index = build(args.repo, args.region)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(index, separators=(",", ":"), sort_keys=True), encoding="utf-8")
    n_cat = sum(bool(d["categories"]) for d in index["domains"].values())
    print(f"{len(index['domains'])} domains ({n_cat} with categories), {len(index['entities'])} entities "
          f"-> {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out} ({out.stat().st_size / 2**20:.1f} MB)")


if __name__ == "__main__":
    main()
