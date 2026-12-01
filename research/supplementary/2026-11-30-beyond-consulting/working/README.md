# 途中資料・再現用コード

現在の結果は親フォルダのREADME/RESULTS/candidates/reserve/assessments/sources。ここは調査途中・担当者案・独立QA・生成物の履歴であり、担当者の提案bandを最終推薦と混同しない。

- 初版（11/30）：この階層のroot/industry/platforms/finance-trading JSON、compile.py、render.py等。現行へ再実行しない。初版確定状態はGit c206d92。
- V2（12/1）：revision-2026-12-01/。各担当JSONは取得時点の提案。compile_current.pyで親フォルダの現行データを構築し、render_current.pyでMarkdown/Notion送信用データを生成。Notion実操作は別途ツールで実施。
- audit-*.mdは独立照合の結果。最終区分は親candidates.json/transformation.final_tierを優先。
- 記事原文HTMLは/tmpのみ。ここへ複製していない。
