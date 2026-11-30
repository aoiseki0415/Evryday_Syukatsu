# root.json 独立照合

確認日：2026-11-30 JST。platforms担当がroot.jsonの7候補を照合。root.json自体は変更していない。

## 結論

主要な事実の誤りは見つからない。特にLINEヤフーの募集終了領域、PFNの新設ソリューションアーキテクトとエンジニアの分担、リクルート27卒募集終了・28卒未確認が、root.jsonで分離されていることを確認した。最終Notion表へ要約するときに下記留保を落とさないこと。

## 優先して保持する注意点

| 候補 | 公式本文の確認 | 最終表示で必要なこと |
| --- | --- | --- |
| R01 PFN産業AI | [担当者インタビュー](https://www.preferred.jp/ja/careers/interviews/954)は、従来リードエンジニアが担っていた要件定義・技術選定・課題の定式化等の上流を、新設ソリューションアーキテクトが担うと説明する。新卒[募集](https://www.preferred.jp/ja/news/pr20261102)はエンジニア・リサーチャーにソリューションエンジニアリングを含む。 | エンジニア新卒が現行でも構想から全工程を独力で担当できるとは書かない。既存root.jsonの分担留保は適切。SA新卒直接採用ではない。 |
| R02 PFN教育 | [2025年7月記事](https://www.preferred.jp/ja/careers/interviews/618)で、23年新卒社員の企画・UI/API/DB・アルゴリズムを確認。生成AIはプロトタイプの説明。 | 生成AIの本番成果としない。教育チーム配属は[FAQ](https://www.preferred.jp/ja/careers/faq)の内定後決定を保持。 |
| R03/R04 リクルートデータ | 根拠URLのWeb取得は403。統合担当が保存した公開HTML由来の/tmp/beyond-recruit-ds.txtで施策立案、MLアプリ開発、モデル実装、運用、ETL等を再読。27年度終了・27年4月入社を確認。 | 28受付中へしない。データスペシャリスト枠で入社してもML/データ基盤の職種選択保証はない。 |
| R05 リクルートアプリ | /tmp/beyond-recruit-eng.txtと/tmp/beyond-recruit-kokubo.htmlで初期開発、将来キャリア、SwiftUI移行とアーキテクチャ・規約を確認。社員の現在は2024年時点。 | 24年の予定を26年の完了実績にしない。28募集は別。 |
| R06 LINEヤフーAI | [28卒Software Engineering Specialist](https://www.lycorp.co.jp/ja/recruit/newgrads/engineer/jd0001/)は冒頭・ML節・応募導線付近の3か所でML募集終了。Server-sideの仕事は別説明。[社員記事](https://www.lycorp.co.jp/ja/recruit/interview/20890/)は2026年9月時点のAgent i担当。 | 一覧の入口欄にも「ML募集終了」を残す。Server-side経由ならAI担当になれるとはしない。職務名にML/AIバックエンドを併記する際も、同じ採用領域でないことが伝わるようにする。 |
| R07 LINEヤフーインフラ | [28卒Infra Engineering Expert](https://www.lycorp.co.jp/ja/recruit/newgrads/engineer/jd0002/)はCloud Platformだけ終了。System/Networkは設計・検証・自動化を説明。第2タームは12/7 AM10:00。 | Cloud Platform実務の[2020年記事](https://www.lycorp.co.jp/ja/recruit/interview/707/)は実践知の歴史的な例。現在開いているSystem/Networkの配属や担当の直接保証にしない。 |

## 日程・経路

PFNの公式募集告知は第1期2026-11-30 23:59、第2期12/20 23:59、第3期2027-01-31 23:59、第4期2/28（時刻未記載）。root.jsonの第1〜3期記載と一致。PFN FAQは応募コースの併願可だが、コースと担当の確約を否定し、内定後の配属決定を明記。新卒SAへの直接応募はこの告知から確認できない。

## 推薦順位に関する判断

- R01の実装・検証の厚さは強いが、本人の「構想に軸足」と現行の役割分担には留保。これを明示して上位に置くのは妥当。
- R06のAI職務への適合は強い。ただし応募可能性を混ぜない。仕事内容上位／ML入口終了の二軸で示す。
- P18 Amazon Applied Scientistは、仮説検証・本番実装があるため分析専業ではないが、独自モデル・アルゴリズム開発も主務。本人の「モデル研究自体を主目的にしない」との距離があるため、tier1よりtier2〜3が適切。

## 取得証拠の限界

PFN・LINEヤフー・リクルート研修記事はWeb公式本文を直接照合した。リクルート採用/社員ページは403のため、root担当が今回取得した公開HTMLキャッシュを再読した。これらのファイルは一時参照で、Notionには公式URLを置く。全技術記事・全職種の監査ではない。
