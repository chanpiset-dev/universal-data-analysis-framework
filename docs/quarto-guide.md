# UDAF Quarto運用ガイド

## 位置付け
- **統合分析ノート（Markdown）**：分析の問い、証拠、数学的根拠、限界を記述する。
- **Quarto（.qmd）**：ノートの説明と実行可能なコードを組み合わせ、HTML/PDFを生成する。
- **独自インタラクティブWeb**：図表操作・階層目次・教材用シミュレーションに重点を置く。
- **Quarto Live（任意）**：ブラウザでコードを編集・実行する小規模な演習。通常のQuarto HTMLとは別機能。

## 最小手順
1. Quarto、Python 3、Jupyter、matplotlib、IPythonを用意する。
2. `quarto render templates/quarto-analysis.qmd --to html` を実行する。
3. 数値・図表・数式・リンクと公開データを検証する。
4. 公開が許可された成果物だけを指定先へ格納する。

## 運用ルール
- .qmdの実行結果はビルド時に固定される。読者のブラウザでPythonを再実行するわけではない。
- `execute: freeze` やキャッシュの導入は必要な場合だけ。再計算が必要な更新で古い結果が再利用されないよう入力や依存関係の変更を監視する。
- 原本や資格情報をサイトへ同梱しない。HTML・コード・図の埋め込み情報も審査する。
- Liveセルは小規模の架空データ・公開可能な例に限定する。ブラウザの制約があるため重い学習やクラウドアクセスは不可と考えて設計する。
- Quartoのコード実行成功と、実分析が再現できたことを混同しない。

## UC09を参照した留意点
[UC09の統合分析ノート](https://github.com/chanpiset-dev/universal-data-analysis-framework/blob/case-study/uc09-decoy-property-detection/docs/case-studies/uc09-decoy-property/analysis-notebook.md) は保存済みの集約結果を統合した教材原稿であり、図の一部は既存集約値からの再構成で、原本からの再計算および再実行検証は完了していない。従って、Quarto化するだけで実験結果の再現可能性を獲得するわけではない。UC09のブランチやPages設定はこのガイドでは変更しない。

## 参考（公式・実装プロジェクト）
- [Quarto: Pythonコード実行](https://quarto.org/docs/computations/python.html)
- [Quarto: キャッシュ・freeze](https://quarto.org/docs/projects/code-execution.html)
- [Quarto Live: ブラウザ実行](https://r-wasm.github.io/quarto-live/)
