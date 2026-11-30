# -*- coding: utf-8 -*-
"""Build dated research artifacts from reviewed evidence; no external writes."""
import json,re
from pathlib import Path
from collections import Counter
B=Path(__file__).resolve().parent.parent; W=B/'working'
def read(p):return json.loads(p.read_text())
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
allc=sum([read(W/f) for f in ['root.json','platforms.json','industry.json','finance-trading.json']],[])
border=read(W/'finance-trading-borderline.json')
by={c['id']:c for c in allc}
tiers={1:'I01 I05 I03 I07 F03 F04 F01 F07 F06 R01 R03 R06 P01 P04 P03 I02 I04 I09 I17 P17'.split(),2:'P08 P15 I08 I10 I11 I14 I13 F02 F05 F08 F10 F11 F20 F21 R02'.split(),3:'P02 P06 P13 P14 I06 I12 I16 I18 I19 I21 F09 F13 R04 R05 R07'.split()}
assert [len(tiers[i]) for i in [1,2,3]]==[20,15,15]
selected=sum(tiers.values(),[]);assert len(set(selected))==50
shorts=dict(s.split('|',1) for s in '''I01|DX・データサイエンティスト＆AIエンジニア
I02|DX・DevSecOpsエンジニア
I03|D&T・データサイエンス／AIエンジニアリング
I04|D&T・ITエンジニアリング
I05|D&T・先端技術リサーチ／エンジニアリング
I06|D&T・DX戦略企画
I07|情報システム・生成AI業務変革／アプリ開発
I08|情報システム・クラウド基盤
I09|DX・ソフトウェアエンジニアリング
I10|DX・データサイエンス
I11|医療IT・ソフトウエア／AI開発基盤
I12|IT戦略・アプリ／データアーキテクチャ
I13|情報システム・基幹／基盤の企画設計
I14|社内IT・Webアプリ開発
I16|DX・AIエンジニア【経験者の職務例】
I18|データ分析基盤開発
I17|コーポレートシステム開発
I19|IT・プロダクトマネージャー
I21|DD&T・日本のAI／デジタル実装【部門活動】
F01|データサイエンス・AI企画／システム化
F02|IT・デジタル・金融IT戦略
F03|AI推進・AI-bowの企画開発
F04|社内コンサル＆デリバリー・業務改革
F05|システム・デジタル・設計開発／PM
F06|デジタル総合戦略・DX R&D／事業実装
F07|デジタル・イノベーション・AI開発
F08|IT・デジタル戦略・生成AIラボ
F09|デジタル・AI・事業実装の推進
F10|AI・IT戦略・自社AI基盤
F11|SPEC・IT戦略
F13|DSコース・取引所システム開発運用
F20|Engineering・ソフトウェア開発
F21|Technology・アプリ開発運用
P01|Cloud Solution Architect
P02|Solution Engineer【技術営業】
P03|Solutions Architect
P04|ProServe・ML Engineer
P06|AI Customer Engineer【経験者】
P08|Solution Engineer【技術営業】
P13|Solution Engineer【技術営業】
P14|Associate Solutions Engineer
P15|Consulting Engineer
P17|自社EC・Software Development Engineer
R01|産業AI・ソリューションエンジニアリング
R02|教育・AIプロダクト開発
R03|データ推進・機械学習エンジニア
R04|データ推進・データエンジニア
R05|自社アプリ・ネイティブアプリエンジニア
R06|AIサービス・ML／バックエンド
R07|Infra Engineering・System／Network'''.splitlines())
# Corrections from independent primary-source QA. Working drafts remain dated history.
for c in allc:
 if c['id'] in ('F01','F02'):
  c['entry']['status']='国内新卒コース確認／本文27卒・28登録あり'
  c['entry']['detail']='募集要項本文は27卒相当（2027/9末までの学位取得）。28卒MyPageはあるが、当該コースの28要項・資格・受付は未確認。'
 if c['id']=='F03':
  c['limitations']+=' 記事で基盤技術開発を担うのはキャリア入行者。新卒入行者の担当例はAI教育・利用分析・浸透活動であり、新卒自身の技術開発担当を保証しない。'
  c['entry']['detail']+=' 掲載夏期インターンは2026/6/2応募終了、8–9月実施の履歴。'
  c['facts'].append({'claim':'記事の新卒入行者は教育・利用分析等を担当し、技術開発の担当者はキャリア入行。職務実績と新卒担当範囲を区別する。','source_id':'F-MUFG-AIBOW'})
 if c['id']=='F04':c['recommendation']=c['recommendation'].replace('F03が共通AI製品の発展なのに対し','AI-bow側が共通AI製品の発展なのに対し')
 if c['id']=='F03':c['difference']='外部顧客への案件ごとの支援より、自社の利用者・運用基盤を長く持つことに重心がある。'
 if c['id']=='I01':c['difference']='外部顧客への案件支援より、多様な自社グループ事業の継続的な変革に重心がある。'
 if c['id']=='F06':c['difference']='自社グループの事業価値を高めるための実装・R&Dに重心があり、投資・事業経営の視点も必要になる。'
 if c['id']=='R03':c['difference']='外部顧客ごとの提案より、自社サービスの成果と継続改善に比重がある。'
 for s in c['sources']:
  if s['id']=='SU1':s['summary']=s['summary'].replace('6職種','募集職務5区分')
  if s['id']=='F-SMBC-ENTRY':s['summary']+=' 募集本文の学位取得要件は2027/9末。28卒MyPageの存在を28本選考要項と同一視しない。'
  if s['id']=='F-MUFG-AIBOW':s['summary']+=' 基盤開発は経験者、新卒の担当例は教育・利用分析等。'
  if s['id']=='F-MUFG-INTERN':s['summary']+=' 掲載回は2026/6/2応募終了、8–9月実施。'
 if c['id']=='P04':
  c['limitations']=[s for s in c['limitations'] if '直接抽出不足' not in s and '公式検索本文' not in s]
  for s in c['sources']:
   if s['id']=='P-AWS-ML':s['read_status']='full_text';s['summary']='2022年新卒入社のML研究出身者が、クラウド基盤・ML・業務アプリの設計構築と課題起点の生成AI活用を説明。独立QAと統合担当が直接本文を再取得して確認。'
 if c['id']=='P11':
  c['entry']['status']='掲載選考期限経過／次回未確認・学生Part Time'
  c['entry']['detail']='公式検索本文はES2026/8/15、開始10/1。通常の28卒正社員採用とは別。次回受付・正社員移行は未確認。'
 if c['id']=='P17':c['limitations'].append('28/29卒の関連STEM学士課程以上。東京オンサイト2027夏8–12週、ビザ支援が必要な場合は最低12週。言語水準を別求人から移植しない。')
 if c['id']=='P18':c['limitations'].append('説明はBachelor/Master/PhD、BasicはBachelor/Master。博士の対象性は個別確認。英語流暢必須、日本語は加点。')
 if c['id']=='P08':
  for s in c['sources']:
   if s['id']=='P-SF-GRAD':s['read_status']='mixed_direct_and_official_search';s['summary']+=' 独立QAでは職種タブ部分が抽出不足。SE職務は公式検索本文と一般ページの直接本文を組み合わせて確認。'
 # add stable full evidence maps
 c['track']='AI/IT' if c['track'] in ('both','AI/IT') else c['track']
 c['checked']='2026-11-30'
 if c['id'] in selected:
  t=next(t for t,v in tiers.items() if c['id'] in v); n=tiers[t].index(c['id'])+1
  c['tier']=t;c['display_id']='ABC'[t-1]+str(n).zfill(2);c['short_role']=shorts[c['id']]
  c['tier_note']={1:'本人の中核志向への適合と具体的な活動の根拠が強い。採用入口の確実性は別表示。',2:'有力な比較対象。重心・領域・実践範囲に違いがあり、上位群と比較する。',3:'適合する面はあるが、担当範囲、専門化、国内新卒からの接続等を確認して比較する。'}[t]
for c in border:
 c.setdefault('fit_ai','活動は近いが、偏差値ゲート未充足。');c.setdefault('fit_it','職務とゲートを別評価。');c.setdefault('japan_evidence','日本語公式職務。');c.setdefault('tech',{'quantity':None,'quality':None,'japanese':'あり','detail':'推薦ゲート未充足のため主表の評価から分離。'});c['checked']='2026-11-30'
# Gate values: each source retains its own Accenture reference.
image=read(W/'image-comparisons.json');im={r['company']:r for r in image['values']}
t=read(W/'ranking-screen.json');tm={r['company']:r for r in t}
r=read(W/'ranking-crosscheck.json');rm={r['company']:r for r in r}
ima={'Goldman Sachs':'ゴールドマン・サックス','Morgan Stanley':'モルガン・スタンレー','JPMorganChase':'JPモルガン','日本取引所グループ（JPX）':'日本取引所グループ','武田薬品':'武田薬品工業'}
ta={'Google':'Google Japan','アマゾンジャパン':'Amazon Japan','Goldman Sachs':'ゴールドマン・サックス','Morgan Stanley':'モルガン・スタンレー','JPMorganChase':'JPモルガン証券','P&Gジャパン':'P&G Japan','日本取引所グループ（JPX）':'日本取引所グループ','セールスフォース・ジャパン':'セールスフォース・ジャパン','武田薬品':'武田薬品工業','東京海上日動火災保険':'東京海上日動火災保険'}
ra={'Google':'グーグル','武田薬品':'武田薬品工業','富士フイルム':'富士フィルム','日本取引所グループ（JPX）':'日本取引所グループ','サントリーホールディングス':'サントリーグループ','アマゾンジャパン':'アマゾンジャパン'}
gates={}
for company in sorted({c['company'] for c in allc+border}):
 comps=[]
 if company in im or company in ima:
  x=im.get(company) or im.get(ima[company]);comps.append({'source_id':'RANK-ATTACHMENT','value':x['value'],'reference':65,'label':x['label'],'comparison':x['comparison']})
 if company in tm or company in ta:
  x=tm.get(company) or tm.get(ta.get(company,''))
  if x:comps.append({'source_id':'RANK-T','value':x['value_band'],'reference':65,'label':x['company'],'comparison':x['comparison']})
 if company in rm or company in ra:
  x=rm.get(company) or rm.get(ra.get(company,''))
  if x:comps.append({'source_id':'RANK-R-overall','value':x['value'],'reference':60.9,'label':x['company'],'comparison':x['comparison']})
 passing=[x for x in comps if x['comparison']=='above_or_equal']
 diff=bool(passing and any(x['comparison']=='below' for x in comps))
 gate={'company':company,'eligible':bool(passing),'comparisons':comps,'disagreement':diff,'label':('資料差あり' if diff else '同等以上を確認') if passing else '同等以上の根拠未充足','scope_note':'掲載企業・表記を探索する根拠。対象職種の難易度の保証ではない。'}
 if company=='アマゾンウェブサービスジャパン':gate['scope_note']+=' Amazon Japanの店舗系スコアは別主体として未転用。添付AWS表記を使用。'
 gates[company]=gate
for c in allc+border:c['ranking']=gates[c['company']]
main=[by[i] for i in selected]
assert all(c['ranking']['eligible'] for c in main),[c['company'] for c in main if not c['ranking']['eligible']]
reasons={'P05':'技術的な問題解決は合うが、主にサポートで構想・全社変革から距離。','P07':'Google FDEは実装適合があるが5年以上等の経験者要件、AI CEとの比較履歴へ。','P09':'主に技術サポート。導入構想・長期実装の主担当とは異なる。','P10':'Salesforce FDEは魅力的だが経験者5年以上。新卒からの接続未確認。','P11':'28卒学生プログラムだがPart Time。掲載ES期限経過、正社員移行未確認。','P12':'確認した日本2027 Academy回はfilled。28新卒経路未確認。','P16':'ネットワークの高度障害対応。深い技術実践はあるが構想志向から距離。','P18':'28卒入口と本番化は明確だが、モデル・アルゴリズム研究の比重が本人のAI活用志向と異なる。','I15':'AI実操業は近いが入口が研究開発中心。IT企画は確認した27卒で募集なし。','I20':'事業データの活用は近いが、DS/DEの専任配属と本人の実装範囲に未確認が多い。P&G ITの職務差の比較として保存。','F12':'日本生命のIT職は画像64、別表も今回の同等以上の根拠未充足。高い資産運用部門値は借用しない。','F14':'JPXデジタライゼーションは有力補足。同じDS入口の取引所開発を主表に採用し、活動差を履歴へ保存。','F15':'自社AI業務改革は近いが経験者要件2年以上。新卒専用の技術配属経路が未確認。','F16':'経験者職務で募集休止表示。現在応募可能な新卒専門職ではない。','F17':'経験者専門IT職。28総合職を当該技術職の配属保証へできない。','F18':'経験者専門職。SoEアプリとSoRの活動差はあるが新卒接続未確認。','F19':'システム業務は合うが28採用制度再編予定。27旧SEコースを28へ流用できない。','F22':'基盤職は有力だがF21と採用入口共通。仕事内容の差と配属留保を追加比較へ保存。','F23':'東京の職務は経験者。グローバルSE新卒制度を国内28へ転用できない。'}
reserve=[]
for c in allc+border:
 if c['id'] not in selected:
  c['reserve_reason']=reasons.get(c['id'],'活動は適合するが、就職偏差値の同等以上の根拠が不足。特殊部門の高い値は転用しない。');reserve.append(c)
# Canonical source table. Different URLs from same document are not independent evidence.
ss={}
for c in allc+border:
 for s in c['sources']:
  assert s['id'] not in ss or ss[s['id']]['url']==s['url'],s['id']
  if s['id'] not in ss:ss[s['id']]=dict(s,candidate_ids=[])
  ss[s['id']]['candidate_ids'].append(c['id'])
 for f in c['facts']:assert f['source_id'] in {s['id'] for s in c['sources']},(c['id'],f)
ss['RANK-ATTACHMENT']={'id':'RANK-ATTACHMENT','url':None,'title':image['title'],'published':'画像に11/1更新と表記','accessed':'2026-11-30','type':'user_attachment','read_status':'image_read','summary':image['origin'],'candidate_ids':[]}
ss['RANK-T']={'id':'RANK-T','url':'https://techstudywork.jp/ranking','title':'就職偏差値・就職難易度ランキング2026 全511社','published':'ページは2026/11/7更新表示、偏差値は2026/6/28更新表示','accessed':'2026-11-30','type':'ranking_publisher','read_status':'ranking_table_and_method','summary':'編集部が公開情報を参考に付ける目安。計算式による偏差値ではない。Accenture65。同一資料内の相対比較に限定。','method_url':'https://techstudywork.jp/about/methodology','candidate_ids':[]}
ss['RANK-R-overall']={'id':'RANK-R-overall','url':'https://reashu.com/shukatsuhensachi/','title':'就活の教科書：文理総合 企業入社難易度表','published':'ページは2026/11/25更新表示。基礎調査年の独立確認なし','accessed':'2026-11-30','type':'secondary_ranking','read_status':'ranking_table_and_method','summary':'同ページの総合表は採用大学の入試難易度に基づく指標を引用。Accenture60.9。他の業界別表や編集部の就職偏差値とは混ぜない。原資料へのアクセスはrobots制約。','candidate_ids':[]}
# Add same-source gate references per candidate (not job evidence).
for c in allc+border:
 for x in c['ranking']['comparisons']:ss[x['source_id']]['candidate_ids'].append(c['id'])
for s in ss.values():s['candidate_ids']=sorted(set(s['candidate_ids']))
dump(B/'candidates.json',main);dump(B/'reserve.json',reserve);dump(B/'sources.json',list(ss.values()));dump(B/'rank-comparisons.json',list(gates.values()))
# Keep only gate-positive initial index plus investigated companies, not a wholesale second-source republication.
positive=[{'company':x['company'],'source_id':x['source_id'],'value_band':x['value_band'],'reference':65,'depth':'ranking_table_only'} for x in t if x['comparison']=='above_or_equal']
screen={'checked':'2026-11-30','initial_index':{'source_id':'RANK-T','listed_by_band_read':len(t),'at_or_above_accenture':len(positive),'meaning':'ランキング表の企業表記確認。全社の職務を詳細調査した件数ではない。'},'gate_positive_index':positive,'investigated_companies':[dict(gates[k],recommended_count=sum(c['company']==k for c in main),detail_status='official_role_investigated') for k in sorted(gates)],'extra_exploration':['JT：公式採用から具体的IT職務を十分に確認できず','NVIDIA：Agentic AI東京経験者職務の検索情報、現行求人本文取得不足。主表へ未採用','Apple：技術企業として探索候補だが国内新卒と今回の構想実装職務の詳細照合は未完了','NTTデータ：添付64、既存IT志向資料は維持。今回の主表へ新規追加せず','キーエンス：技術営業と開発の重心、AI全社変革の職務接続の根拠が不足'],'uninvestigated_scope':'149表記すべての採用・技術記事を精読したわけではない。表のみの企業と職務調査企業を区別。インターネット全体の完全網羅は主張しない。'}
dump(B/'screening.json',screen)
stats={'date':'2026-11-30','main_roles':len(main),'tier_counts':dict(Counter(c['tier'] for c in main)),'main_companies':len({c['company'] for c in main}),'investigated_roles':len(allc)+len(border),'investigated_companies':len(gates),'reserve_roles':len(reserve),'official_unique_urls':len({s['url'] for s in ss.values() if s['type']=='official'}),'source_read_status':dict(Counter(s['read_status'] for s in ss.values())),'rank_conflict_companies':[g['company'] for g in gates.values() if g['disagreement']]}
dump(B/'stats.json',stats)
print(json.dumps(stats,ensure_ascii=False,indent=2))
