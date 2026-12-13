# Intent Vault

人間の目的を保持し、実現への負担を減らすためのエージェント共通Vault。

## 初回設定
1. このフォルダをObsidianのVaultとして開く。標準のBasesを有効化し、必要なら標準のTemplatesのフォルダを `Templates` に設定する。コミュニティプラグインは不要。
2. エージェントの作業ディレクトリをVault直下にする。作業開始時に AGENTS.md と必要なPoliciesを読ませる。作業ディレクトリへのアクセスを許可するが、包括的な外部操作許可は与えない。
3. Policies/Owner.md に必要な価値観・予算等を記入する（未指定は推測しない）。
4. 任意：Python 3.10以降とPyYAMLを用意し、`python -m pip install -r Scripts/requirements.txt` を仮想環境で実行。`python Scripts/validate.py` と `python -m unittest discover -s Tests` で検証する。日常のMarkdown運用にはPython不要。
5. 任意だが推奨：ローカルGitで管理し、内容確認後に初回コミット。独立したバックアップも確保する。機密データのあるリポジトリは無断でリモートに送信しない。

## エージェントの起動
Codex / Claude Code / Google Antigravity・Gemini CLI / Meta Muse Code をVault直下で起動する。
Codex・Antigravity・Muse Code は `.agents/skills/` が共通のスキル正本。Claude Code・旧Gemini CLI用には薄いアダプターを置く。自動検出されない場合はスキルの絶対またはVault相対パスを指定して読むよう指示する。各製品の信頼設定・管理者ポリシーによって利用できない機能は代替の手動操作に切り替える。

## 利用例
- 「この願望を原文のまま登録して。まだ推進しない」→ intent-capture
- 「この目的の実現手段を展開して。まだ実行しない」→ intent-expand
- 「この目的を推進して。私に必要な作業を減らして」→ intent-advance
- 「今週のIntentをレビューして」→ intent-review
- 「共通手段や大きなファイルを整理して」→ intent-refactor

## 閲覧
[[Views/Dashboard]] を開く。Basesはファイル単位、標準検索はInner Intent単位。外部依存の実効優先度・実行可能性・反復期限の完全な自動計算は初期版では行わず、レビュー時に評価する。

## 運用上の限界
ルールファイルはアクセス制御ではない。Git差分と人間の確認を併用する。ローカルファイルが使えてもモデル処理までローカルとは限らない。別エージェントを同時に編集させない。自動起動・通知・外部接続は未設定。
