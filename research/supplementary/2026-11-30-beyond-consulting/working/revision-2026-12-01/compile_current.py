"""Compile reviewed v2 data. Baseline is pinned to the delivered v1 commit."""
import json, subprocess, copy
from pathlib import Path
from collections import Counter
W=Path(__file__).resolve().parent; B=W.parent.parent
REL='research/supplementary/2026-11-30-beyond-consulting/'
def old(f):return json.loads(subprocess.check_output(['git','show','c206d92:'+REL+f],text=True))
def read(f):return json.loads((W/f).read_text())
def dump(f,x):(B/f).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
base=old('candidates.json')+old('reserve.json'); by={c['id']:copy.deepcopy(c) for c in base}
oldby={c['id']:c for c in base}; sm={s['id']:s for s in old('sources.json')}
assess={}; revisions=[read(n+'.json') for n in ['root','industry','platforms','finance']]
for d in revisions:
 for s in d['sources']:sm[s['id']]=s
 for c in d['new_candidates']:by[c['id']]=copy.deepcopy(c)
 for a in d['assessments']:assess[a['id']]=a
for d in revisions:
 for i,ff in d.get('supplemental_facts',{}).items():
  assess[i]['new_facts'].extend(ff)
  assess[i]['fact_source_ids'].extend(s for f in ff for s in f['source_ids'])
assert set(assess)==set(by)
tiers={
 1:'I06 F07 F06 I01 I07 F01 F04 I19 F24 F08 P19 P04 P01 I09 I03 F02 R06 F03 I21 F11'.split(),
 2:'F25 F09 I23 I22 R10 R09 R08 P20 P08 P03 I12 I16 I04 F05 F10'.split(),
 3:'R03 R01 I10 I08 I11 P02 P15 P06 P07 I05 F14 F15 R02 P17 I02'.split()}
selected=sum(tiers.values(),[]); assert len(selected)==len(set(selected))==50
rankings={x['company']:x for x in old('rank-comparisons.json')}
rankings['ファーストリテイリング']=dict(company='ファーストリテイリング',eligible=True,comparisons=[dict(source_id='RANK-ATTACHMENT',value=57,reference=65,label='ファーストリテイリング',comparison='below'),dict(source_id='RANK-T',value=65,reference=65,label='ファーストリテイリング',comparison='above_or_equal')],disagreement=True,label='資料差あり：添付57<65／T65=65',scope_note='企業の探索条件。FRグループの雇用法人とDTS職種の選考難易度・配属保証は別。')
shorts={'F07':'VCO・AI／データで事業価値向上','F14':'DS・J-LAKE／データ新事業','F15':'DX・AI構想と部門横断改革','P07':'Forward Deployed Engineer【経験者】','P19':'ProServe Business【新卒社員例】','P20':'CS&O Advisory【経験者例】','I22':'DX・経営高度化／事業変革','I23':'ICT戦略G・ヘルスケア新事業','F24':'ICT・AI戦略推進ユニット','F25':'AIソリューションTF・事業変革','I09':'DX CoE・全社横断の内製開発','I07':'社内DX・業務プロセス変革／生成AI'}
for i,c in by.items():
 a=assess[i];c['transformation']=copy.deepcopy(a);c['checked']='2026-12-01'
 c['previous']=dict(tier=oldby.get(i,{}).get('tier'),display_id=oldby.get(i,{}).get('display_id'),status='推薦' if oldby.get(i,{}).get('tier') else '保留' if i in oldby else '新規')
 c.update(a.get('suggested_overrides',{}))
 for k in ['unit','role','entry']:
  if k+'_update' in a:c[k]=a[k+'_update']
 c['ranking']=copy.deepcopy(c.get('ranking') or rankings[c.get('ranking_from') or c['company']]);c.pop('ranking_from',None)
 refs=set(a['fact_source_ids'])
 for f in a.get('new_facts',[]):refs.update(f['source_ids'])
 refs.update(s['id'] for s in c['sources'])
 c['sources']=[sm[k] for k in sorted(refs)]
 c['short_role']=shorts.get(i,c.get('short_role') or c['role'])
 # The current recommendation is newly assessed. Original facts retain their own check dates.
 c['recommendation']=a['reason']
 c['revision_facts']=copy.deepcopy(a.get('new_facts',[]))
 for k in ['tier','display_id','tier_note','suggested_tier','reserve_reason']:c.pop(k,None)
 if i=='F07':
  for f in c['facts']:f['claim']='旧DIの採用・活動資料：'+f['claim']
  c['activities']='現VCOの多専門性を使い、グループ事業会社の価値向上仮説からAI開発・現場改善まで担う。旧DIは2026年4月に統合。'
  c['limitations']=['旧DIのCareerVisionは2027/7卒までの資格。28VCO指定の受付・配属は未確認。旧物流事例は検索本文のみで、現VCOの主要根拠は2026機構改組・統合報告・IR Day資料。']
 if i=='P03':
  c['facts']=[f for f in c['facts'] if f['source_id']!='P-AWS-SA-GRAD']
  c['entry']=dict(status='28求人は検索本文あり／現在受付・提出可否未確認',detail='12/1の新卒HP本文では28受付開始を再確認できず。28SA求人10503564の公式検索本文はあるが、個別求人の直接取得が不成立。前回の受付表示を現在値として継承しない。',url='https://aws.amazon.com/jp/careers/newgraduate/solutionsarchitect/')
  c['limitations']=['新卒のAI専門配属は未確認。12/1新卒HP本文に受付開始は見当たらず、個別求人の直接取得も不成立。現在の提出可否は未確認。']
 if i in ['R01','R02']:
  c['entry']['status']='28卒募集／第1期終了・第2期以降日程あり'
  c['entry']['detail']='11/30第1期は終了。公式日程は第2期12/20 23:59、第3期2027/1/31 23:59、第4期2/28。広いエンジニア募集で個別活動/SAへの配属保証ではない。応募先本文の取得は限定。'
 if i=='F19':
  c['entry']=dict(status='28予定特定コースSE分野あり／正式受付別確認',detail='特定コースにSE分野とシステム情報局でのキャリアモデルを明記。28制度は予定を含み、正式資格・現在受付は別確認。',url=c['entry']['url'])
  c['limitations']=['28予定の特定コースにSE分野とシステム情報局のキャリアモデルを確認。正式28資格・受付と本人の配属確約は別。27旧区分を28募集へ流用しない。']
 if i=='P12':c['role']='Solution Advisor（技術提案・業務価値の可視化）'
 if i=='I23':c['unit']='ICT戦略部 戦略グループ（取材当時の社員活動例）'
 if i=='P07':
  c['japan_evidence']='東京求人の公式検索本文あり。求人直接本文・現在存続は未確認。本文確認したFDE技術事例は海外/地域未指定で、日本職務への保証にしない。'
  lim=c['limitations'];c['limitations']=(lim if isinstance(lim,list) else [lim])+['日本の求人本文は未取得。海外FDEの実装記事を国内全社戦略担当の保証へ使わない。']
 # Counterfit and new unknowns are part of the current view, not hidden in history.
 original=c.get('limitations',[]);original=original if isinstance(original,list) else [original]
 caveat=a.get('caveats',[]);caveat=caveat if isinstance(caveat,list) else [caveat]
 c['limitations']=list(dict.fromkeys(original+caveat))
for t,ids in tiers.items():
 for n,i in enumerate(ids,1):
  c=by[i];c['tier']=t;c['display_id']=('ABC'[t-1])+str(n).zfill(2)
  c['tier_note']={1:'全社・事業変革と技術の接続を優先した上位群。入口は別評価。',2:'有力な比較候補。対象範囲・技術実践・組織活動と個人職責の差を確認。',3:'条件や重心の差を理解して検討する候補。長期到達像・製品/基盤専門性を含む。'}[t]
  # Relative choices within the same band are not a numerical ranking.
for i in by:
 if i not in selected:
  a=assess[i];by[i]['reserve_reason']=('偏差値条件未充足。' if not by[i]['ranking']['eligible'] else '')+a['reason']
  if i in oldby and oldby[i].get('tier'):
   by[i]['reserve_reason']='今回の主表から移した活動。技術適合は維持するが、全社・事業変革との接続がより明確な候補を優先。'+by[i]['reserve_reason']
# Explicit integration judgments, after independent source audits.
by['P20']['recommendation']='全社IT・AI戦略、組織の役割や人材まで再設計する到達像として非常に近い。担当者自身は上流計画が中心のため、技術実装への継続関与を確認する条件付きの有力候補。'
by['I21']['recommendation']='全社の業務・データ・AIを一体で変え、患者への価値へ結ぶ部門活動は今回の中心志向に合う。国内実装組織との接点もある。新卒の直結は未確認のため仕事内容の推薦として読む。'
by['P08']['recommendation']='若手がAIで働き方を変える案を具体的なデモへ落とす点を再確認。変革構想に近いが、プリセールスのデモと全社の本番改革を区別するため有力比較群に置く。'
by['P07']['recommendation']='AIを顧客の本番へ組み込み、実践を次の製品改善へ戻す仕事は魅力が強い。顧客全社の戦略を担う範囲は未確認で、経験者向けの将来到達候補として比較する。'
for i,c in by.items():
 prev=oldby.get(i,{})
 verdict='新規' if i not in oldby else '保留→推薦' if not prev.get('tier') and c.get('tier') else '推薦→主表外' if prev.get('tier') and not c.get('tier') else '上昇' if prev.get('tier') and c.get('tier') and c['tier']<prev['tier'] else '下降' if prev.get('tier') and c.get('tier') and c['tier']>prev['tier'] else '維持'
 c['transformation']['verdict']=verdict
 c['transformation']['recommended_band']=c.get('tier','reserve')
 c['transformation']['final_tier']=c.get('tier')
 c['transformation']['reason']=c.get('reserve_reason') or c['recommendation']
C=[by[i] for i in selected];R=[by[i] for i in sorted(set(by)-set(selected))]
assert all(c['ranking']['eligible'] for c in C)
for c in by.values():
 for f in c['facts']:assert f['source_id'] in sm,(c['id'],f)
 for f in c['revision_facts']:assert set(f['source_ids'])<=set(sm)
sources=list(sm.values());official=[s for s in sources if s.get('type')=='official']
newurls={s['url'] for d in revisions for s in d['sources']};oldurls={s['url'] for s in old('sources.json') if s.get('type')=='official'}
stats=dict(date='2026-12-01',version=2,main_roles=len(C),tier_counts={str(t):len(v) for t,v in tiers.items()},main_companies=len(set(c['company'] for c in C)),investigated_roles=len(by),investigated_companies=len(set(c['company'] for c in by.values())),reserve_roles=len(R),official_unique_urls=len({s['url'] for s in official}),revision_official_unique_urls=len(newurls),revision_new_urls=len(newurls-oldurls),revision_rechecked_urls=len(newurls&oldurls),revision_new_roles=sum(len(d['new_candidates']) for d in revisions),revision_source_read_status=dict(Counter(s['read_status'] for d in revisions for s in d['sources'])),rank_conflict_companies=sorted(set(c['company'] for c in C if c['ranking']['disagreement'])))
dump('candidates.json',C);dump('reserve.json',R);dump('sources.json',sources);dump('assessments.json',[by[i]['transformation'] for i in sorted(by)]);dump('rank-comparisons.json',list(rankings.values()));dump('stats.json',stats)
changes=[]
for i,c in by.items():
 prev=oldby.get(i,{})
 changes.append(dict(id=i,company=c['company'],activity=c['short_role'],previous_tier=prev.get('tier'),current_tier=c.get('tier'),classification='新規' if i not in oldby else '保留→推薦' if not prev.get('tier') and c.get('tier') else '推薦→主表外' if prev.get('tier') and not c.get('tier') else '上昇' if prev.get('tier') and c.get('tier') and c['tier']<prev['tier'] else '下降' if prev.get('tier') and c.get('tier') and c['tier']>prev['tier'] else '維持',assessment_verdict=assess[i]['verdict'],reason=c.get('reserve_reason') or c['recommendation']))
dump('revision-changes.json',changes)
print(json.dumps(stats,ensure_ascii=False,indent=2))
