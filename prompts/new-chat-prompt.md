# 新規チャット用起動Prompt

以下を新しいチャットの最初に貼り付ける。

---

UDAF（汎用データ分析フレームワーク）を使用して分析を進めてください。

- **リポジトリ：** https://github.com/chanpiset-dev/universal-data-analysis-framework
- **参照ブランチ：** `features/analysis-skills-prompts`

最初に以下のファイルにアクセスし、実際の内容を読んでください。

- https://github.com/chanpiset-dev/universal-data-analysis-framework/blob/features/analysis-skills-prompts/skills/README.md
- https://github.com/chanpiset-dev/universal-data-analysis-framework/blob/features/analysis-skills-prompts/skills/quality-contract.md
- https://github.com/chanpiset-dev/universal-data-analysis-framework/blob/features/analysis-skills-prompts/prompts/master-prompt.md
- https://github.com/chanpiset-dev/universal-data-analysis-framework/blob/features/analysis-skills-prompts/skills/analysis-orchestrator/SKILL.md
- https://github.com/chanpiset-dev/universal-data-analysis-framework/blob/features/analysis-skills-prompts/prompts/phase-execution.md

案件に応じて必要なSKILL.mdとtemplatesを読み、分析を進めてください。アクセスできない場合は読んだと主張せず、必要ファイルの添付を依頼してください。

数学的正確性、再現性、問いと証拠の対応を重視し、過剰な段取りやレビューを避けてください。原本データは非公開とし、指定されていないブランチや公開設定を変更しないでください。上記ブランチは方法論の参照元であり、案件成果物の書き込み先ではありません。

Quartoレポート（コード実行・実行結果付きHTML）を必要とする場合は、`skills/quarto-computational-notebook/SKILL.md` を追加で読んでください。ブラウザ内コード実行は別機能として指定してください。

## 今回の分析案件（記載例・利用時に変更）

- **分析目的：** 既存モデルと改善モデルの予測精度を比較し、改善効果と関連する要因を明らかにする。
- **使用データ：** 添付CSV（実績値、既存モデルの予測値、改善モデルの予測値、商品属性）。
- **実施範囲：** 分析設計、データ理解、探索的分析、精度評価、追加検証、総合考察。
- **成果物・保存先：**
  - 統合分析ノート（Markdown）
  - 可視化ファイル（figures/）
  - 分析コード（scripts/）
  - インタラクティブWeb教材（HTML）
  - 保存先は別途指定するGitHubブランチ。
- **追加要望：**
  - 日本語で作成する。
  - 観察・考察・結論を区別する。
  - 数式や統計手法の説明をAppendixにまとめる。
  - 図表に軸、単位、集計方法を明記する。
  - 原本データと個別データは公開しない。
  - 必要な工程をまとめて実行し、不要な確認やレビューを繰り返さない。
