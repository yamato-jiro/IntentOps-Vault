# 旧版からの移行

## v2 → v2.1：フォルダ名の変更

- 既存の `Intent/` を `Intents/` に改名する。既に両方のフォルダがある場合は衝突を確認してから統合する。
- Wikiリンク、Markdownリンク、Basesのフォルダフィルター、検索クエリ、スクリプト・外部ツールのパス参照を更新する。Obsidianの自動リンク更新だけに依存しない。
- IntentのID、YAML、本文および完了状態は保持する。バックアップの上で実施し、検証スクリプトとBoardの表示を確認する。

## v1 → v2

v1から直接v2.1へ移行する場合は、以下のスキーマ変更と上記のフォルダ改名の両方を行う。

既存Vaultに直接展開して上書きしない。バックアップまたは別ブランチで移行する。

| 旧status | completed | disposition |
| --- | --- | --- |
| open | false | normal |
| done | true | normal |
| cancelled | false | cancelled |
| obsolete（meansのみ） | false | obsolete |

旧statusは変換後に削除。目的にはstageを設定する。未整理ならinbox、実行未決定ならsomeday、推進対象ならactive。authorityから自動推定しない（不明ならinboxに仮置きして確認）。終了済みはstageが表示分類に影響しないが、元の推進状態を可能な範囲で保持する。既存ID、原文、GCENA、requires、証拠、権限を維持する。

既存の小規模Standaloneは無理にInlineへ戻さない。外部参照、依存、固有属性、履歴の損失がないことを確認してから必要に応じ統合する。既存のリンク元のチェックボックスが独立Intentを指していた場合は状態の矛盾を確認し、正本を決定してからチェックなしリンクに変更する。

検証スクリプトを実行し、Boardと各ビューをObsidianで開いて確認する。
