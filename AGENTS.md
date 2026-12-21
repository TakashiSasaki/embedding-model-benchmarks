# Work in embedding-model-benchmarks

- This repository holds embedding experiments. Read `experiments/registry.json` and the relevant period's plan and reproduction notes first. Period 004 here covers only joint Gemma 4 / EmbeddingGemma 2 serving. Keep generation-only measurements in `C:\LocalLLM\local-llm-benchmarks`.
- Use `scripts/start_period.py` for a new period and `scripts/new_run.py --period ...` for new measurements. Keep existing IDs, configurations, raw data, summaries, checksums, and snapshots in completed runs immutable. Identify offline reanalysis as `replay`. Do not count replays as new inference.
- Keep shared code in `src/local_llm_benchmarks`, benchmark code in `benchmarks`, MCP scripts under `integrations/embedding-mcp`, and versioned inputs under `datasets`. Record model revisions, tokenization, pooling, attention masks, and runtime details for comparable runs.
- Leave weights, private environments, caches, credentials, and service state outside Git. Run local checks without contacting a model or external APIs. Do not start or stop a shared service for an offline check.
- See `README.md` for offline checks. Update the two catalogs with `python -B scripts/refresh_reports.py` and then refresh `SHA256SUMS` with `python -B tools/make_checksums.py`. Keep `.gitattributes` to preserve exact evidence bytes.
- `docs/commit-map.tsv` maps historical IDs. Legacy source manifests and archived scripts refer to the original repository. Do not rewrite them to substitute new IDs or paths.
