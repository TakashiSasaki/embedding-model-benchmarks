"""Build the two embedding indexes without rewriting individual reports or run evidence."""
import argparse
from html import escape
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from local_llm_benchmarks.study import load, validate_run


def catalogue(base, entries):
    def link(path, label):
        if not path.is_file():
            raise FileNotFoundError(path)
        href = Path(os.path.relpath(path, base)).as_posix()
        return f'<a href="{escape(href)}">{escape(label)}</a>'

    rows = []
    for folder, manifest in entries:
        summary = folder / "summary.json"
        outcome = load(summary).get("outcome") if summary.exists() else None
        report = ROOT / manifest["report"] if manifest.get("report") else ROOT / "reports" / folder.name / "index.html"
        primary = report if report.is_file() else summary if summary.is_file() else folder / "manifest.json"
        actions = [link(folder / "manifest.json", "定義")]
        if summary.is_file():
            actions.append(link(summary, "集計"))
        kind = {"measurement": "測定", "replay": "再解析", "imported": "取り込み"}[manifest["kind"]]
        status = escape(manifest["status"])
        if outcome:
            status += " / " + escape(str(outcome))
        rows.append(
            f'<tr><td>{escape(manifest["period"])}</td><td>{kind}</td>'
            f'<td>{link(primary, manifest["title"])}<br><code>{escape(folder.name)}</code></td>'
            f'<td>{status}</td><td>{" · ".join(actions)}</td></tr>'
        )
    return f"""<!doctype html>
<html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>埋め込みモデルの実験記録</title>
<style>
body{{font:16px/1.65 system-ui,sans-serif;color:#172838;max-width:78rem;margin:2rem auto;padding:0 1rem}}
a{{color:#075d9e}}h1{{font-size:1.7rem}}table{{width:100%;border-collapse:collapse}}
th,td{{padding:.65rem .8rem;border-bottom:1px solid #d8e2eb;text-align:left;vertical-align:top}}
td:not(:nth-child(3)){{white-space:nowrap}}th{{background:#eaf2f7}}code{{color:#455b6a;overflow-wrap:anywhere}}
div{{overflow:auto}}tbody tr:hover{{background:#f5faff}}
</style>
<h1>埋め込みモデルの実験記録</h1>
<p>{link(ROOT / 'experiments/README.md', '期ごとの結果と再現手順')} · {link(ROOT / 'README.md', 'このリポジトリの使い方')} · {link(ROOT / 'docs/MIGRATION.md', '移転履歴')}</p>
<p>{len(rows)} 件。再解析は保存済みデータを使います。complete は収集完了を表し、成否は結果欄に併記します。</p>
<div><table><thead><tr><th>期</th><th>種類</th><th>記録</th><th>収集状態 / 結果</th><th>ファイル</th></tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody></table></div>
</html>
"""


def refresh(check=False):
    entries = [(p.parent, validate_run(p.parent)) for p in (ROOT / "runs").glob("*/manifest.json")]
    entries.sort(key=lambda pair: (pair[1]["period"], pair[1]["created_at"], pair[0].name), reverse=True)
    for path in (ROOT / "index.html", ROOT / "reports/index.html"):
        data = catalogue(path.parent, entries).encode("utf-8")
        if check:
            if path.read_bytes() != data:
                raise ValueError(f"Outdated catalog: {path}")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)
    print(f"{len(entries)} entries in each catalog")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    refresh(parser.parse_args().check)
