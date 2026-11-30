import json
from pathlib import Path
base=Path(__file__).parent
sources={
 'RF1':('https://www.preferred.jp/ja/news/pr20261102','PFN 2028年入社 第1期 新卒採用 募集開始','2026-11-02','full_text','28卒募集の領域と第1〜4期の日程。個別Talentio要項は本文未取得。'),
 'RF2':('https://www.preferred.jp/ja/careers/interviews/954','AI技術を自社開発。時代をリードし、難題に応える技術者集団の強さ','明示確認なし','partial','AI Products & Solutionsの担当者2名。技術協働、案件体制、アーキテクト新設とエンジニアの分担を確認。'),
 'RF3':('https://www.preferred.jp/ja/industries/manufacturing/plantpilot-details','PlantPilot：プラント自動化AIソリューション','記載なし','full_text','予測モデル・操作最適化・バックテスト等の日本語技術説明。性能主張は企業自身の説明。'),
 'RF4':('https://www.preferred.jp/ja/careers/faq','PFN 新卒採用FAQ','記載なし','full_text','応募コースは配属確約ではなく、適性等を踏まえ内定後に決定。'),
 'RF5':('https://www.preferred.jp/ja/careers/interviews/618','ユーザー体験にこだわり、教育プロダクトを成長させるやりがい','2025-07（記事内）','full_text','2023年新卒入社の教育チーム担当者。UI/API/DB・アルゴリズム、生成AI試作と設計運用上の課題。'),
 'RF6':('https://www.preferred.jp/ja/business/solutions','AIプロダクト・ソリューション','記載なし','partial','教育・製造・小売等への自社プロダクト。会社能力と個人の配属を区別。'),
 'RR1':('https://www.recruit.co.jp/employment/students/data_specialist/','リクルート 新卒データスペシャリストコース','掲載日なし／組織2025-07時点','full_text_via_curl','Web本文403、公開HTMLをcurlで取得して確認。27卒募集は終了。ML・データ基盤等の配属職種を説明。'),
 'RR2':('https://blog.recruit.co.jp/data/articles/bootcamp2025_llm/','25新卒研修：大規模言語モデルことはじめ','2025-11-06','full_text','新卒ML/データエンジニアの実装演習。課題起点の設計、RAG、出力評価と継続改善。'),
 'RR3':('https://www.recruit.co.jp/employment/students/engineer/','リクルート 新卒エンジニアコース','掲載日なし','full_text_via_curl','公開HTMLをcurlで本文確認。開発からアーキテクト等への経路、27卒受付終了。'),
 'RR4':('https://www.recruit.co.jp/employment/students/people/interview/kokubo/','大規模サービスの問いに向き合う：小久保彰博','2024年時点（記事内）','full_text_via_curl','iOSエンジニアが技術改善・アーキテクチャ設計・意思決定の長期的な答え合わせを説明。現在の担当保証には用いない。'),
 'RL1':('https://www.lycorp.co.jp/ja/recruit/newgrads/engineer/jd0001/','Software Engineering Specialist 募集要項','掲載日なし／28卒本文','full_text','28卒。ML領域は終了。Server-side/Data Engineering等と配属は別。'),
 'RL2':('https://www.lycorp.co.jp/ja/recruit/interview/20890/','高島空良：新卒4年目でAIエージェント開発のテックリードへ','2026-09取材（記事内）','full_text','Agent iで仮説検証・品質指標・本番実装と企画判断。社員一人の経験で全員の保証ではない。'),
 'RL3':('https://www.lycorp.co.jp/ja/technology-design/cto/','CTOメッセージ：朴イビン','記載なし','full_text','ユーザー価値の設計・AIと実装・品質を重視する経営側の方針。職務実績とは区別。'),
 'RL4':('https://www.lycorp.co.jp/ja/recruit/newgrads/engineer/jd0002/','Infra Engineering Expert 募集要項','掲載日なし／28卒本文','full_text','System/Network/Cloud Platformの仕事。Cloud Platform領域だけ募集終了と明記。'),
 'RL5':('https://www.lycorp.co.jp/ja/recruit/interview/707/','田口雄規：自社プライベートクラウドの開発・運用','2020年取材の再掲載（記事内）','full_text','Verdaでのベンチマーク自動化とLinux修正。歴史的実務例で現行組織名へ読み替えない。')}
def src(ids):
 return [dict(zip(['url','title','published','read_status','summary'],sources[i]),id=i,accessed='2026-11-30',type='official') for i in ids]
def c(id,company,unit,role,track,activities,facts,ai,it,rec,diff,limits,jp,entry,tech,ids,tier,rank):
 return dict(id=id,company=company,unit=unit,role=role,track=track,activities=activities,facts=[{'claim':x,'source_id':s} for x,s in facts],fit_ai=ai,fit_it=it,recommendation=rec,difference=diff,limitations=limits,japan_evidence=jp,entry=entry,tech=tech,sources=src(ids),suggested_tier=tier,rank_label=rank)
rows=[]
rows.append(c('R01','Preferred Networks','AIプロダクツ＆ソリューションズ事業本部／ソリューションエンジニアリング','エンジニア・リサーチャー（産業AIの設計・実装）','AI','産業の課題を定式化し、AIの設計・実装・検証へつなぐ。新設アーキテクトと分担する構想範囲は要確認。',[
 ('28卒の募集領域にソリューションエンジニアリングを明記。','RF1'),('担当者が製造業案件で要件・技術選択から実装までの経験と、アーキテクト新設による分担を説明。','RF2'),('PlantPilotは操業データと運転知識を使い、予測・操作最適化・バックテスト等を組み合わせると説明。','RF3')],
 '強い。研究の仮説検証を産業AIへ転換し、専門家との協働で実装の深さを得る。','中程度。システム実装はあるが、一般企業IT全体の設計が主題ではない。',
 'AIを実際に動く解決策へ変える点で最も近い選択肢の一つ。AI技術の多層の専門家と協働し、知見を現場の価値へ返せる。','顧客型の仕事は残るが、総合コンサルから、自社AI技術と実装を核にする技術企業へ重心が移る。',
 '高度なCS・実装能力が必要。本人の技術要件充足は未評価。構想がアーキテクト側へ分かれる可能性があり、新卒自身の範囲は未確約。','日本語で国内の技術・職務・新卒制度を確認。',
 {'status':'28卒募集確認','detail':'第1期11/30 23:59 JST。第2期12/20、第3期2027/1/31。個別要項本文は未取得。FAQではコースと配属を分離。','url':sources['RF1'][0]},
 {'quantity':3,'quality':3,'japanese':'あり','detail':'産業ソリューション、モデル・制御・検証の説明。悉皆件数ではない。'},['RF1','RF2','RF3','RF4'],1,'RANK-T PFN76 / Accenture65（画像未掲載）'))
rows.append(c('R02','Preferred Networks','教育チーム／AIプロダクト・サービス開発','プロダクト・アプリ・サービス開発エンジニア','AI/IT','自社教育サービスの機能企画、UI/API/DBの設計実装、アルゴリズム、生成AI試作。',[
 ('新卒社員がPlaygram等で新機能の企画・設計・実装まで担当したと説明。','RF5'),('生成AI教育サービスはプロトタイプ開発段階で、正確性・難度・倫理等の設計運用課題を説明。','RF5'),('28卒にプロダクト・アプリ・サービス開発領域を掲載。教育チーム指定の採用保証ではない。','RF1')],
 '中〜強。AIをユーザー価値へ変えるが、全社変革ではなく教育体験の改善。','強い。アプリからAPI/DBまで実装し、価値と技術設計を往復できる。',
 '知を活用する過程を、自分の製品として担える。生成AIの可能性と制約を使いやすさ・学習の価値へ落とす点が魅力。','顧客企業の変革より、自社プロダクトを長く改善し、利用者へ直接価値を届ける。',
 '教育分野への関心は本人未確認。生成AIの記述は試作で、本番成果と同一視しない。2025年の担当者例。','国内新卒社員の具体的な日本語実務説明。',
 {'status':'28卒共通入口／配属未確約','detail':'プロダクト開発枠あり。教育チームやAI担当の指定保証はなく、FAQでは内定後に配属決定。','url':sources['RF1'][0]},
 {'quantity':3,'quality':3,'japanese':'あり','detail':'使用技術とDB/アルゴリズムの設計、生成AIの制約まで説明。'},['RF1','RF4','RF5','RF6'],2,'RANK-T PFN76 / Accenture65（画像未掲載）'))
rows.append(c('R03','リクルート','プロダクト開発／データ推進室','データスペシャリスト：機械学習エンジニア','AI','機械学習施策の立案、アプリとモデルの設計実装、改善・運用を担う。',[
 ('新卒職種説明に施策立案・機械学習アプリ開発・モデル実装・担当システム運用を明記。','RR1'),('25卒MLエンジニアとデータエンジニアがRAG等の実装演習と課題起点・出力評価の考えを説明。','RR2'),('現行新卒ページは27卒募集終了。28卒要項の掲載は今回未確認。','RR1')],
 '強い。分析で終わらず、事業・機能の構想から動くAIと改善までつながる。','中程度。アプリの構築運用も担うが、一般の全社ITとは異なる。',
 '研究で得たデータ・検証の経験を、使われ続けるAI機能と事業価値に移す経路が明確。専門性を保ちながら課題を選ぶ働き方に合う。','自社サービスの成果と継続改善が中心。多業種の顧客へ提案する案件型の幅は減る。',
 '27卒入口の説明を28卒応募可能性へ転用しない。ML専任の初期配属は共通データ枠内でスキル・志向を踏まえる。','日本語の職務説明と国内新卒の技術研修記録あり。',
 {'status':'国内新卒制度確認／28卒未確認','detail':'現行要項は2027年4月入社、受付終了。28卒の受付・期限は未確認。','url':sources['RR1'][0]},
 {'quantity':3,'quality':3,'japanese':'あり','detail':'MLOps、RAG、評価、実装の専門記事がある。研修は実務成果とは別。'},['RR1','RR2'],1,'RANK-T リクルート66 / Accenture65。添付ではリクルート64で資料差あり。'))
rows.append(c('R04','リクルート','データ推進室／データ基盤','データスペシャリスト：データエンジニア','IT','分析・AIに必要なデータパイプライン、クラウド、基盤の設計開発運用を担う。',[
 ('新卒説明にETL・データパイプライン設計開発、Google Cloud/AWS基盤、新規インフラの検証・移行を明記。','RR1'),('専門職種と事業領域のマトリクス組織、データ職間のキャリア例を掲載（組織は2025年7月時点）。','RR1'),('新卒データエンジニアがLLMの仕組みとアプリ実装を学ぶ研修を報告。','RR2')],
 '補助的。AI活用を可能にする基盤であり、AI構想・モデル実装を自動的に担当しない。','強い。技術選択・設計・運用を通じた実践知の蓄積と複数事業への影響がある。',
 'IT側の「技術を深く理解して価値を作る」に合う。分析経験を持つ本人がデータ利用者の課題を理解して基盤を設計する経路。','企業向けIT提案ではなく、自社の多様な事業が使うデータ資産を長期的に育てる。',
 '基盤専門化はAI側の構想への関心と距離が生じ得る。組織図の時点は2025年。28卒未確認。','国内新卒職種と日本語技術記事。',
 {'status':'国内新卒制度確認／28卒未確認','detail':'データスペシャリスト共通入口。現行27卒は終了。専任配属と28卒条件は別確認。','url':sources['RR1'][0]},
 {'quantity':3,'quality':3,'japanese':'あり','detail':'クラウド・ETL・データ運用・研修の具体情報。'},['RR1','RR2'],2,'RANK-T リクルート66 / Accenture65。画像64との資料差あり。'))
rows.append(c('R05','リクルート','自社サービス開発／モバイルアプリ','エンジニアコース：ネイティブアプリエンジニア','IT','自社アプリの機能とアーキテクチャを設計し、実装・継続改善する。',[
 ('新卒エンジニアは開発から始め、志向・適性に応じアーキテクト等への経路を示す。','RR3'),('社員例ではホットペッパービューティーのSwiftUI移行、アーキテクチャとデザイン規約をチームで設計（2024年時点）。','RR4'),('同社員は長期のプロダクト成長を見守ることで設計判断を振り返れると説明。','RR4')],
 '限定的。現職種そのものにAI担当の保証はない。','強い。実装・設計判断・運用後の答え合わせを自分の製品で積む。',
 'IT側の「手を動かして理解し、その知見で構想を良くする」を具体的に実践できる。技術と事業価値の双方を追う点も近い。','顧客ごとの要件提案より、同一自社サービスを長く磨くことに力点がある。',
 'モバイル開発への関心は未確認。社員例の業務は2024年時点で全員の担当を保証しない。28卒入口は未確認。','日本語の新卒職種説明と国内の実務例。',
 {'status':'国内新卒制度確認／28卒未確認','detail':'エンジニア共通入口の現行27卒受付は終了。初期開発職種はスキル・志向を考慮。','url':sources['RR3'][0]},
 {'quantity':3,'quality':3,'japanese':'あり','detail':'実際のアーキテクチャ・技術移行・検証判断の解説。'},['RR3','RR4'],3,'RANK-T リクルート66 / Accenture65。画像64との資料差あり。'))
rows.append(c('R06','LINEヤフー','Software Engineering／Agent i等のAIプロダクト','Software Engineering Specialist：Machine Learning／AIバックエンド','AI','AI機能を設計・実装し、出力品質を評価して継続改善する。ML専用領域とServer-side入口は分離。',[
 ('28卒ML職務は技術導入、サービス実装、保守改善、横断ML基盤を記載。ただし当該ML領域募集は終了。','RL1'),('新卒入社社員が口コミ要約の評価指標から深層学習本番化、Agent iのバックエンド設計と企画判断へ進んだ例。','RL2'),('CTOはユーザー価値と技術設計、実装、品質を一続きとして重視する方針を説明。','RL3')],
 '強い。AIの可能性と制約を動く製品・品質指標へ落とし、試作から構想を更新する。','中〜強。システム全体の設計実装があるが、企業全社ITではなく製品側。',
 '自身のAI活用で感じた可能性を、生活者が使うサービスへ広げられる。仮説検証・評価とチーム成果の重視が特に近い。','企業の全社変革から、生活者向けプロダクトの価値へ対象が変わる。継続的に自分の実装結果を見られる。',
 'ML領域は終了。Server-sideが募集中でもAI配属は未保証。社員一人の経験・上位者の方針を全員の担当へ転用しない。','国内新卒の28要項と2026年日本語のAI開発者インタビュー。',
 {'status':'28卒職務確認／ML領域終了','detail':'28卒Software Engineering Specialist内のML領域は終了。Server-side等は別領域、AI配属は未確約。','url':sources['RL1'][0]},
 {'quantity':3,'quality':3,'japanese':'あり','detail':'本番実装、品質指標、モデル周辺改修と技術協働の説明。'},['RL1','RL2','RL3'],1,'RANK-T LINEヤフー65 / Accenture65。画像62で資料差あり。'))
rows.append(c('R07','LINEヤフー','インフラ／System・Network','Infra Engineering Expert：システム・ネットワーク','IT','自社大規模インフラの検証・設計・構築・自動化と運用を担う。',[
 ('28卒Systemは技術検証・機器選定・自動化、Networkは企画から運用を記載。Cloud Platform領域だけ募集終了。','RL4'),('新卒社員の歴史的事例ではロードバランサのベンチマーク自動化と、性能問題の切り分け・Linux修正を経験。','RL5'),('28卒要項は学歴学科不問、配属・勤務地は適性を考慮して決定と明記。','RL4')],
 '補助的。AIが動く技術基盤には接するが、AIの業務構想そのものではない。','強い。実機・ソフトウェア・運用を通じて深い設計判断を身につける。',
 'IT側の実践知重視に合う。自分で性能を測り、原因を見つけ、設計へ戻す活動が本人の検証経験と接続する。','自社サービス基盤の長期責任。顧客企業へのIT提案や多業種の課題設定からは距離がある。',
 'AI優先なら主目的との距離に注意。旧Verda例は2020年で、現行体制の保証ではない。Cloud Platform終了を隠さない。','国内新卒のSystem/Networkの職務と、日本語の旧実務例。',
 {'status':'28卒要項あり／領域別','detail':'System/Networkは掲載。Cloud Platformは終了。第2ターム12/7 10:00 JSTまでの表示、早期終了可能性あり。','url':sources['RL4'][0]},
 {'quantity':3,'quality':3,'japanese':'あり','detail':'検証・ネットワーク設計・運用自動化の具体性。旧事例と現在要項を区別。'},['RL4','RL5','RL3'],2,'RANK-T LINEヤフー65 / Accenture65。画像62で資料差あり。'))
(base/'root.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('root candidates',len(rows))
