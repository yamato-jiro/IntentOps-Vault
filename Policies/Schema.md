# Schema v1

## 用語と格納
Intentは意図の総称。目的Intent（Objective Intent）は人間の目的。手段Intent（Means Intent）は他のIntentを実現する手段。共通手段Intent（Shared Means Intent）は同一の成果が複数の目的に貢献する手段で、別種別ではない。内包Intent（Inner Intent）は親ファイル内の実行対象。共通目的Intentという分類は存在しない。

`Intent/` 以下のMarkdownファイルはすべて独立Intentとし、他の資料はKnowledge等に置く。小さなIntentは単一ファイル、複雑化したものは案件フォルダ。分野・案件ごとに必要な階層を作る。共通手段は参照元の最小共通祖先を候補とし、責務・権限・凝集度を優先して配置。フォルダは依存関係の正本ではない。

## Frontmatter
必須：`id`（UUID等の安定した一意文字列、種別やパスを含める必要なし）、`type`（objective / means）、`status`（open / done / cancelled / obsolete）。objectiveには `mode`（achievement / maintenance / recurring）と `## Original Intent` も必須。テンプレートのプレースホルダーは登録時に置換する。

任意：
- `authority`: record / explore / advance（未指定はrecord）。Meansは自身の指定がなければ、選択済み経路の承認範囲内でのみ推進可能。明示制限を優先する。
- `importance`, `urgency`: 1〜5の整数（未評価は省略）。固有評価であり実効値を上書きしない。
- `requires`: 独立IntentのIDのリスト。選択済み計画の厳密な完了前提だけを記録する。依存先から逆方向は導出。必須関係を追加する際は循環を確認。
- `due`: ISO日付（達成期限がある場合）。
- `condition`: unknown / out_of_range / maintained（maintenance用）。
- `next_due`: ISO日付（recurring用、次に処理すべき実施回。期日超過でも勝手に進めない）。
- `review_after`, `last_reviewed`: ISO日付。必要な場合のみ。

`status: obsolete` はmeansに限定。維持型・反復型は原則openのまま、明示した終了条件を満たした場合のみdone。保留はauthorityを制限し理由をNotesに記録する。Meansも必要に応じmodeを持てる。継続型の状態を他ノードの前提にする場合は、完了依存ではなく条件付き依存を本文に記述し、レビューで検証する。

## 本文
- 目的Intent：Original Intent（原文・変更不可）、Amendments（オーナーによる原意変更の追記）、GCENA（Goal / Constraints / Edge cases / Non-goals / Acceptance）、Means、Evidence、Notes。空欄のGCENAは未確定。人間の明示要件とAIの解釈を識別。
- 手段Intent：必要に応じてGCENA、Means、Evidence、Notes。単純な手段に全要素を強制しない。
- Means節に、候補・内包Intent・独立Intentへの参照を一緒に記述可能。

## チェックリスト
`- 候補：...` は未選択、`- [ ] ...` は選択済み未達成、`- [x] ...` は達成済み、`- ~~...~~（不要：理由）` は非達成の終了。親チェックの完了は親の達成条件で判定する。`- [[Intent/相対パス]]` は独立Intentへの参照でありチェックしない。内包Intentは通常ID不要。外部参照が必要なら安定したブロックID（`^task-...`）を付与するか独立化する。

`requires` のIDが厳密な依存の正本。本文リンクは閲覧・文脈用で、リンクだけでは厳密な依存と判定しない。候補や任意の支援は本文で区別する。同一ファイル内の依存は自然言語で明示し、機械計算が必要になれば抽出する。計画の切替時は関連する記述を同一変更で更新する。

日次TODOやレビューは参照・報告のみ。別のチェックリストに複製しない。ファイルを移動してもIDを維持し、関連するWikiリンクと外部参照を確認する。
