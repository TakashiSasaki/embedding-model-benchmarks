# 埋め込みモデルの実験記録

検索、文の類似度、語義、順序のある列の集合を、保存済みの入力・モデル設定・生データから追跡できます。[全実験の一覧](index.html) · [期別の記録](experiments/README.md) · [移転履歴](docs/MIGRATION.md)

| 期 | 検証したこと | 結果・再現手順 |
| --- | --- | --- |
| 第12期 | 100本のファイルパス、語の列、対応と語義、Embedding MCP | [結果](experiments/period-012/reports/RESULTS.md) · [MCP](experiments/period-012/reports/EMBEDDING_MCP.md) · [再現](experiments/period-012/REPRODUCE.md) |
| 第11期 | EmbeddingGemma 2 の句間マスク、集合の順序不変性と句内の対応 | [結果](experiments/period-011/reports/RESULTS.md) · [層別の比較](experiments/period-011/reports/FAMILY_GEOMETRY.md) · [再現](experiments/period-011/README.md) |
| 第10期 | 同じ入力でローカル構成と OpenAI の埋め込みを比較 | [結果](experiments/period-010/reports/RESULTS.md) · [再現](experiments/period-010/README.md) |
| 第9期 | 多言語検索、JSTS、速度、メモリ | [結果](experiments/period-009/reports/RESULTS.md) · [再現](experiments/period-009/REPRODUCE.md) |
| 第4期の一部 | Gemma 4 と EmbeddingGemma 2 の同時配信 | [測定結果](experiments/period-004/reports/GEMMA_EMBEDDING_DUAL_GPU_ROUTER_20261122.md) · [運用](serving/gemma-dual-gpu/README.md) |

## 保存済みの結果を確認する

PowerShell でこのリポジトリのルートから実行します。最初の4コマンドは標準ライブラリと Git で動作します。単体テストには PyTorch と Transformers、第12期の数値照合には測定時の NumPy 2.5.5 を使います。モデルの起動や API 呼び出しはありません。

```powershell
Set-Location C:\embedding-model-benchmarks
$py = "python"
# このPCの既存環境を使う場合
$existing = "C:\LocalLLM\local-llm-benchmarks\.local\period-009\venv\Scripts\python.exe"
if (Test-Path -LiteralPath $existing) { $py = $existing }

& $py -B scripts/check_repository.py
& $py -B scripts/refresh_reports.py --check
& $py -B tools/make_checksums.py --check
& $py -B scripts/new_run.py --help
& $py -B -m unittest discover -s tests -v
& $py -B scripts/verify_path_sets.py
& $py -B scripts/export_path_example.py --check
& $py -B benchmarks/embedding_study/path_tables.py --check
```

## 移転後のパス

記録内の相対パスは測定時の配置に基づきます。`runs/`、`datasets/`、`benchmarks/`、`experiments/` の起点はこのリポジトリです。第9期・第10期の大容量データ、仮想環境、モデルとランタイムは Git 管理外です。元の PC では以下を使います。

| 当時の表記 | この PC での参照先 |
| --- | --- |
| `.local/period-009/venv/Scripts/python.exe` | 上記の `$py` |
| 既存の `.local/period-009/`、`.local/period-010/` の作業用データ | `C:\LocalLLM\local-llm-benchmarks\.local\` 配下の各フォルダー |
| `../models/embeddinggemma-2-hf-f9972ac` | `C:\LocalLLM\models\embeddinggemma-2-hf-f9972ac` |
| `../bin/` | `C:\LocalLLM\bin\` |
| 第12期の MCP 改善依頼にある生データ | [検査時の応答](runs/period-012-embedding-mcp-paths-20261221/raw/) |

再測定には新しい run ID を使います。測定時の `source/` と `source-manifest.json` は当時のスナップショットです。埋め込みの実装は [benchmarks/embedding_study](benchmarks/embedding_study/)、MCP の検算コードは [integrations/embedding-mcp](integrations/embedding-mcp/) にあります。既定の実験期は未指定です。`scripts/new_run.py` に `--period` で対象を明示してください。
