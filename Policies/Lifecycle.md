# Lifecycle

## achievement
Acceptanceを満たした証拠またはオーナーの完了報告で completed: true。準備完了は目的達成ではない。計画変更により不要になった手段は disposition: obsolete。目的の中止には人間の明示指示が必要。

## maintenance
Acceptanceに目標状態・観測方法・確認頻度を記述する。conditionはunknown / out_of_range / maintained。測定日時と証拠をEvidenceに残す。確認期限を超えた観測を現在の維持状態とみなさない。逸脱時は権限内で回復手段を検討。到達してもcompletedはfalse。継続型への依存は「特定条件が現時点で成立」の形で記述し、完了依存と混同しない。

## recurring
Schedule節に周期・開始日・締切時刻・タイムゾーン・遅延時の扱いを明記する。月末は暦月の最終日。next_dueは次に処理する実施回を指し、未実施の期限超過を飛ばさない。Occurrence Logの1行が個々の実施回の正本（対象期日、実施日、結果、証拠）。実施を確認した後、またはオーナー承認のスキップを記録した後に次回を計算・更新する。過去の実施回を無断で完了・削除しない。将来回を大量生成しない。予定と実績を混同しない。通常はcompletedをfalseのまま維持。

## 共通
未知は未知。証拠またはオーナーの完了報告がない場合は完了にしない。推進の許可と達成状態は別。達成済みの目的は原則元の場所に残す。健康等の判断は測定・専門家の助言を尊重する。

BoardのActive/Someday等の分類はstageで管理し、authorityと混同しない。完了は completed、非達成終了は disposition で区別する。継続型の完了は継続自体の終了条件を満たしたときだけ。
