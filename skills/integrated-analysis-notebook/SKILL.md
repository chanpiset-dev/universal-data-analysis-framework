---
name: integrated-analysis-notebook
description: 統合分析ノート。汎用データ分析の該当工程を実行する際に使用する。
---

# 統合分析ノート

## 入力
分析成果、コード、図表

## 依存関係
interpretation-and-decision

## 実行手順・手法選択
問いと回答を冒頭に置き、データ辞書、方法、結果、観察、考察、限界、Appendixを統合。数式の記号と単位を定義し、同一集約出力から表と図を生成。

## 数学・品質基準
共通規約 [quality-contract](../quality-contract.md) に従う。定義、仮定、対象、単位、証拠を省略しない。

## 出力
Markdown・figures・scripts・台帳。実行可能な計算付きレポートも必要な場合は [quarto-computational-notebook](../quarto-computational-notebook/SKILL.md) を選択する。既存の集約値と実行済み結果は区別する。

## エラー・情報不足
リンク切れ、数値差、未格納を検出したら修正または明示。手作業再構成は生成元と差異を記録。

## 完了条件
参照先が存在し、成果物が指定ブランチに格納され、数値照合の状態が記録される。

## 成果物管理
指定ブランチと保存先のみ更新し、実行・検証・格納の状態と証拠を台帳に記録する。次工程へ出力と残存課題を渡す。
