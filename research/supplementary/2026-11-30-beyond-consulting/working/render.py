# -*- coding: utf-8 -*-
"""Create readable Markdown and native Notion payloads from reviewed current data."""
import json,html
from pathlib import Path
B=Path(__file__).resolve().parent.parent
read=lambda f:json.loads((B/f).read_text())
C=read('candidates.json');R=read('reserve.json');S=read('sources.json');ST=read('stats.json');NM=read('notion-map.json')
SM={s['id']:s for s in S}
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def stxt(x):return '\n'.join('- '+v for v in x) if isinstance(x,list) else str(x)
def inline(x):return html.escape(str(x).replace('\n',' / '),quote=False).replace('|','｜')
def fmtread(s):
 return {'full_text':'本文確認','full_text_via_curl':'公開HTML本文確認','partial':'該当本文を確認','search_only':'検索本文のみ・直接本文未確認','mixed_direct_and_official_search':'直接本文と公式検索本文の混在'}.get(s['read_status'],s['read_status'])
def citation(s):return '['+s['title']+']('+s['url']+')' if s.get('url') else s['title']+'（同日チャット添付）'
def mention(url,label):return '<mention url="'+url+'">'+inline(label)+'</mention>'
def gate_table(c):
 lines=['| 比較資料 | 対象表記 | 値 | 同じ表のAccenture | 判定 |','| --- | --- | ---: | ---: | --- |']
 for x in c['ranking']['comparisons']:
  s=SM[x['source_id']];lines.append('| '+citation(s)+' | '+x['label']+' | '+str(x['value'])+' | '+str(x['reference'])+' | '+('以上' if x['comparison']=='above_or_equal' else '下回る')+' |')
 return '\n'.join(lines)

def candidate_md(c):
 srcs={s['id']:s for s in c['sources']}
 title=(c.get('display_id',c['id'])+'｜'+c['company']+'｜'+c.get('short_role',c['role']))
 lines=['# '+title,'','確認：2026-11-30 JST。'+('推薦区分'+str(c['tier'])+'（Codexの調査判断）' if 'tier'in c else '保留・追加比較')+'。本人の志望順位ではない。','','## 対象と活動','','- 企業：'+c['company'],'- 組織：'+c['unit'],'- 職種・活動名：'+c['role'],'- 軸：'+c['track'],'',c['activities'],'','## 確認した事実と出典','']
 for f in c['facts']:
  s=srcs[f['source_id']];status='【検索本文のみ】' if s['read_status']=='search_only' else ''
  lines.append('- '+status+f['claim']+' ['+f['source_id']+']('+s['url']+')')
 lines+=['','## 志向との対応（Codexの解釈）','','**AI**：'+c.get('fit_ai','未評価'),'','**IT**：'+c.get('fit_it','未評価'),'','**推薦理由**：'+c['recommendation'],'','**コンサルとの違い・相違点**：'+c['difference'],'','## 採用入口・国内接点','','**入口の状態**：'+c['entry']['status'],'',c['entry']['detail']+' [採用の根拠]('+c['entry']['url']+')','','**日本との接点**：'+c.get('japan_evidence','未確認'),'','**留保**：'+stxt(c['limitations']),'','## 公開技術情報の間接評価','','| 量 | 具体性 | 公式日本語本文 |','| --- | --- | --- |',f"| {c['tech'].get('quantity','未確認')} | {c['tech'].get('quality','未確認')} | {c['tech'].get('japanese','未確認')} |",'',c['tech'].get('detail',''),'','実際の技術力の測定や個人の配属保証ではない。','','## 就職偏差値の照合','',gate_table(c),'',c['ranking']['scope_note']+' '+c['ranking']['label'],'','## 出典台帳','']
 for s in c['sources']:
  lines+=['- **'+s['id']+'** '+citation(s)+'。公開／記事時点：'+str(s.get('published') or '明示なし')+'。確認：'+s['accessed']+'。'+fmtread(s)+'。'+s['summary']]
 if 'reserve_reason'in c:lines+=['','## 今回の主表に入れなかった理由','',c['reserve_reason']]
 return '\n'.join(lines)+'\n'

def candidate_notion(c):
 srcs={s['id']:s for s in c['sources']}
 t=c['tier'];color={1:'purple_bg',2:'blue_bg',3:'green_bg'}[t]
 body=f'''<callout icon="{'⭐' if t==1 else '🔷' if t==2 else '🔎'}" color="{color}">
**{c['display_id']}｜{c['track']}｜{c['company']}**

{c['recommendation']}
</callout>

<date start="2026-11-30" /> 時点の補助調査。Codexの推薦であり、本人の志望順位・応募決定ではありません。

## ここでできる活動

**組織**：{c['unit']}

**職種・活動**：{c['role']}

{c['activities']}

採用名そのものと、部門の仕事から抜き出した活動名は区別して読みます。入口は下欄で確認。

## 根拠となる事実

'''
 for f in c['facts']:
  s=srcs[f['source_id']];status='**参考：検索本文のみ／直接本文未取得** ' if s['read_status']=='search_only' else ''
  body+='- '+status+f['claim']+' '+citation(s)+'\n'
 body+=f'''
## あなたの志向との対応｜Codexの判断

<columns>
<column ratio="50">
<callout icon="🤖" color="purple_bg">
**AIの志向**

{c['fit_ai']}
</callout>
</column>
<column ratio="50">
<callout icon="💻" color="blue_bg">
**ITの志向**

{c['fit_it']}
</callout>
</column>
</columns>

### 魅力と、コンサルから変わる点

{c['difference']}

### 留保・相違点

{stxt(c['limitations'])}

## 日本での仕事と、新卒の入口

<callout icon="🚪" color="yellow_bg">
**{c['entry']['status']}**

{c['entry']['detail']}
</callout>

[採用入口の根拠]({c['entry']['url']})

**国内との接点**：{c['japan_evidence']}

仕事内容への適合、国内新卒制度、28卒の現在受付、当該組織への配属を別々に扱っています。

## 技術情報をどう読んだか

| 公開情報の量 | 説明の具体性 | 公式日本語本文 |
| --- | --- | --- |
| {c['tech'].get('quantity','未確認')} / 3 | {c['tech'].get('quality','未確認')} / 3 | {c['tech'].get('japanese','未確認')} |

{c['tech']['detail']}

会社の技術力や個人の担当を直接測定した値ではありません。

## アクセンチュア以上という条件の照合

{gate_table(c)}

**{c['ranking']['label']}**。{c['ranking']['scope_note']}

## 出典・確認範囲

'''
 for s in c['sources']:
  body+='- '+citation(s)+'｜'+str(s.get('published') or '公開日明示なし')+'｜'+fmtread(s)+'。'+s['summary']+'\n'
 body+='\n'+mention(NM['tiers'][str(t)]['url'],'推薦一覧へ戻る')+'\n\n'+mention(NM['root']['url'],'補助調査の全体へ')
 return body

pages=[]
for c in C:
 path=B/'candidates'/(c['display_id']+'-'+c['id']+'.md');path.write_text(candidate_md(c))
 pages.append({'key':c['id'],'tier':c['tier'],'page':{'properties':{'title':c['display_id']+'｜'+c['company']+'｜'+c['short_role']},'icon':'🤖' if c['track']=='AI' else '💻' if c['track']=='IT' else '🔗','full_width':True,'content':candidate_notion(c)}})
(B/'additional').mkdir(exist_ok=True)
for c in R:(B/'additional'/(c['id']+'.md')).write_text(candidate_md(c))
dump(B/'working/notion-candidate-payloads.json',pages)
# One concise status badge; keep the full precise entry on each candidate page.
def entry_badge(c):
 x=c['entry']['status'];d=c['entry']['detail']
 if c['id'] in ('R03','R04','R05'):return '🔴 27卒終了／28受付未確認'
 if '経験者' in x or 'DD&T直接' in x:return '🟠 新卒の直結未確認'
 if '終了' in x:return '🔴 確認回・領域は終了'
 if '本文27卒'in x or '27卒'in x:return '🟡 27卒本文／28別確認'
 if '28卒オープン選考受付'in x or '28卒募集確認'in x or '28卒本選考公開'in x:return '🟢 28卒の募集表示'
 if 'インターン公開'in x:return '🔵 28/29卒インターン'
 return '🟡 制度・登録と受付を分離'

def table(cs,native=False):
 if not native:
  out=['| ID | 企業・部門／職種 | 軸 | 推薦理由（Codex） | 主な相違点・入口 |','| --- | --- | --- | --- | --- |']
  for c in cs:out.append('| '+c['display_id']+' | ['+c['company']+'／'+c['short_role']+'](candidates/'+c['display_id']+'-'+c['id']+'.md) | '+c['track']+' | '+c['recommendation']+' | '+c['difference']+' '+c['entry']['status']+' |')
  return '\n'.join(out)
 out=['<table fit-page-width="true" header-row="true">','<colgroup><col width="55" /><col width="300" /><col width="330" /><col width="250" /><col width="205" /></colgroup>','<tr color="gray_bg"><td>ID</td><td>企業・部門／職種 → 詳細</td><td>なぜ勧めるか｜Codexの判断</td><td>コンサルから変わる点</td><td>採用入口の状態</td></tr>']
 for c in cs:
  m=NM.get('candidates',{}).get(c['id']); url=m['url'] if m else ''
  label=c['track']+'｜'+c['company']+'／'+c['short_role']
  gate=' <span color="orange">偏差値は資料差あり</span>' if c['ranking']['disagreement'] else ''
  badge='<span color="'+('purple' if c['track']=='AI' else 'blue' if c['track']=='IT' else 'green')+'">'+c['track']+'</span><br />'
  out.append('<tr><td>'+c['display_id']+'</td><td>'+badge+ (mention(url,label) if url else inline(label))+gate+'</td><td>'+inline(c['recommendation'])+'</td><td>'+inline(c['difference'])+'</td><td>'+inline(entry_badge(c))+'</td></tr>')
 out.append('</table>');return '\n'.join(out)

intro='''# コンサル前提を外して、何を選ぶか

2026-11-30 JST。コンサル中心の本線を維持した、選択肢を広げるための補助調査。

## 結論（Codexの判断）

最も自然に広がるのは、**自社のAI・業務変革を設計して実現する仕事**。ソニーDX、サントリーD&T、トヨタ情報システム、MUFGのAI推進・社内デリバリー、SMBCデータサイエンス、丸紅DI等が具体的である。自社の課題・データ・利用者を継続して持ち、実装から構想へ学びを戻せる点が本人の志向と重なる。

次に、**自社AIプロダクトを作る仕事**。PFN、リクルートML、LINEヤフーAI等は、知の活用を製品の品質・利用者価値へ直接結び付ける。ただし、企業全社の変革より特定プロダクトに重心が移る。

IT側では、ソニーDevSecOps、サントリーIT、東京ガス開発、任天堂コーポレートシステム、Amazon SDE等。構想と実装運用の接続を、自社システムや製品を所有する立場で経験できる。AIの担当を保証しないIT職は分けている。

Microsoft CSA、AWS SA/ProServe等の**技術企業側の設計・実現**も有力。顧客支援は残るが、自社技術への深さを得やすい。自社製品の採用、技術営業、コーディング責任の差がある。

これは各候補の出典付き事実からの統合判断であり、全ての企業・全ての配属先の実態を直接測定した結論ではない。

## 条件と数

- コンサル企業・顧客支援を必須にしない。ITとAIを別評価、AIの関心をより重視。
- 探索の偏差値条件は、同じ比較資料内でAccenture以上。画像ではBC/DC65、別表ではその表のAccenture値。異なる表の絶対値を平均しない。
- 推薦は50活動・職種（20＋15＋15）、32企業。職務調査は41企業71活動、保留21活動。
- 公式154 URLを参照。全文／該当本文／検索断片のみの確認を区別。149社表記の一次スクリーニングはランキング表確認であり、149社の職務詳細精読ではない。
- 募集・資格・配属は適合度と別評価。28卒登録だけで専門職が現在募集中としない。

区分内の順番は厳密な点数順位ではない。企業の採用難易度を適合度の点数に加算しない。
'''
res=[intro]
for t,title in [(1,'特におすすめ20件'),(2,'次におすすめ15件'),(3,'条件を確認して比較したい15件')]:res+=['','## '+title,'',table([c for c in C if c['tier']==t])]
res+=['','## 表から先に確認したい分岐','','- 自社の全社変革に最も惹かれるか、自社AI製品を作ることに惹かれるか。','- ITでは自分で設計・実装・運用を担いたいか、業務・投資・ベンダーを統合して推進したいか。','- 技術営業・製品導入支援は顧客接点が残る。コンサル前提を外す探索でも、適合があれば残してよい。','- 配属の確実性と仕事内容の適合のどちらをどれほど重視するかは、本人の次の判断。','','詳細な根拠と相違点は候補別ページ。現在の本人志望順位・応募順へ自動反映しない。']
(B/'RESULTS.md').write_text('\n'.join(res)+'\n')
# Human-readable coverage and gate audit.
lines=['# 探索範囲と就職偏差値の照合','','確認：2026-11-30。参照したRANK-Tの帯別表493表記のうちAccenture65以上149表記を抽出。ここでいう抽出はランキング表の確認であり、全149社の採用・技術記事を深く調べた意味ではない。添付表・別の比較表と照合し、追加候補も探索した。','','職務を調べたのは41企業71活動、推薦は32企業50活動。企業名だけの比較で終えず、実際の職務・国内接点・入口に分解した。未調査の企業に能力なしの判断は付けない。','','## 比較資料','','- ユーザー添付：出典媒体と算定法は画像内未確認。Accenture BC/DC65、戦略70、SE64を区別。','- '+citation(SM['RANK-T'])+'。編集部の目安。Accenture65。'+SM['RANK-T']['summary'],'- '+citation(SM['RANK-R-overall'])+'。同じ総合表内のAccenture60.9と比較。'+SM['RANK-R-overall']['summary'],'','## 調査企業の照合','','| 企業 | 添付表 / AC65 | T表 / AC65 | R総合表 / AC60.9 | 判定 |','| --- | --- | --- | --- | --- |']
for g in read('rank-comparisons.json'):
 d={x['source_id']:str(x['value'])+('以上' if x['comparison']=='above_or_equal' else '未満') for x in g['comparisons']}
 lines.append('| '+g['company']+' | '+d.get('RANK-ATTACHMENT','未掲載/照合なし')+' | '+d.get('RANK-T','未掲載/照合なし')+' | '+d.get('RANK-R-overall','未掲載/照合なし')+' | '+g['label']+' |')
lines+=['','資料差がある候補は、少なくとも一つの同一表内で条件を満たすため探索に採用した。これは全資料が一致したとの断定ではない。本人がより厳しく全資料一致を求める場合、当該候補は別枠で再検討する。','', 'みずほのGM/IBD/GCF、日本生命の資産運用、AmazonのAWSとConsumerなど、特殊部門の値を別の職務へ移植していない。会社単位の値は職種別難易度の証明ではない。','','## 未確認の範囲','','公開情報・今回参照した比較資料に限る。非公開のMyPage、配属後の個人担当、全サイトの全記事、全企業・全業界・全世界の職務を完全網羅したとはしない。検索本文だけの出典はその状態を明示し、確認済み本文と分けている。']
(B/'SCREENING.md').write_text('\n'.join(lines)+'\n')
# Public source index, no article bodies.
sl=['# 出典索引','','確認日：2026-11-30 JST。154の公式URLと、添付・ランキングを区別。原文全文は保存しない。URLの多さは独立した実証研究の数ではない。','','| ID | 資料 | 公開・記事時点 | 確認範囲 |','| --- | --- | --- | --- |']
for s in S:sl.append('| '+s['id']+' | '+citation(s)+' | '+str(s.get('published') or '明示なし')+' | '+fmtread(s)+' |')
(B/'SOURCES.md').write_text('\n'.join(sl)+'\n')
# Root native content, generated again after child page IDs have been stored.
root=f'''<callout icon="🧭" color="purple_bg">
**コンサル中心の本線を維持した、選択肢を広げる補助調査。**

コンサル企業・顧客への支援という前提を一旦外し、ITとAIを別々に評価しました。AIへの関心をより重視しています。保存先の「JTC」という名称に限らず、外資の技術企業も含みます。
</callout>

## 今回の方針

1. 企業から探索し、**部門・職種・具体的な活動**まで分けて比較する。
2. 就職偏差値は**同じ資料内でアクセンチュア以上**。添付表だけに固定せず、資料間の違いも表示する。
3. 公式採用・技術・事例・幹部発信を照合。**事実 → 志向との対応 → 推薦理由 → 相違点**を分ける。
4. 技術情報の厚さ・具体性、公式日本語本文、国内の活動を確認。会社の能力と本人の担当・配属は分ける。
5. 推薦は**50件＝20＋15＋15、32企業**。本人の志望順位や応募決定の変更ではない。

## まず、どんな広がりが見つかったか｜Codexの判断

<columns>
<column ratio="34">
<callout icon="🏢" color="purple_bg">
**自社のAI・業務変革を実現する**

Sony DX、サントリー、トヨタ、MUFG、SMBC、丸紅等。自社の課題と利用者を継続して持ち、構想を実装・改善へ戻す。
</callout>
</column>
<column ratio="33">
<callout icon="🛠️" color="blue_bg">
**自社プロダクト・ITを作り育てる**

PFN、リクルート、LINEヤフー、任天堂、Amazon等。設計判断の結果を、製品や基盤の成長として長く追える。
</callout>
</column>
<column ratio="33">
<callout icon="☁️" color="green_bg">
**技術企業側で設計・実現する**

Microsoft、AWS、Cisco等。顧客支援は残るが自社技術への深さを得る。技術営業と実装職の差に注意。
</callout>
</column>
</columns>

**最も自然な広がりは「自社の変革を技術で実現する当事者」になること。** 一方、AI製品づくりは社会へ届く経路が直接的になりますが、全社変革より製品へ対象が絞られます。IT側では、開発・運用から設計判断を深める役割と、企画・PM中心の役割を分けました。

<callout icon="👀" color="yellow_bg">
**表の入口表示は、適合度とは別です。**

🟢28卒募集表示 ／ 🔵インターン ／ 🟡年度・受付・配属を別確認 ／ 🔴確認回・領域終了 ／ 🟠新卒の直結未確認。

「AI/IT」は両方を同一視した印ではなく、二つの適合を候補ページで別々に説明している印です。区分内の順は厳密な点数順位ではありません。
</callout>

'''
for t,title in [(1,'⭐ 特におすすめ：20件'),(2,'🔷 次におすすめ：15件'),(3,'🔎 条件を確認して比較したい：15件')]:
 root+='## '+title+'\n\n'+table([c for c in C if c['tier']==t],True)+'\n\n'
root+='## 読み進める入口\n\n'+mention(NM['method']['url'],'調査方法・偏差値の比較・確認範囲')+'\n\n'+mention(NM['reserve']['url'],'保留・追加比較：21活動')+'\n\n'
root+='**調査時点**：<date start="2026-11-30" />。41企業・71活動、公式154 URLを参照。本文全体45、該当箇所94、検索本文のみ14、直接本文と検索本文の混在1。全サイトの全記事を精読したという意味ではありません。\n\n'
root+='自己分析の入口：'+mention('https://app.notion.com/p/413161f280978137b783de3510325bee','ITアーキテクト')+' ／ '+mention('https://app.notion.com/p/413161f280978152bbaac99b57a18506','AI導入支援')+'。既存の'+mention('https://app.notion.com/p/40f161f280978009a9a0f7ba92ea2381','AI企業分析')+'は本線の資料として保持しています。'
method='''<callout icon="📚" color="blue_bg">
**事実と推薦を分けて読むための方法。**

本線のコンサル志向は維持。今回はコンサル企業・他者支援の条件を一旦外した補助調査です。
</callout>

## 偏差値条件の照合

画像はAccenture BC/DC65。戦略70、SE64は別表記。別資料では、その資料自身のAccenture値を基準にしました。異なる表の絶対値を平均していません。

探索は少なくとも一つの同一資料内で条件を満たすことを入口にし、複数資料の一致と不一致を残しました。資料差のある候補は一覧と詳細に明示しています。特殊部門の高い値を別のIT職へ移すことや、親会社の値を子会社の難度保証にすることはしません。

- 添付表：同日チャットの参考例。媒体・算定法は画像内で未確認。
- [就活・転職ランキング](https://techstudywork.jp/ranking)：編集部の目安。Accenture65。[算定方法](https://techstudywork.jp/about/methodology)。実測の学力偏差値ではありません。
- [就活の教科書・総合表](https://reashu.com/shukatsuhensachi/)：Accenture60.9。採用大学に基づく別の指標。同ページの別の業界表と混ぜません。元資料の基礎調査年は独立確認できていません。

'''
method+='\n'.join(lines[lines.index('## 調査企業の照合'):lines.index('## 未確認の範囲')])
method+='''

## 公式HPの読み方

| 見ること | 確認する根拠 | 読み替えないこと |
| --- | --- | --- |
| 技術情報の量 | 専門ハブ、複数テーマ、継続発信 | 記事件数＝実力順位 |
| 技術情報の具体性 | 構成、設計、実装、評価、運用 | 技術名の羅列＝実装力 |
| 国内接点 | 公式日本語の技術本文、日本の組織・案件・職務 | 日本語ナビ＝国内担当保証 |
| 個人の活動 | 新卒職務、社員の担当、チーム内の分担 | 会社の実績＝全員の担当 |
| 採用入口 | 年度・資格・受付・配属を分離 | 28登録＝専門職募集中 |

量・具体性の3段階は確認した公開情報の間接評価。未確認を能力不足としません。海外／日本、グループ／別法人、自社／顧客、方針／試作／本番／運用を分けました。幹部の方針と日々の仕事は、事例・職務で補っています。コンサルとの差は、一般的な外部顧客の案件支援との重心の比較です。全てのコンサル職を短期・助言中心とする意味ではありません。

## 推薦区分の意味

- ⭐20件：中核の志向と具体活動の対応が強い。
- 🔷15件：有力だが、活動の重心や技術実践の範囲に違いがある。
- 🔎15件：合う面と、専門化・担当・新卒接続の確認点を比べたい。

AI・ITは独立した評価です。単一の数値へ機械的に平均していません。入口が未確認の仕事も仕事内容の推薦には残し、その状態を明示しました。

## 確認範囲と限界

比較表の493表記からAccenture以上149表記を抽出し、添付・別表も照合。149表記はランキングの確認数で、149社の職務を詳細精読した数ではありません。職務調査は41企業71活動、推薦は32企業50活動、保留は21活動です。

公式154 URL：本文全体45、該当本文94、検索本文のみ14、直接本文と検索本文の混在1。検索断片だけの資料は候補ページに表示し、確認済み本文と分けました。同じ資料の別形式や同一サイトの発信は、独立した実証証拠の件数ではありません。

Notionは結論と候補別詳細、公開GitHubは出典対応・探索保留・補正の過程・読み戻しを保持。非公開MyPage、個人の配属後の担当、全ネット情報を完全網羅したとは扱いません。

## 照合で修正した重要な点

- SMBC：28MyPageはあるが、公開コース募集の学位要件は27卒相当。28専門要項と混ぜない。
- MUFG：AI-bowの基盤開発は経験者の実例。新卒の担当例は教育・利用分析等で、技術開発の保証にはしない。
- サントリー：旧部署名・2023年の試作実証と、2026年の組織・28卒職務を区別。
- LINEヤフー：ML領域、Cloud Platform領域だけ募集終了。別領域が開いていてもAI配属を保証しない。
- SAP STAR：学生Part Time。掲載期限経過、次回受付と正社員移行未確認。
'''
method+='\n'+mention(NM['root']['url'],'調査結果へ戻る')
reserve='''<callout icon="🗂️" color="gray_bg">
**主表に入れなかった21活動も、理由を残す。**

不採用・保留は「その会社に能力がない」という判断ではありません。活動への距離、偏差値条件、経験者向けの入口、同一採用枠内の比較などを区別しました。
</callout>

| 企業・部門／活動 | 今回の扱い・理由 | 入口 | 根拠 |
| --- | --- | --- | --- |
'''
for c in R:
 s=c['sources'][0];reserve+='| '+c['company']+'／'+c['role'].replace('|','｜')+' | '+c['reserve_reason']+' | '+c['entry']['status']+' | '+citation(s)+' |\n'
reserve+='\nNVIDIAは国内Agentic AI活動の公式資料を探索したものの、今回の東京求人本文取得が不足。Apple、JT、キーエンス等も探索候補として確認し、具体的な国内職務・新卒接続の照合が足りないものを主表に追加していません。会社名だけで件数を埋めていません。\n\n'+mention(NM['root']['url'],'推薦50件へ戻る')
dump(B/'working/notion-summary-payloads.json',{'root':root,'method':method,'reserve':reserve,'tiers':{str(t):'## 一覧\n\n'+table([c for c in C if c['tier']==t],True)+'\n\n'+mention(NM['root']['url'],'全体の結果へ戻る') for t in [1,2,3]}})
print('rendered',len(C),'main +',len(R),'reserve; candidate bytes',sum(len(p['page']['content'].encode()) for p in pages))
