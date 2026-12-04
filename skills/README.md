# UDAF Skills / Prompts / Templates v0.4

## 利用方法
[Master Prompt](../prompts/master-prompt.md) に案件設定を入力し、[工程別対応表](../prompts/phase-execution.md) から必要な12 Skillを選択する。[共通品質規約](quality-contract.md) を全工程で参照する。成果物は [templates](../templates/) の7形式を使用する。再開時は [Recovery Prompt](../prompts/recovery-prompt.md) を使用する。

## 状態
12 Skill、7 Prompt、7 Templateを整備。工程別対応表と現行Skillの責務を設計時に照合した。実案件による実行試験、全リンクの再取得検査、UDAF詳細方法論との全章照合、AI製品への自動登録は未実施。日本語を正式文書とし、原本・個別情報は非公開を既定とする。教材化・公開は任意。

## クイックスタート
GitHubにアクセスできるAI環境で対象ブランチを指定し、次の指示を渡す。

> skills/README.md、skills/quality-contract.md、prompts/master-prompt.md を読み、以下の案件を進めてください。目的：{{目的}}。データ：{{所在}}。実行範囲：{{範囲}}。保存先：{{保存先}}。必要なSkillだけ選び、結果と検証状態を記録してください。

GitHubにアクセスできない環境では必要なファイルを添付する。自動登録を前提としない。通常案件では計画・実行・検証・報告を一括で進め、重大な不明点や権限変更がある場合のみ確認する。追加レビューは具体的な欠陥がある場合に限定する。

## リリース判断
初期利用版として提供する。実案件での有効性と詳細方法論との全章照合は未検証であり、利用時に必要な改善を行う。
## Quartoによる計算付きレポート
- [Quarto Skill](quarto-computational-notebook/SKILL.md) と [運用ガイド](../docs/quarto-guide.md)、[実行例（.qmd）](../templates/quarto-analysis.qmd) を追加。
- 通常のQuartoではレンダリング時にコードを実行して表・図をHTMLへ埋め込む。ブラウザ上のコード実行はQuarto Live等の追加機能が必要。
- Quartoは任意出力であり、既存の独自インタラクティブWebを置き換えない。原本の再実行が未確認な分析を再現済と呼ばない。
