# 工程別実行Prompt

対象工程：{{工程}}、問いID：{{QID}}、入力：{{入力}}、保存先：{{保存先}}、実行権限：{{権限}}。

共通品質規約と該当Skillを読み、依存工程の成果物を確認する。必要な工程のみ実施し、未確認を完了扱いしない。

| 工程 | Skill (skills/配下) | 主な出力 |
|---|---|---|
| 管理 | analysis-orchestrator | analysis-plan, progress-ledger |
| 問い | problem-definition | analysis-plan, question-evidence-matrix |
| データ | data-understanding | data-dictionary |
| EDA | exploratory-data-analysis | 集約表、figures、scripts |
| モデル | statistical-modeling | 評価設計、集約結果、scripts |
| 検証 | evidence-validation | validation-report |
| 判断 | interpretation-and-decision | question-evidence-matrix |
| 統合 | integrated-analysis-notebook | analysis-notebook |
| 教材 | educational-exposition | 読者向け原稿 |
| Quarto（任意） | quarto-computational-notebook | .qmd、実行済みHTML/PDF、検証ログ |
| Web | interactive-web-development | interactive-web-spec、実装 |
| 公開 | deployment-and-acceptance | validation-report、公開記録 |

各Skillは上記ディレクトリのSKILL.mdを読む。テンプレートはtemplates配下の同名.md。EDAとモデルは目的に応じ選択。教材・Quarto・Web・公開は任意であり公開には明示許可が必要。

実行前に対象・指標・比較・前提を固定し、実行後に観察・考察・限界・回答を更新する。図表と本文は同じ集約結果を使用する。変更ファイル、実行ログ、Commit、残存課題を台帳へ記録する。