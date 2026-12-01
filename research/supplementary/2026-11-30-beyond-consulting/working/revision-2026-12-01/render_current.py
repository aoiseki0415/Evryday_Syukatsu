# -*- coding: utf-8 -*-
"""Render the current v2 results and native Notion payloads, without external writes."""
import json,html
from pathlib import Path
from collections import Counter
W=Path(__file__).resolve().parent;B=W.parent.parent
read=lambda f:json.loads((B/f).read_text())
C=read('candidates.json');R=read('reserve.json');SM={s['id']:s for s in read('sources.json')};ST=read('stats.json');NM=read('notion-map.json')
def dump(f,x):(W/f).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def esc(s):return html.escape(str(s).replace('\n',' / '),quote=False).replace('|','｜')
def mention(u):return '<mention url="'+u+'" />'
def cite(i):
 s=SM[i];prefix='【検索本文のみ】' if s['read_status']=='search_only' else '【本文未取得】' if s['read_status']=='unavailable' else ''
 return prefix+'['+s['title']+']('+s['url']+')' if s.get('url') else s['title']+'（チャット添付）'
def cites(ids):return ' ／ '.join(cite(i) for i in dict.fromkeys(ids))
def bullets(x):return '\n'.join('- '+s for s in x) if isinstance(x,list) else str(x)
def readlabel(s):return {'partial':'該当本文','full_text':'本文全体','full_text_via_curl':'公開HTML本文','search_only':'検索本文のみ・直接未確認','unavailable':'本文未取得','mixed_direct_and_official_search':'直接本文＋検索本文'}.get(s,s)
def gate(c):
 out=['| 資料 | 表記 | 値 | 同表のAccenture | 判定 |','| --- | --- | ---: | ---: | --- |']
 for x in c['ranking']['comparisons']:out.append('| '+cite(x['source_id'])+' | '+x['label']+' | '+str(x['value'])+' | '+str(x['reference'])+' | '+('以上' if x['comparison']=='above_or_equal' else '下回る')+' |')
 return '\n'.join(out)+'\n\n'+c['ranking']['label']+'。'+c['ranking']['scope_note']
def source_list(c):
 return '\n'.join('- '+cite(s['id'])+'｜公開/取材：'+str(s.get('published') or '日付明示なし')+'｜確認：'+s['accessed']+'｜'+readlabel(s['read_status'])+'。'+s['summary'] for s in c['sources'])
def facts(c):
 out=[]
 for f in c['revision_facts']:
  out.append('- '+f['text']+' '+cites(f['source_ids']))
 if not out:out.append('- '+c['transformation']['transformation_fact']+' '+cites(c['transformation']['fact_source_ids']))
 return '\n'.join(out)
def priorfacts(c):
 return '\n'.join('- '+('**検索本文のみ** ' if SM[f['source_id']]['read_status']=='search_only' else '')+f['claim']+' '+cite(f['source_id']) for f in c['facts'])
def transform(c):
 a=c['transformation']; out=['| 観点 | 確認した活動からの判断・限界 |','| --- | --- |']
 for label,key in [('変える対象','transformation_scope'),('方針・意思決定との距離','decision_connection'),('構想と技術実践の接続','implementation_connection'),('若手・本人への接続','junior_connection'),('社会・事業への広がり','impact_evidence'),('変革と保守・管理の比重','maintenance_balance')]:out.append('| '+label+' | '+a[key].replace('|','｜')+' |')
 return '\n'.join(out)
def body(c,notion=False):
 a=c['transformation'];selected='tier'in c; title=c.get('display_id','参考')+'｜'+c['company']+'｜'+c['short_role']
 intro=('<callout icon="'+('⭐' if selected and c['tier']==1 else '🔎')+'" color="'+('purple_bg' if selected and c['tier']==1 else 'blue_bg' if selected else 'gray_bg')+'">\n**'+title+'**\n\n'+c['recommendation']+'\n</callout>') if notion else '# '+title+'\n\n**今回の推薦理由**：'+c['recommendation']
 out=[intro,'','更新：'+('<date start="2026-12-01" />' if notion else '2026-12-01 JST')+'。全社・事業変革を重視する補助調査V2。本人の志望順位・応募決定とは別。','','## この活動で何を変えるか','','**企業**：'+c['company'],'','**対象組織**：'+c['unit'],'','**職種・活動**：'+c['role'],'',c['activities'],'','正式採用職名、経験者の活動例、複数部門の活動単位を混同しない。','','## 今回の再確認・追加事実と出典','',facts(c),'','## 変革への関わり方｜Codexの判断','',transform(c),'','**判断の根拠**：'+a['transformation_fact']+' '+cites(a['fact_source_ids']),'','## ITとAI、それぞれの志向との対応','']
 if notion:
  out+=['<columns>','<column ratio="50">','<callout icon="🤖" color="purple_bg">','**AI**','',''+c['fit_ai'],'</callout>','</column>','<column ratio="50">','<callout icon="💻" color="blue_bg">','**IT**','',c['fit_it'],'</callout>','</column>','</columns>']
 else:out+=['**AI**：'+c['fit_ai'],'','**IT**：'+c['fit_it']]
 out+=['','## コンサルから変わる点・合わない可能性','',c['difference'],'',bullets(c['limitations']),'','企業の全社方針、部門の役割、個人の権限、社会的な成果は別の事実。全社利用の基盤や配布人数だけで全社変革が完了したとは判定していない。','','## 日本の新卒入口と、現在の受付','']
 e='**'+c['entry']['status']+'**\n\n'+c['entry']['detail']
 out+=[('<callout icon="🚪" color="yellow_bg">\n'+e+'\n</callout>') if notion else e,'','[採用入口の根拠]('+c['entry']['url']+')','',c['japan_evidence'],'','仕事内容への適合と、新卒制度・28資格・現在受付・専門配属は別。経験者向けの仕事も、今回は将来の活動候補として残す。','','## 基礎となる職務・実装事実','',priorfacts(c),'','基礎資料の確認日は出典台帳を参照。11/30の確認を、全資料12/1の再精読へ読み替えない。旧組織資料はその時点を明示。','','## 技術情報の厚さと国内接点','','| 公開情報の量 | 具体性 | 公式日本語本文 |','| --- | --- | --- |', '| '+str(c['tech'].get('quantity','未確認'))+' / 3 | '+str(c['tech'].get('quality','未確認'))+' / 3 | '+c['tech'].get('japanese','未確認')+' |','',c['tech'].get('detail',''),'','公開情報からの間接評価であり実力の測定ではない。今回の変革志向の順位とは別。','','## 偏差値条件の同一資料内比較','',gate(c),'','## 出典と確認範囲','',source_list(c)]
 if not selected:out+=['','## 今回の主表に入れなかった理由','',c['reserve_reason']]
 if notion:out+=['',mention(NM['root']['url'])]
 return '\n'.join(out)+'\n'
def badge(c):
 i=c['id'];x=c['entry']['status']
 if i.startswith('R0') and i in ['R03','R04','R05','R09']:return '🔴27卒終了／28未確認'
 if i in ['P06','P07','P20','I12','I16','F15']:return '🟠経験者例／新卒直結未確認'
 if i in ['R08','I21','I23','F25','F24']:return '🟠部門活動／専門配属未確認'
 if i=='I22':return '🟠27DX募集なし／28未確認'
 if i=='R10':return '🔴掲載IT回終了／28別確認'
 if i=='P03':return '🟡現在受付・提出可否未確認'
 if i in ['R01','R02']:return '🟢28日程あり／第1期終了'
 if '終了' in x:return '🔴確認回・領域は終了'
 if '27' in x:return '🟡27本文／28別確認'
 if '28卒オープン' in x or '28卒募集確認' in x or '28卒本選考公開'in x:return '🟢28卒募集表示'
 if i=='P17':return '🔵28/29卒インターン'
 return '🟡制度・登録と受付を分離'
def table(cs,native=False):
 if not native:
  o=['| ID | 企業・部門・職種 | 軸／変革対象 | 推薦理由 | 相違点・入口 |','| --- | --- | --- | --- | --- |']
  for c in cs:o.append('| '+c['display_id']+' | ['+c['company']+'／'+c['short_role']+'](candidates/'+c['id']+'.md) | '+c['track']+'／'+c['transformation']['transformation_scope']+' | '+c['recommendation']+' | '+c['difference']+' '+badge(c)+' |')
  return '\n'.join(o)
 o=['<table fit-page-width="true" header-row="true">','<colgroup><col width="55" /><col width="280" /><col width="340" /><col width="250" /><col width="190" /></colgroup>','<tr color="gray_bg"><td>ID</td><td>企業・部門／職種 → 詳細</td><td>変革の対象と、推薦理由</td><td>コンサルから変わる点</td><td>採用入口（適合度とは別）</td></tr>']
 for c in cs:
  m=NM.get('candidates',{}).get(c['id']);u=m['url'] if m else ''
  name=mention(u) if u else esc(c['company']+'／'+c['short_role'])
  conflict='<br /><span color="orange">偏差値は資料差あり</span>' if c['ranking']['disagreement'] else ''
  b='<span color="'+('purple' if c['track']=='AI' else 'blue' if c['track']=='IT' else 'green')+'">'+c['track']+'</span><br />'
  o.append('<tr><td>'+c['display_id']+'</td><td>'+b+name+conflict+'</td><td><b>'+esc(c['transformation']['transformation_scope'])+'</b><br />'+esc(c['recommendation'])+'</td><td>'+esc(c['difference'])+'</td><td>'+esc(badge(c))+'</td></tr>')
 return '\n'.join(o+['</table>'])
intro='''<callout icon="🧭" color="purple_bg">
**全社・事業の変革を構想し、技術で実現する側へ。**

「大きな変革にワクワクする」「保守・管理より変革」「将来は全社の方針や事業を変えたい」を加えて再評価した更新版です。コンサル中心の本線を維持する補助調査。今回はコンサル企業・顧客支援を必須にせず、自社の変革も比較します。
</callout>

更新：<date start="2026-12-01" />。前回の一覧・詳細をこの版へ更新。古い推薦を現行表へ併記していません。

## 今回の方針

1. ITとAIは独立して見る。AIへの関心をより重視する。
2. **全社・事業の「何を変えるか」への関与**を優先し、技術の構想と実践の接続も残す。
3. 全社で使うツール・基盤と、経営・業務・組織を変える仕事を区別する。会社の大きさを本人の影響力に置き換えない。
4. 偏差値は同じ資料内でAccenture以上。資料差は隠さず、職種の難易度や技術力の保証にはしない。
5. 公式HP・新卒HP・技術記事・案件・幹部と担当者の発信を照合し、**事実／Codexの推薦判断／未確認**を分ける。

## 調べ直した結論｜Codexの判断

**事業会社のIT部門にも、自分たちで課題と改革テーマを定め、事業を変える仕事があります。** 一方、社内ITならどこでも同じようにできる、とは確認できませんでした。企業名より、変革を担う組織と役割を選ぶことが大切です。

<columns>
<column ratio="34">
<callout icon="🏢" color="purple_bg">
**全社・事業を変える当事者**

サントリーDX戦略、丸紅VCO、三井物産、P&G ITなど。事業・人材・業務と技術をつなぐ。今回もっとも優先。
</callout>
</column>
<column ratio="33">
<callout icon="✨" color="green_bg">
**新しい価値を実装する**

ソニー、トヨタ、LINEヤフー、東京ガスCoEなど。実際に動かして変化を作る。全社方針とプロダクトの判断は別。
</callout>
</column>
<column ratio="33">
<callout icon="☁️" color="blue_bg">
**技術企業から変革を促す**

AWS Business／ML、Microsoftなど。経営課題と技術の橋渡し。自社製品や顧客支援の比重は残る。
</callout>
</column>
</columns>

### 前回の読みをどう判断し直したか

- **維持し、根拠を強調**：ソニーD05、トヨタ社内DX、銀行AI推進、LINEヤフーAI開発。技術を実際の課題へ使う読みは妥当でした。
- **優先を上げる**：サントリーDX戦略、P&G IT。前回は技術実装への距離を重く見ましたが、今回は変革テーマを主導する点を重く評価。
- **同じ会社でも見る場所を変える**：味の素は情報システムの維持管理側とDX側、JPXは取引基盤側と新規データ事業側、三菱商事は共通AI基盤と事業変革TFを分ける。
- **相対優先を下げる**：任天堂コーポレートIT、DISCO社内アプリ、一般的な基盤・アプリ開発など。技術適合は残りますが、全社・事業変革へ近い候補を主表で優先。

P&GのITが自らビジネスプロセスを変えるという[公式FAQ](https://japan.pg.com/careers/it/)と、三井物産の事業側AI組織の[CDIO説明](https://www.mitsui.com/jp/ja/ir/library/online2026/message/cdio.html)、若手の判断・実装が具体的な[LINEヤフー社員記事](https://www.lycorp.co.jp/ja/recruit/interview/20890/)が、この区別を考える強い材料です。各候補ページに正確な出典・留保を置きました。

<callout icon="👀" color="yellow_bg">
**環境の推薦と、いま応募できる職種は別です。**

50活動を20／15／15で比較。各区分内の順は厳密な点数順位ではありません。経験者の職務例・部門活動も含み、28卒の受付・配属は別表示。AI／ITは独立評価。

全社の方針・事業に触れる可能性、日常業務、若手の権限、社会的成果の大きさはそれぞれ確認します。会社の方針発表だけで、本人が最初から全社戦略を決められるとは判断していません。
</callout>
'''
# Resolve the P&G FAQ to the exact source used, never a guessed URL.
pg=next(c for c in C if c['id']=='I19');pgsource=SM['V2I034']['url'];intro=intro.replace('https://japan.pg.com/careers/it/',pgsource)
root=intro+'\n'
for t,label in [(1,'⭐ 特におすすめ：20件'),(2,'🔷 次におすすめ：15件'),(3,'🔎 その次におすすめ：15件')]:root+='\n## '+label+'\n\n'+table([c for c in C if c['tier']==t],True)+'\n'
root+='\n## 方法・主表外の候補\n\n'+mention(NM['method']['url'])+'\n\n'+mention(NM['reserve']['url'])+f'\n\n再評価対象は{ST["investigated_companies"]}企業{ST["investigated_roles"]}活動、推薦は{ST["main_companies"]}企業50活動。今回公式{ST["revision_official_unique_urls"]} URLを取得・再読（新規35、前回98の再確認）。出典全体は重複URLを除いて189。検索本文のみ・未取得を本文確認と混ぜず、資料ごとの確認日を残しています。全ネット情報や全企業サイトの完全網羅を意味しません。\n'
method='''# 更新版の判断方法

12/1の追加説明を採用したV2。コンサル中心の本線を変える判断ではありません。「コンサル企業でなければならない」という前提を外し、活動単位で比較します。AWS等の企業内のコンサル活動を一律禁止する趣旨ではありません。

## 何を優先したか

| 優先する観点 | 確認する証拠 | その証拠だけでは言えないこと |
| --- | --- | --- |
| 変革の対象 | 全社・事業・組織・業務をどう変える職務か | 全社に配るAI基盤＝全社方針の転換 |
| 方針への関与 | 課題の発見、改革テーマ、事業計画、意思決定者との協働 | 大企業の所属＝本人の権限が大きい |
| 構想と実現 | 技術選定、設計、試作、本番、改善を構想へ戻す | 自らコードを書く量＝影響力 |
| 多専門性 | 事業・人材・業務・AI/ITの同じ目的での協働 | 社内に専門家がいる＝同じ案件で協働 |
| 社会への到達 | 実際の利用者・顧客・現場、提供価値、成果の段階 | 利用人数・売上規模＝個人の社会成果 |
| 個人への接続 | 新卒職務、若手担当、経験者の役割、配属経路 | 役員の方針＝新人の仕事内容 |

保守・管理の負担が少ない比率を測定したわけではありません。変革を続けるための運用・改善は実践知を得る重要な接点であり、本人が保守専業を望んでいないことと両立します。

## 偏差値の制約

前回と同じ資料内比較を継承。添付はAC BC/DC65、戦略70、SE64を分離。Tは編集部の非統計的目安でAC65、R全体表は採用大学の指標でAC60.9。尺度間の絶対値を平均せず、少なくとも一つの同一表で以上を確認し、反対の表も表示します。高い特殊部門の値、親会社の値を別職務・子会社へ移植しません。

追加FRはT65=AC65に対し添付57<65。資料差を明示した条件付きです。会社単位の掲載値でありDTS職務そのものの難易度保証ではありません。

## 公式HPと情報の強さ

公開技術の量と具体性を別々に1〜3で示す従来の方法を継承。実際の技術力の測定・全記事数の悉皆調査とは区別します。公式日本語本文と、国内組織・案件・職務を別に確認。海外の例を日本職務へ、経験者例を新卒配属へ転用しません。幹部発言、募集職務、現場の案件、若手の活動を相互補完的に読みます。

12/1に再読した資料と11/30の基礎資料を出典ごとの日付で分離。記事の公開日が不明なら不明とします。事実は要約と出典リンク、推薦理由はCodexの判断、未確認は留保と明記。デモ・試作、稼働、計画、将来目標、自己申告の成果を分けます。

## 50件と主表外の意味

20／15／15は単一の機械的な点数順位ではなく、今回の目的との比較判断。上位ほど全社・事業変革と技術の接続を優先しています。募集終了は仕事の適合を否定せず、経験者向けは長期の活動候補として入口を強く表示。唯一の一括探索制約は偏差値であり、新卒直結を新たな自動除外条件にしていません。

丸紅は2026/4のVCOへ現組織名を訂正、JPXは27募集本文と28登録を分離、AWS SAは12/1本文で受付開始を再確認できず現行受付未確認へ訂正。日銀SEの新制度接続も主表外詳細で訂正。前回が正しかった部分も維持・強調し、単なる追記で二つの現行版を併存させていません。
'''
method+='\n## 調査の到達範囲\n\n'+f'80活動すべてに再評価記録。公式133 URLのうち該当本文88、本文全体35、公開HTML本文4、検索本文のみ5、未取得1。新しい35 URLに加え前回98 URLを再確認しました。取得できた各資料の関連箇所を読む方法であり、133件の全文章や全ネットの完全精読ではありません。前回の493表記/149以上のランキング抽出は企業探索の履歴で、149社の職務調査を実施した数ではありません。\n\n'+mention(NM['root']['url'])
reserve='<callout icon="🗂️" color="gray_bg">\n**今回の主表外：30活動**\n\n保留理由は仕事内容の相対差、証拠の不足、偏差値の条件などを分けています。企業の能力がない、保守しかない、という判定ではありません。前回の推薦から移した詳細ページもこの下で現行評価へ更新。\n</callout>\n\n| 活動 | 今回の理由 | 採用の留保 | 根拠 |\n| --- | --- | --- | --- |\n'
for c in R:reserve+='| '+c['company']+'／'+c['short_role']+' | '+c['reserve_reason']+' | '+c['entry']['status']+' | '+cites(c['transformation']['fact_source_ids'][:2])+' |\n'
reserve+='\n'+mention(NM['root']['url'])
payloads={}
for c in C+R:
 folder='candidates' if 'tier'in c else 'additional';(B/folder).mkdir(exist_ok=True)
 (B/folder/(c['id']+'.md')).write_text(body(c))
 if c['id'] in NM.get('candidates',{}) or 'tier'in c:payloads[c['id']]=dict(title=(c.get('display_id','主表外')+'｜'+c['company']+'｜'+c['short_role']),content=body(c,True),tier=c.get('tier'))
# Remove only the prior generated candidate names. The pinned v1 Git commit preserves history.
for p in (B/'candidates').glob('*.md'):
 if p.stem not in {c['id'] for c in C}:p.unlink()
for p in (B/'additional').glob('*.md'):
 if p.stem not in {c['id'] for c in R}:p.unlink()
dump('notion-candidates.json',payloads)
dump('notion-summary.json',dict(root=root,method=method,reserve=reserve,tiers={str(t):'## 現行の一覧\n\n'+table([c for c in C if c['tier']==t],True)+'\n\n'+mention(NM['root']['url']) for t in [1,2,3]}))
results='# 全社・事業変革を重視した補助調査｜現行V2\n\n2026-12-01。前回の推薦結果を更新。本人の志望順位・応募判断ではない。\n\nIT/AIは独立、AI関心をより重視。コンサル企業・顧客支援を必須にしない範囲を維持し、変革対象と意思決定・技術実践の接続を優先。\n\n'
for t,label in [(1,'特におすすめ20'),(2,'次におすすめ15'),(3,'その次におすすめ15')]:results+='## '+label+'\n\n'+table([c for c in C if c['tier']==t])+'\n\n'
results+='主表外30は[保存範囲](SCREENING.md)と[reserve.json](reserve.json)、全80活動の再評価は[assessments.json](assessments.json)。前回との差は[CHANGES.md](CHANGES.md)へ。\n'
(B/'RESULTS.md').write_text(results)
changes=read('revision-changes.json');cs=Counter(c['classification'] for c in changes)
ct='# V1からV2への再評価｜時点を分けた差分\n\n旧版：2026-11-30、Git c206d92。現行：2026-12-01。古い候補表を現在の推薦として再掲しない。\n\n'+' ／ '.join(k+str(v)+'件' for k,v in cs.items())+'\n\n| 活動 | 前回区分 | 現行区分 | 判断 | 理由 |\n| --- | --- | --- | --- | --- |\n'
for c in changes:ct+='| '+c['id']+' '+c['company']+'／'+c['activity']+' | '+str(c['previous_tier'] or '主表外/新規')+' | '+str(c['current_tier'] or '主表外')+' | '+c['classification']+' | '+c['reason']+' |\n'
(B/'CHANGES.md').write_text(ct)
(B/'SOURCES.md').write_text('# 出典台帳｜現行V2\n\n12/1再確認・追加133 URL（新規35、再確認98）。従来と合わせた公式189 URL。URL単位の重複と証拠の独立性は別。各候補の事実へsource_idで対応し、元記事全文は保存しない。\n\n'+'\n'.join('- **'+s['id']+'** '+cite(s['id'])+'｜'+s['accessed']+'｜'+readlabel(s['read_status'])+'。'+s['summary'] for s in SM.values())+'\n')
print('rendered',len(C),'main',len(R),'reserve',len(payloads),'Notion candidate updates/creates')
