# 第9期から参照される MiniLM の起動記録

[第9期の計画](../period-009/PLAN.md)が参照した第4期の記録から、埋め込みモデルに関する条件を抜粋しました。

- `sentence-transformers/all-MiniLM-L6-v2` のリビジョンは `1110a243fdf4706b3f48f1d95db1a4f5529b4d41` です。
- safetensors は 90,868,376 バイト、SHA-256 は `53aa51172d142c89d9012cce15ae4d6cc0ca6895895114379cacb4fab128d9db` です。
- オフラインで CPU 上に読み込み、有限な値の384次元ベクトルを確認しました。

BFCL 全体の記録は生成モデル側にあります。移転時点の原文は以下で確認できます。

```powershell
git -C C:\LocalLLM\local-llm-benchmarks show bdcd75266ad4b9d1ab5f2b188b86515b8ed65034:experiments/period-004/BFCL_F7_EXECUTION.md
```
