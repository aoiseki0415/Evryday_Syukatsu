# P系上位・新規候補の独立照合（2026-12-01）

対象：platforms.jsonのP01/P08/P19/P20。新規担当者とは別のindustry担当が公式本文を再読。公開記事の本文を複写せず、事実と判断を区別して確認した。

## 結論

重大な事実誤認や新卒配属の保証へのすり替えは見つからない。全社方針を実際に変えた成果が4活動とも確認された、という意味ではない。**仕事内容が最も全社方針/組織設計に近いのはP20**で、新卒実例まであるのはP19。経験者であることは今回唯一の制約ではないため、P20をtier3とする理由を「新卒入口不明」だけにせず、構想中心で現職の実装接点が未確認という職務上の違いも併記すると整合的。

| 対象 | 本文で確認できること | 強調の限界・推奨表現 | 判定 |
| --- | --- | --- | --- |
| P19 AWS Professional Services Business | 国内新卒社員は入社約9か月、研修/OJT中。Business部門はIT以外に企業戦略・事業計画も支援し、本人はOJTで顧客案件に携わる。 | **戦略/事業計画も支援する部門で学び案件に参加する新卒実例**とする。新人本人が戦略方針を決めた実績、AI専任、CS&Oへの本配属は未確認。 | 採用可。band1は環境適合の判断であり、全社変革の若手主担当実績とはしない。 |
| P20 AWS CS&O Advisory | 全社IT/クラウド戦略・AI戦略、推進組織CCoE/AICoE、役割責任、人材育成。本人は戦略策定/計画中心、前職R&Dで開発まで経験。 | **テクノロジー起点の全社戦略・組織変革に近い**。全社事業ポートフォリオ戦略、現職での本番実装担当、新卒接続は未確認。 | 採用可。仕事内容適合自体は高い。入口と実装の留保を独立表示。 |
| P01 Microsoft CSA | 新卒募集のCustomer Success職はビジネス/IT意思決定者と価値実現する職務。CSA単独職務は設計展開提案、障害対応、技術的価値実現。Copilot経験者例は技術と人的活用、チェンジマネジメント。 | **意思決定者との接点と技術/行動変容への関与**は支持。全CSAが全社方針策定を担当、全社改革成果、本番コード開発、新卒Copilot配属は未確認。 | 採用可。会社戦略/経営最終決定ではなく製品/クラウド価値実現という限界を保持。 |
| P08 Salesforce SE | 2023新卒の国内SMBプリセールス社員が、営業AI5役の働く環境/権限/評価/監督を含むソリューションを設計。記事はデモ動画を案内。 | **若手が仕事の再設計を技術で形にしたデモの実例**。顧客本番導入成果や全社方針転換の完了例ではない。大企業向け全社改革の証明にも使わない。 | 採用可。band1は変革発想/若手技術構想を評価した判断と明記し、全社実績の強さとは区別。 |

## 独立取得した一次資料

- [AWS新卒Business社員](https://aws.amazon.com/jp/careers/teams/professionalservices/employee10/)：Web抽出がナビ中心だったためcurlで取得し標準HTMLParserで本文再読。新卒/OJT/部門の企業戦略・事業計画支援を確認。
- [AWS CS&O社員](https://aws.amazon.com/jp/careers/teams/professionalservices/employee7/)：同様に直接HTML本文を再読。全社IT戦略/クラウド・AI戦略、組織/人材、上流計画中心を確認。
- [Microsoft新卒募集](https://www.microsoft.com/ja-jp/mscorp/college/mskk-recruit-tech)：本文全体を再読。28夏プログラム終了、意思決定者に関する記述はCustomer Successという共通職務、CSAとCSAMの区別を確認。
- [Microsoft新卒CSA職務](https://www.microsoft.com/ja-jp/mscorp/college/mskk-recruit-work-support-tam)：本文全体を再読。URL/titleに旧CSAM表記が残るがH1/職務本文はCSA。障害対応も含む。
- [Microsoft Copilot CSA社員](https://www.microsoft.com/ja-jp/mscorp/mid-career/interview-mauricio)：本文全体を再読。2024入社の経験者、2025取材。人的/技術的支援・活用促進計画を確認。
- [Salesforce SEソリューション記事](https://www.salesforce.com/jp/blog/jp-solution-sketch-vol1/)：2026/9/11本文の担当/設計/デモを再読。部門はソリューション統括本部アカウントSE、SMB担当。実顧客全社本番改革と断定しない。

取得した原文HTMLは/tmpのみ。公開repoへ記事全文は保存していない。source数の独立した実証数への読み替えは行わない。
