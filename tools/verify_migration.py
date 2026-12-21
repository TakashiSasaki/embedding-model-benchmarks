"""Compare the 40 projected commits with an independent local copy of their source."""
import argparse
import csv
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
CATALOGS = {"experiments/README.md", "experiments/registry.json"}
ANCHOR = "bdcd75266ad4b9d1ab5f2b188b86515b8ed65034"


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def info(root, commit):
    header, message = git(root, "cat-file", "commit", commit).split(b"\n\n", 1)
    return [s for s in header.splitlines() if s.startswith((b"author ", b"committer "))], message


def files(root, commit, prefixes=()):
    content = git(root, "ls-tree", "-r", "-z", commit, "--", *prefixes)
    result = {}
    for line in content.split(b"\0"):
        if line:
            obj, path = line.split(b"\t", 1)
            result[path.decode("utf-8")] = obj
    return result


def verify(source):
    with (ROOT / "docs/commit-map.tsv").open(encoding="utf-8", newline="") as data:
        rows = list(csv.DictReader(data, delimiter="\t"))
    assert len(rows) == 40 and rows[-1]["original_commit"] == ANCHOR
    imported = rows[-1]["embedding_commit"]
    assert git(ROOT, "rev-list", "--reverse", imported).decode().splitlines() == [
        r["embedding_commit"] for r in rows
    ]
    ancestry = git(source, "rev-list", "--reverse", ANCHOR).decode().splitlines()
    assert [rev for rev in ancestry if rev in {r["original_commit"] for r in rows}] == [
        r["original_commit"] for r in rows
    ]
    # Narrow source queries to embedding folders; exclude unrelated parts of period 004.
    paths = files(ROOT, imported).keys() - CATALOGS
    roots = sorted({"/".join(p.split("/")[:2]) if p.startswith((
        "runs/", "reports/", "datasets/", "serving/", "integrations/", "benchmarks/",
        "experiments/period-01", "experiments/period-009/"
    )) else p for p in paths})
    for row in rows:
        old, new = row["original_commit"], row["embedding_commit"]
        assert info(source, old) == info(ROOT, new), old
        kept = files(ROOT, new)
        assert len(kept) == int(row["tracked_files"]), old
        for name in CATALOGS:
            kept.pop(name)
        original = files(source, old, roots)
        assert original == kept, (old, sorted(original.items() ^ kept.items())[:3])
    runs = {p.split("/")[1] for p in kept if p.startswith("runs/")}
    assert len(runs) == 20 and len(kept) == 2194
    print(f"{len(rows)} commits verified, including {len(kept)} files in the last source snapshot")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Local path to the original Git repository")
    verify(parser.parse_args().source)
