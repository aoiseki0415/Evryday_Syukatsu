# -*- coding: utf-8 -*-
"""Update the current entry points; historical logs remain dated history."""
import json,re
from pathlib import Path
W=Path(__file__).resolve().parent;B=W.parent.parent;ROOT=B.parents[2]
read=lambda f:json.loads((B/f).read_text())
C=read('candidates.json');R=read('reserve.json');ST=read('stats.json');allc=C+R
overview='42企業80活動を再評価し、29企業50活動を20／15／15で推薦。今回公式133 URLを取得・再確認（新規35、前回98）、累計公式189 URL。主表外30活動。'
(B/'README.md').write_text('''# コンサル前提を外したIT／AI探索｜現行V2

更新：2026-12-01 JST。11/30の初版を上書きした現行結果。**コンサル中心の本線を維持する補助調査**であり、本人の志望順位・応募決定は変えていない。

本人が今回補足した「社会に大きなインパクト」「保守・管理より変革」「いずれ全社の方針・事業を変えたい」を、推薦の優先軸へ明示的に加えた。ITとAIは独立、AIへの関心をより重視。コンサル企業・外部顧客支援を必須にしない範囲は継続する。

**人向けの現行結果：[Notion「志向性にあったJTC」](https://app.notion.com/p/428161f2809780329986ea75dff96c82)**。

## 今回の結論

'''+overview+'''

Codexの判断では、**全社・事業の変革を構想し、技術を使って実現する事業会社側のDX／AI中核組織**が最も自然な広がり。サントリーDX戦略、丸紅VCO、三井物産のDX／事業側AI、P&G IT等を引き上げ・強調した。一方、ソニーD05、トヨタ社内DX、銀行AI推進、LINEヤフーAI開発などは従来の推薦を再確認。全社の経営方針への関与、プロダクトの判断、基盤の利用範囲は分けて比較した。

事業会社ITを一律に保守・管理中心とせず、コンサルを一律に変革専業ともしない。変革部門にも運用・調整はあり、本人の権限や社会的成果は会社規模だけでは決まらない。公式の組織・職務・案件・若手活動から、目的との対応を読む。

## 最初に読む順番

| 知りたいこと | 現行ファイル |
| --- | --- |
| 50活動の比較と推薦理由 | [RESULTS.md](RESULTS.md)、[candidates/](candidates/) |
| 今回の判断方法 | [METHOD.md](METHOD.md) |
| 前回の維持・上昇・下降・訂正 | [CHANGES.md](CHANGES.md)、[revision-changes.json](revision-changes.json) |
| 全80活動の構造化した再評価 | [assessments.json](assessments.json) |
| 偏差値条件と探索範囲 | [SCREENING.md](SCREENING.md)、[screening.json](screening.json)、[rank-comparisons.json](rank-comparisons.json) |
| 事実と出典・確認日 | [SOURCES.md](SOURCES.md)、[sources.json](sources.json)、候補のfacts/revision_facts |
| 主表外30活動と理由 | [reserve.json](reserve.json)、[additional/](additional/) |
| 調査・補正の経緯 | [PROCESS.md](PROCESS.md)、[12/1作業ログ](../../../logs/2026-12-01-beyond-consulting-transformation-update.md) |
| Notion配置と読み戻し | [notion-map.json](notion-map.json)、[verification.json](verification.json) |

`working/`は途中資料。初版の生成コードを現行データへ実行しない。V2生成は`working/revision-2026-12-01/compile_current.py`→`render_current.py`。初版の全データはGitコミット`c206d92`に保持し、現在の候補ファイルは安定IDへ統一した。古い表示順位を含むファイルを現行へ併存させない。

## 根拠と限界

- 唯一の一括探索制約は同一資料内Accenture以上。Tは編集部の非統計的目安、R総合表は採用大学に基づく指標であり実測難易度ではない。資料差を明示し、職種・法人の値を勝手に移植しない。
- 全80活動を新軸で再評価したが、全149ランキング表記の職務や全ネット・全サイトを悉皆調査したとは扱わない。今回133 URL中、本文全体35・公開HTML本文4・該当本文88・検索本文のみ5・未取得1。原文全文は保存せず要約と出典対応を記録。
- 11/30の基礎資料と12/1の再確認・追加資料は出典ごとの確認日で分離。旧部名の残る採用資料、デモ・試作、本番、将来計画、経営幹部の方針と個人の担当を混ぜない。
- 技術の量・具体性・日本語は公開情報の間接評価。仕事内容、国内新卒制度、28資格、現行受付、専門配属、本人の要件充足はそれぞれ別。
- 既存自己分析・AI企業分析・企業DB・応募・Sheets・メール・予定は変更していない。今回の現行結果だけを指定Notion配下で更新。
''')
payload=json.loads((W/'notion-summary.json').read_text())
method=payload['method'].replace('<mention url="https://app.notion.com/p/428161f2809780329986ea75dff96c82" />','[Notionの結果](https://app.notion.com/p/428161f2809780329986ea75dff96c82)')
method+='\n\n## 参照した本人の資料\n\n- [IT自己分析](https://app.notion.com/p/413161f280978137b783de3510325bee)\n- [AI自己分析](https://app.notion.com/p/413161f280978152bbaac99b57a18506)\n- [AI企業分析05](https://app.notion.com/p/412161f280978182bbcbcf0f5ee9f025)\n- [公式技術情報を読む11/15の合意](../../2026-11-15-official-tech-evidence/README.md)\n- 今回12/1のチャット補足。社会的インパクトは従来からの根であり、今回新たに加えたのは比較上の変革重視の強さ。\n'
(B/'METHOD.md').write_text(method)
screen=read('screening.json');screen['checked']='2026-12-01';screen['initial_index']['checked']='2026-11-30';screen['revision']='V2：全80活動の再評価、FR追加。元149表記抽出は履歴として継承。'
rank=read('rank-comparisons.json');counts={x['company']:sum(c['company']==x['company'] for c in C) for x in rank}
screen['investigated_companies']=[dict(x,recommended_count=counts[x['company']],detail_status='official_role_reassessed_v2') for x in rank]
(B/'screening.json').write_text(json.dumps(screen,ensure_ascii=False,indent=2)+'\n')
s='''# 探索範囲と偏差値条件｜現行V2

更新2026-12-01。42企業80活動、29企業50活動推薦、30活動主表外。前回の帯別493表記・AC65以上149表記はランキングの抽出であり149社の職務精読ではない。今回FRのDTSを追加し、既存71活動も変革軸で再評価。

## 比較資料

- 本人の添付例：AC BC/DC65・戦略70・SE64を分離。媒体/算定法は画像内未確認。
- [Tランキング](https://techstudywork.jp/ranking)：AC65。編集部の目安で統計的偏差値ではない。12/1本文で値と算定説明を再確認。
- [R全体表](https://reashu.com/shukatsuhensachi/)：AC60.9、採用大学の入試難易度を基にした引用指標。同ページの他の業界表と混ぜない。原典年次の独立検証は未完。

少なくとも一つの同一表で以上なら探索に採用し、反対の表も残す。これはすべての表で以上、対象職種の実測難易度が以上という断定ではない。新FRはT65=AC65だが添付57<65という資料差あり。

## 企業ごとの照合

| 企業 | 同一資料内の比較 | 現行推薦活動数 | 判定 |
| --- | --- | ---: | --- |
'''
for x in rank:
 vals=' ／ '.join(z['source_id']+': '+str(z['value'])+(' ≥ ' if z['comparison']=='above_or_equal' else ' < ')+str(z['reference']) for z in x['comparisons'])
 s+='| '+x['company']+' | '+vals+' | '+str(counts[x['company']])+' | '+x['label']+' |\n'
s+='\n全社の高い特殊部門の値や親会社の値を別職種/子会社へ借用しない。みずほIT、一般日本生命は依然ゲート未充足。国内MyPage、個人の担当比率、すべての業界の全企業の完全網羅は未確認。本文未取得資料はその状態を保持。\n'
(B/'SCREENING.md').write_text(s)
(B/'working/README.md').write_text('''# 途中資料・再現用コード

現在の結果は親フォルダのREADME/RESULTS/candidates/reserve/assessments/sources。ここは調査途中・担当者案・独立QA・生成物の履歴であり、担当者の提案bandを最終推薦と混同しない。

- 初版（11/30）：この階層のroot/industry/platforms/finance-trading JSON、compile.py、render.py等。現行へ再実行しない。初版確定状態はGit c206d92。
- V2（12/1）：revision-2026-12-01/。各担当JSONは取得時点の提案。compile_current.pyで親フォルダの現行データを構築し、render_current.pyでMarkdown/Notion送信用データを生成。Notion実操作は別途ツールで実施。
- audit-*.mdは独立照合の結果。最終区分は親candidates.json/transformation.final_tierを優先。
- 記事原文HTMLは/tmpのみ。ここへ複製していない。
''')
proc=B/'PROCESS.md';text=proc.read_text();title='# 調査・統合・保存の経緯'
if '## V2更新（2026-12-01）' not in text:
 text=text.replace(title,title+'''\n\n## V2更新（2026-12-01）

本人の変革・全社・社会インパクトの補足を受けて初版を更新。前回結果はGit c206d92、現在の結果はREADME/RESULTS/candidates.json。以下の11/30の章は当時の経緯であり現行順位ではない。

運用文書とライブのIT/AI自己分析・AI企業分析05・指定Notion56ページを読み直し、3担当＋rootで既存71活動と追加9活動を調査。公式133 URL（98再確認、35追加）。P/I/Rそれぞれ別担当による独立照合を実施。根拠と候補の最終統合はrootが担当。

丸紅旧DIの廃止/VCO統合、JPX募集本文の27資格、AWS SA受付の再確認不能、日銀SE接続を訂正。P&G/サントリー戦略を引上げ、旧保留のJPX新事業・三井不動産DX・Google FDEを仕事内容の比較へ追加。新卒入口を新たな一括除外条件にする案は採用せず、仕事内容と入口を別表示。P20は全社戦略に近いが現職の実装接点に留保、P08は若手デモと本番全社変革を区別して最終Bとした。担当者案の順位をそのまま確定値へ転記していない。

50推薦/30主表外、20/15/15。旧Notion50詳細を上書き、うち主表外へ移る12詳細は保留ページへ移動。新規9と旧保留昇格3の12詳細を追加し、計68ページ構成。親の5子ページと全詳細ページを保持し、tier階層を現行順位へ合わせた。追加した日付・出典・制約の読み戻しはverification.json参照。

現行Markdownは安定活動IDへ統一。古い表示順位の生成ファイルは除去しGit履歴へ保持。GitHubでは現在の結果/方法/根拠と、CHANGES/PROCESS/logs/workingの過程を分離。外部記事全文・私的ES・資格情報を追加していない。

---

## 初版（2026-11-30）の履歴
''',1)
 proc.write_text(text)
# Only the explicitly authorized current entry points are changed.
r=ROOT/'README.md';t=r.read_text();start=t.index('- **補助調査：');end=t.index('\n\n',start)
t=t[:start]+'- **補助調査V2：全社・事業変革を重視して更新（12/1）**：[現行結果](research/supplementary/2026-11-30-beyond-consulting/README.md)／[Notion](https://app.notion.com/p/428161f2809780329986ea75dff96c82)。'+overview+'コンサル中心の本線は維持。本人の志望順位・応募判断と区別し、変革対象・技術実践・入口の違いを比較。[更新履歴](logs/2026-12-01-beyond-consulting-transformation-update.md)。'+t[end:];r.write_text(t)
h=ROOT/'HANDOFF.md';t=h.read_text();start=t.index('## 補助調査');end=t.index('## ケース面接',start)
t=t[:start]+'''## 補助調査の再開点（2026-12-01 V2、本線は維持）

本人の「社会への大インパクト、保守管理より変革、将来は全社方針・事業を変えたい」を加えて再調査。[現行結果](research/supplementary/2026-11-30-beyond-consulting/README.md)→[50活動](research/supplementary/2026-11-30-beyond-consulting/RESULTS.md)→[前回からの再評価](research/supplementary/2026-11-30-beyond-consulting/CHANGES.md)。'''+overview+'''指定[Notion](https://app.notion.com/p/428161f2809780329986ea75dff96c82)の一覧・詳細をV2へ上書き。読み戻しは同フォルダverification.json。[作業ログ](logs/2026-12-01-beyond-consulting-transformation-update.md)。

コンサル中心の本線・既存企業の志望度/応募順位は維持。IT/AI独立でAI強め。全社利用の基盤と全社事業方針変革、社会へ届く規模と本人権限を分ける。丸紅は現VCO、旧DI採用要項を28へ転用しない。JPX27資格/28登録、AWS SA現在受付未確認、経験者の到達像を入口と別記。初版はGit c206d92、working担当案は履歴。次は本人が何を変えるどの立場に惹かれるか議論する。

'''+t[end:];h.write_text(t)
r=ROOT/'STRATEGY.md';t=r.read_text().replace('補助調査の追補：2026年11月30日。','補助調査の最新更新：2026年12月1日（V2）。')
start=t.index('**2026-11-30追補：');end=t.index('\n\n本人と合意',start)
t=t[:start]+'''**2026-12-01：本線を変えない補助調査V2。** 本人は今回、社会への大きなインパクトと、保守・管理より変革を好み、将来は全社の方針・事業に関わる変革をしたいことを再強調した。「事業会社ITは管理、コンサル/SIerは変革」という本人の仮説は、会社の一般事実とはせず職務ごとに検証。コンサル企業・顧客支援を必須にしない特別な探索は継続し、IT/AIを独立評価、AI関心をより重視。制約は同一資料内Accenture以上。[結果](research/supplementary/2026-11-30-beyond-consulting/README.md)／[差分](research/supplementary/2026-11-30-beyond-consulting/CHANGES.md)／[Notion](https://app.notion.com/p/428161f2809780329986ea75dff96c82)。'''+overview+'''Codexは自社の全社/事業変革と技術を結ぶ中核組織を有力と判断したが、本人の新しい志望順位・応募決定ではない。以下のコンサル本線は維持。[経緯](logs/2026-12-01-beyond-consulting-transformation-update.md)。'''+t[end:];r.write_text(t)
r=ROOT/'RESEARCH_POLICY.md';t=r.read_text();start=t.index('更新日：');end=t.index('## 調査の単位')
t=t[:start]+'''更新日：2026年12月1日（補助調査V2。既存コンサル本線は11/15時点の方法を継続）

## 12/1：コンサル前提を外す補助調査の適用範囲

[現行方法](research/supplementary/2026-11-30-beyond-consulting/METHOD.md)を当該補助調査へ適用。コンサル企業・外部顧客支援を必須にせず、自社内・製品・事業も対象。IT/AI独立、AI関心をより重視。本線を撤回する指示ではなく、過去のSIer/自社製品の一律除外をこの補助探索へ持ち込まない。

本人の追加軸は、保守管理より変革、将来は全社の方針・事業を変えることと社会への大きなインパクト。会社の一般像で判断せず、変革対象、方針への関与、技術実践、若手への接続、社会へ届く経路を職務ごとに確認。全社ツール配布を全社方針転換に、会社規模を個人権限/成果に読み替えない。

唯一の一括探索制約は同一資料内Accenture以上の就職偏差値。媒体/職種/法人・表ごとの値と資料差を残し、非統一値を平均しない。会社値を職種別難易度へ転換しない。新卒制度・28資格・現行受付・配属は別。経験者の仕事内容も到達候補として入口を強く明示し、新卒直結を新しい自動除外条件にしない。

結果は指定Notion配下の現行一覧・詳細を更新し、GitHubはresearch/supplementary配下。現在結果と、差分・過程・過去ログ・working担当案を分離。以下の本線ルールを今回の特殊探索で書き換えない。

'''+t[end:];r.write_text(t)
r=ROOT/'research/supplementary/README.md';t=r.read_text();t=t.replace('41企業71活動を調査、32企業50活動を推薦。','12/1に全社・事業変革軸でV2へ更新。42企業80活動を再評価、29企業50活動を推薦。');r.write_text(t)
oldlog=ROOT/'logs/2026-11-30-beyond-consulting-supplementary-research.md';t=oldlog.read_text();note='\n> このログは11/30初版の履歴。現行は[12/1更新ログ](2026-12-01-beyond-consulting-transformation-update.md)と調査フォルダのV2を優先。初版全体はGit c206d92。\n'
if 'このログは11/30初版の履歴' not in t:t=t.replace('\n', '\n'+note,1);oldlog.write_text(t)
print('current docs and dated history updated')
