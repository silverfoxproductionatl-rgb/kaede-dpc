# -*- coding: utf-8 -*-
"""Builds index.html for the 新宿かえで歯科・形成外科 renewal preview.
Edit the data below, then run:  python3 tools/build.py
"""
import html, os, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = "https://kaede-dpc.com/"
TEL = "03-6908-6485"
TEL2 = "03-6908-6489"
WEB = "https://personal-account.pay-light.com/guests/entry/stores/2097731e-b08c-4769-9bc3-daca4ddeff64/bookings/select-menu/"
ADDR = "〒160-0023 東京都新宿区西新宿7-10-19 西新宿ビル401号"
V = time.strftime("%Y%m%d%H%M")  # cache busting

def e(s): return html.escape(s, quote=True)

def ext(slug, label="詳しい解説ページへ"):
    return f'<a class="btn btn-line" href="{OLD}{slug}/" target="_blank" rel="noopener">{label}</a>'

RESERVE = (f'<div class="ctas"><a class="btn btn-gold" href="tel:{TEL.replace("-","")}">電話で予約 {TEL}</a>'
           f'<a class="btn btn-line" href="{WEB}" target="_blank" rel="noopener">WEB予約（外部サイト）</a></div>')

def card(group, cid, title, en="", sm="", img=None, alt="", cls="", detail="", extra="", more="詳しく見る", price="", thumb=None):
    a = f' data-card data-group="{group}" id="c-{cid}" data-title="{e(title)}" data-en="{e(en)}"'
    if img: a += f' data-img="img/{img}" data-alt="{e(alt or title)}"'
    ph = f'<div class="ph"><img src="img/{img}" alt="{e(alt or title)}" loading="lazy" decoding="async"></div>' if img else ""
    if thumb: ph = f'<div class="ph"><img src="img/{thumb}" alt="" loading="lazy" decoding="async"></div>'
    p = f'<div class="price">{price}</div>' if price else ""
    m = f'<span class="more">{more}</span>' if more and not price else ""
    s = f'<p class="sm">{sm}</p>' if sm else ""
    en_ = f'<span class="en">{e(en)}</span>' if en else ""
    head = f'<div class="txt">{en_}<h3 class="ttl">{title}</h3></div>' if "r-pick" in cls else f'{en_}<h3 class="ttl">{title}</h3>'
    return (f'<article class="card {cls}"{a}>{ph}<div class="bd">{head}{s}{extra}{p}{m}</div>'
            f'<div class="detail">{detail}</div></article>')

# ---------------------------------------------------------------- pick up
PICK = [
 ("tone-up", "歯と肌のトーンアップセット", "Dental × Plastic Surgery", "歯科のホワイトニングと形成外科のルビートーニングを組み合わせたセット。", "33,000円〜", "rose", f"""
<h3>歯と肌のトーンアップセット</h3><p class="en">Dental × Plastic Surgery</p>
<p>歯の色と肌のトーンは、どちらもお顔全体の印象に関わる要素です。歯科のオフィスホワイトニングと、形成外科のルビートーニングを組み合わせたセットメニューです。</p>
<p>施術前に、歯科医師が歯の状態を、形成外科医が肌の状態を確認します。むし歯・詰め物・被せ物・知覚過敏の有無、シミや肝斑の可能性、肌質などを確認したうえで適応を判断します。</p>
<h4>セット内容と料金（税込）</h4>
<div class="pr"><span>スターターセット<br><small>オフィスホワイトニング＋ルビートーニング1回（通常 41,800円）</small></span><b>33,000円</b></div>
<div class="pr"><span>メンテナンスセット<br><small>オフィスホワイトニング＋ルビートーニング3回（通常 61,600円）</small></span><b>49,500円</b></div>
<h4>ご確認ください</h4><ul><li>歯や肌の状態により、当日の施術が難しい場合があります。</li><li>ホワイトニングの白さ、ルビートーニング後の肌の変化には個人差があります。</li><li>むし歯、歯周病、知覚過敏、強い炎症、日焼け直後、肝斑が疑われる場合などは、先に治療や経過観察をご提案することがあります。</li><li>価格や内容は変更となる場合があります。ご予約時または診察時にご確認ください。</li></ul>
{ext("tone-up-set")}"""),
 ("breath", "口臭徹底対策セット", "Breath Care Program", "エアフローとホームケア指導・ケア用品をまとめた口臭対策。", "11,000円", "", f"""
<h3>口臭徹底対策セット</h3><p class="en">Breath Care Program</p>
<p>口臭は、歯石、歯垢、舌の汚れ、歯と歯の間の汚れ、歯周病、乾燥、生活習慣など、複数の要因が関係して起こることがあります。歯科医院で行うエアフローと、ご自宅で続けるホームケアを組み合わせたセットです。歯科衛生士が口腔内を確認し、合った清掃方法やケア用品をご案内します。</p>
<div class="pr"><span>エアフロー＋ホームケアレクチャー＋徹底ホームケア製品セット<br><small>通常 14,300円</small></span><b>11,000円</b></div>
<p><small>ホームケア製品は、歯ブラシ・歯間ブラシまたはフロス・舌ブラシ・洗口液などを、お口の状態に合わせてご案内します。</small></p>
<h4>ご確認ください</h4><ul><li>口臭の原因は人によって異なり、すべての口臭がこのセットだけで対応できるわけではありません。</li><li>歯周病、むし歯、膿、被せ物の不適合、口腔乾燥、全身疾患などが関係している場合は、別途検査や治療が必要になることがあります。</li><li>歯石が多い方、歯周病が中等度以上の方には、保険診療での歯周病治療を先にご案内する場合があります。</li></ul>
{ext("bad-breath-care-set")}"""),
 ("whitening", "時短・高コスパのホワイトニング", "Office Whitening", "光照射機「ブリリカ ビアンコ」を使う短時間型のオフィスホワイトニング。", "22,000円", "", f"""
<h3>時短・高コスパのホワイトニング</h3><p class="en">Office Whitening</p>
<p>オフィスホワイトニングの薬剤反応をサポートする光照射機として、東京技研株式会社製「ブリリカ ビアンコ（Brillica bianco）」を採用しています。3種類の波長のLEDを搭載し、短時間での照射を想定した機器です。</p>
<p>歯の状態や修復物の有無によって適応が異なるため、事前に歯科医師が口腔内を確認します。</p>
<h4>このような方に</h4><ul><li>できるだけ短時間で歯の色を整えたい</li><li>自宅ではなく医院で施術を受けたい</li><li>加齢、飲食物、喫煙習慣などによる黄ばみが気になる</li><li>むし歯や知覚過敏も含めて相談してから決めたい</li></ul>
<div class="pr"><span>オフィスホワイトニング（税込）</span><b>22,000円</b></div>
{ext("short-time-whitening")}"""),
 ("jewelry", "ティースジュエリー", "Teeth Jewelry", "歯を削らずに小さな輝きを装着する、口元のおしゃれ。", "", "", f"""
<h3>ティースジュエリー</h3><p class="en">Teeth Jewelry</p>
<p>歯の表面にクリスタルジュエリーを装着し、口元のアクセントとして楽しむ施術です。歯を削る処置ではなく、専用の接着材を用いて歯の表面に装着します。歯面の状態を確認したうえで、位置やデザインを相談しながら進めます。</p>
<h4>このような方に</h4><ul><li>笑ったときにさりげなく見えるアクセントを楽しみたい</li><li>撮影、ライブ、パーティーなど特別な予定に合わせたい</li><li>ネイル感覚で口元のおしゃれを取り入れたい</li><li>歯科医院で安全面を確認したうえで装着したい</li></ul>
<p>装着する歯や周囲の歯ぐきに問題がある場合は、先に治療をご提案する場合があります。</p>
{ext("teeth-jewelry")}"""),
 ("nerve", "神経をとらない治療", "Vital Pulp Therapy", "深いむし歯でも、MTAセメントで神経を残せる可能性を検討します。", "", "", f"""
<h3>神経をとらない治療</h3><p class="en">Vital Pulp Therapy</p>
<p>むし歯が深く神経に近づいている場合でも、症状や感染の状態によっては神経を残すことを目指せる場合があります。歯の状態を精査したうえで、MTAセメントを用いた歯髄保存治療をご提案できるかを検討します。</p>
<p>神経を取った歯は内部の血流が失われるため、長期的にはもろくなり、破折のリスクが高まることがあります。</p>
<h4>確認すること</h4><ul><li>自発痛の有無</li><li>むし歯の深さ</li><li>神経の反応</li><li>感染の広がり</li><li>歯の破折の有無</li></ul>
<h4>このような方はご相談ください</h4><ul><li>むし歯が深く、神経に近いと言われた</li><li>できるだけ神経を残したい</li><li>治療後の歯の寿命が気になる</li><li>他院で神経を取る必要があると言われた</li></ul>
{ext("nerve-preservation-treatment")}"""),
 ("keep-tooth", "歯を抜かない治療", "Tooth Preservation", "他院で抜歯と言われた歯も、残せる可能性を検討します。", "", "", f"""
<h3>歯を抜かない治療</h3><p class="en">Tooth Preservation</p>
<p>歯が折れた、大きなむし歯で歯がほとんど残っていない、歯周病が進んでいる、根の病気があるなどの場合、抜歯と診断されることがあります。状態によっては、すぐに抜歯を選ぶのではなく、歯を残す治療を検討できる場合があります。</p>
<p>レントゲン・CT検査、歯周病検査、噛み合わせの確認などを行い、抜歯を避けられる可能性があるかを丁寧に診断します。一方で、本当に保存が難しい歯では、抜歯が適切な選択となることもあります。</p>
<h4>抜歯と診断されやすい主な原因</h4><ul><li>歯が折れてしまった</li><li>大きなむし歯で歯が残っていない</li><li>歯周病が進行している</li><li>歯の根の病気がある</li></ul>
{ext("tooth-preservation-treatment")}"""),
 ("full-mouth", "ボロボロの歯の治療", "Full Mouth Dental Care", "歯医者が怖い方、長く通えなかった方も、責めずに状態を確認します。", "", "", f"""
<h3>ボロボロの歯の治療</h3><p class="en">Full Mouth Dental Care</p>
<p>むし歯が多い、歯が欠けている、歯ぐきが腫れている、噛める歯が少ないなど、お口全体のお悩みを抱えている方は少なくありません。過去の治療経験への不安、痛みへの恐怖、費用や通院回数への心配にも配慮しながら、できるところから治療計画を立てていきます。</p>
<p>まずはお口の状態を確認し、どの歯を残せる可能性があるか、どの歯の治療を急ぐべきか、どの順番で進めると負担が少ないかを整理します。ご希望や通院しやすさも踏まえて計画を立てます。</p>
<h4>このようなお悩みはありませんか</h4><ul><li>歯医者が怖くて通えなかった</li><li>口の中を見られるのが恥ずかしい</li><li>治療時の痛みが不安</li><li>忙しくて通院回数を減らしたい</li></ul>
{ext("badly-damaged-teeth-treatment")}"""),
 ("sedation", "静脈内鎮静下での歯科治療", "Intravenous Sedation", "うとうとしたリラックス状態で治療を受けられる方法です。", "77,000円", "", f"""
<h3>静脈内鎮静下での歯科治療</h3><p class="en">Intravenous Sedation</p>
<p>点滴から鎮静薬を投与し、うとうとしたリラックス状態で歯科治療を受けていただく方法です。全身麻酔とは異なり、基本的には自分で呼吸を保ちながら治療を行います。静脈内鎮静を行えるドクターが常勤しています。</p>
<p>痛みを完全になくす方法ではないため、必要に応じて局所麻酔を併用します。効果の感じ方には個人差があり、全身状態によっては適応できない場合もあります。</p>
<h4>このような方はご相談ください</h4><ul><li>歯科治療そのものに強い恐怖心がある</li><li>親知らず抜歯、インプラント手術などの外科処置が不安</li><li>口を開けている時間が長い治療がつらい</li><li>嘔吐反射が強い</li></ul>
<div class="pr"><span>静脈内鎮静（税込）</span><b>77,000円</b></div>
{ext("intravenous-sedation-2")}"""),
 ("wisdom", "腫れに配慮した親知らず抜歯", "Wisdom Tooth Extraction", "CT診断と低侵襲な処置で、抜歯の負担を抑えることを目指します。", "", "", f"""
<h3>腫れに配慮した親知らず抜歯</h3><p class="en">Wisdom Tooth Extraction</p>
<p>親知らずの抜歯では、歯の向き、骨に埋まっている量、神経との距離、炎症の有無などで腫れや痛みの出方が大きく変わります。術後の腫れや痛みを完全になくすことはできませんが、術前CTによる診断、ピエゾサージェリー、必要に応じた点滴管理、PRFなどを症例に応じて検討し、できるだけ身体への負担を抑えた抜歯を目指します。</p>
<h4>このような親知らずはご相談ください</h4><ul><li>横向きに埋まっている</li><li>腫れや痛みを繰り返す</li><li>抜歯後の腫れが心配</li><li>神経に近いと言われた</li></ul>
{ext("wisdom-tooth-extraction")}"""),
 ("musician", "演奏家の方への口腔ケアプラン", "Oral Care for Musicians", "完全個室で実際に音を出しながら、演奏への影響に配慮します。", "", "", f"""
<h3>演奏家の方への口腔ケアプラン</h3><p class="en">Oral Care for Musicians</p>
<p>演奏家にとって、歯や顎、唇、舌、口腔内の状態は、演奏のしやすさや音色のコントロールに関わる重要な要素です。アマチュアの方からプロ奏者の方まで、歯科と医科の視点から幅広くサポートします。</p>
<p>診療室は完全個室です。必要に応じてマウスピースや楽器をお持ちいただき、実際に音を出しながら、歯や被せ物の形、唇への当たり方、息の通り方などを確認できます。</p>
<h4>このようなお悩みはありませんか</h4><ul><li>高音が出しづらい／長く吹くと口が疲れる</li><li>マウスピースが合わない</li><li>演奏中に歯や顎が痛くなる、唇に歯が当たって痛い</li><li>口内炎を繰り返している／口が開けづらい</li><li>治療後に音が変わらないか不安</li></ul>
<p>保険治療と保険外治療を合わせた施術プランをご提案します。</p>
{ext("musician-dental-care")}"""),
 ("ruby", "ルビートーニング", "Plastic Surgery", "低出力のルビーレーザーで、くすみ・色むら・肌のトーンを整えます。", "", "rose", f"""
<h3>ルビートーニング</h3><p class="en">Plastic Surgery</p>
<p>Qスイッチルビーレーザーを低出力で照射し、シミ・肝斑・くすみ・毛穴・肌質などのお悩みに対して、肌全体のトーンを整えることを目指す治療です。強い出力でシミを一度に取る治療とは異なり、肌への刺激に配慮しながら複数回に分けて色調を整えます。</p>
<p>形成外科の診察で肌の状態を確認し、しみの種類、肝斑の有無、炎症後色素沈着、肌質、生活習慣などを総合的に判断して、照射方法や治療間隔をご提案します。使用機器は Q-SWルビー IB103 です。</p>
<h4>このようなお悩みに</h4><ul><li>顔全体のくすみ、シミや色むら</li><li>肝斑の可能性があり、強いレーザーに不安がある</li><li>毛穴の開きや肌のざらつき</li><li>ダウンタイムの少ない治療を検討している</li></ul>
{ext("ruby-toning")}"""),
]

THUMB = {"tone-up":"shoot/whitening-light.webp","breath":"shoot/airflow.webp","whitening":"shoot/whitening.webp","jewelry":"menu-jewelry.webp","nerve":"menu-tooth.webp","keep-tooth":"fac-2.webp","full-mouth":"shoot/care.webp","sedation":"room-b.webp","wisdom":"fac-1.webp","musician":"menu-musician.webp","ruby":"feature-plastic.webp"}
def pick_cards():
    out = []
    for cid, t, en, sm, price, cls, det in PICK:
        out.append(card("pick", cid, t, en, cls=f"r-pick {cls}", detail=det + RESERVE, price=price or "", more="", thumb=THUMB[cid]))
    return "".join(out)

# ---------------------------------------------------------------- features
FEAT = [
 ("private", "完全個室制", "Feature 01", "feature-private.webp", "診療室はすべて完全個室。会話が外に漏れず、安心して相談できます。",
  "<p>プライバシーに配慮し、診療室をすべて完全個室としています。診療時は原則として扉を閉めますので、会話は外に漏れません。他の患者様やスタッフの耳に入ることはありませんので、安心してご相談いただけます。</p><p>すべてのユニット正面に大画面モニタを設置し、レントゲン写真などの資料をお見せしながら治療についてご説明します。</p>"),
 ("specialists", "各分野専門医の在籍", "Feature 02", "feature-specialists.webp", "インプラント、根管治療、歯周病、矯正などに特化したドクターが在籍。",
  "<p>歯科では、インプラント治療、根管治療、歯周病治療、矯正治療など、それぞれに特化したドクターが在籍しています。</p><p>定期的にカンファレンスを行い、各分野のスペシャリストから見ても適切な治療方針になっているか、症例を検討しながら治療にあたります。</p>"),
 ("sedation-f", "歯科恐怖への対応", "Feature 03", "feature-sedation.webp", "音や痛みが苦手な方のために、静脈内鎮静を行えるドクターが常勤。",
  "<p>音や痛み、不快感でどうしても治療のハードルが上がってしまう方に向けて、静脈内鎮静を行えるドクターが常勤しています。恐怖のある方は一度ご相談ください。</p><p><a href=\"#c-sedation\" data-jump=\"sedation\">静脈内鎮静下での歯科治療について</a></p>"),
 ("plastic", "形成外科の併設", "Feature 04", "feature-plastic.webp", "木・土は形成外科も診療。保険診療に対応し、同日に両方の受診も可能です。",
  "<p>木・土には形成外科の診療も行っています。美容外科は敷居が高いように感じても、歯科と併設されていれば入りやすいのではないか、という院長の考えから実現しました。</p><p>同日に歯科・形成外科両方の受診も可能です。新宿区には珍しく保険診療も扱っている形成外科ですので、お気軽にご相談ください。</p>"),
]
def feat_cards():
    return "".join(card("feature", c, t, en, img=img, more="", cls="r-feature over" + (" rose" if c == "plastic" else ""),
                        detail=f"<h3>{t}</h3><p class='en'>{en}</p>{d}") for c, t, en, img, sm, d in FEAT)

# ---------------------------------------------------------------- treatments
DENTAL = [
 ("caries", "むし歯治療", "Caries", "caries", [("むし歯治療","mushiba"),("痛みに配慮した治療","pain-care"),("低侵襲治療","minimally-invasive"),("再治療を避けるための精密治療","avoid-retreatment"),("むし歯のでき方","how-cavities-form"),("むし歯のできやすい人","people-prone-to-cavities"),("むし歯を予防するには","how-to-prevent-cavities"),("根面むし歯とは","root-caries")]),
 ("endo", "神経の治療（根管治療）", "Endodontics", "endodontics", [("根管治療","root-canal"),("米国式精密根管治療","precision-root-canal"),("根管洗浄について","root-canal-irrigation"),("歯髄保存治療","pulp-preservation"),("根管治療が必要な症状","root-canal-symptoms"),("根管治療の再治療","root-canal-retreatment"),("回数・期間・通院頻度","root-canal-treatment-period"),("歯の根の先に膿がたまる原因","periapical-lesion")]),
 ("esthetic", "審美歯科", "Esthetic", "esthetic", [("ホワイトニング","whitening"),("ダイレクトボンディング","direct-bonding"),("セラミック治療","ceramic"),("当院の審美歯科治療の考え方","aesthetic-dentistry-concept"),("精密な接着操作","precision-adhesion"),("ファイバーコアとメタルコア","fiber-core-metal-core"),("メタルフリー治療とは","metal-free-treatment"),("お悩み別の審美歯科治療","aesthetic-dental-concerns")]),
 ("perio", "歯周病", "Periodontics", "perio", [("歯周病治療","shishubyo"),("歯周外科","periodontal-surgery"),("歯周組織再生療法","periodontal-regeneration"),("歯根端切除術","apicoectomy"),("歯ぐきの腫れ・出血の原因","gum-swelling-bleeding"),("歯周ポケットとは","periodontal-pocket"),("歯がぐらぐらする原因","loose-tooth"),("重度歯周病の治療","severe-periodontal-disease")]),
 ("prosth", "インプラント・入れ歯", "Implant & Denture", "prosthesis", [("インプラント治療とは","implant"),("インプラントの術式","implant-surgical-technique"),("インプラント治療の方法","implant-method"),("骨の足りない場合の治療","implant-bone-deficiency"),("インプラント治療の流れ","implant-flow"),("治療できない・注意すべきケース","implant-contraindications"),("インプラントのメインテナンス","implant-maintenance"),("審美入れ歯","esthetic-denture"),("ブリッジ治療","bridge-2")]),
 ("ortho", "矯正歯科", "Orthodontics", "orthodontics", [("歯列矯正","orthodontics"),("インビザライン矯正","invisalign-2"),("iGO（Invisalign Go）","igoinvisalign-go"),("裏側矯正","lingual-orthodontics"),("表側矯正","labial-orthodontics"),("部分矯正","partial-orthodontics"),("インビザライン・ファースト","invisalign-first"),("マイオブレース","myobrace-2"),("床矯正","plate-orthodontics")]),
 ("oral", "口腔外科", "Oral Surgery", "oral-surgery", [("親知らず","wisdom-tooth"),("口腔粘膜疾患","oral-mucosal-disease"),("口内炎","stomatitis"),("嚢胞","cyst"),("顎関節症","tmj-disorder"),("歯ぎしり・食いしばり","bruxism-clenching-2"),("舌小帯異常","ankyloglossia"),("舌痛症","glossodynia"),("口臭症","halitosis")]),
 ("kids", "小児歯科", "Pediatric", "kids", [("小児の診療について","pediatric-dentistry"),("小児矯正","pediatric-orthodontics"),("インビザライン・ファースト","invisalign-first"),("マイオブレース","myobrace-2"),("床矯正","plate-orthodontics"),("子どものむし歯予防","child-cavity-prevention"),("乳歯のむし歯治療","baby-tooth-cavity-treatment"),("子どもの歯の生え変わり相談","child-tooth-eruption")]),
 ("prev", "予防・クリーニング", "Prevention", "prevention", [("予防歯科・メインテナンス","preventive-dentistry"),("定期検診の内容と通院頻度","dental-checkup"),("歯のクリーニング・PMTC","dental-cleaning-pmtc"),("歯石取り・スケーリング","scaling")]),
 ("other", "その他の診療", "Others", "other-tratment", [("静脈内鎮静法","intravenous-sedation"),("ボトックス治療","botox"),("スポーツマウスガード","sports-mouthguard"),("訪問歯科診療","home-visit-dentistry")]),
]
PLASTIC = [
 ("skin", "お肌の改善", "Skin Care", "skin-improvement", [("ルビートーニング","ruby-toning")]),
 ("lump", "皮膚のできもの", "Lumps", "skin-subcutaneous-lump", [("アテローム","atheroma"),("脂肪腫","lipoma")]),
 ("mole", "イボ・ほくろ・あざ", "Moles & Warts", "wart-mole-birthmark-removal", [("イボの除去","wart-removal"),("ほくろの除去","mole-removal")]),
 ("trouble", "ニキビ跡・毛穴", "Skin Trouble", "skin-trouble", [("ニキビ・ニキビ跡","acne-scars"),("毛穴","pores")]),
 ("burn", "やけど・きず跡", "Burns & Scars", "burn-wound-scar-treatment", [("熱傷（やけど）","burn-treatment"),("傷跡修正","scar-revision")]),
 ("eye", "目の周り", "Eye Area", "eye-area", [("老人性眼瞼下垂症","senile-ptosis"),("二重手術","double-eyelid-surgery"),("目頭切開","medial-epicanthoplasty")]),
 ("spot", "シミ・そばかす", "Laser", "spots-freckles-laser-treatment", [("シミ","dark-spots"),("そばかす","freckles")]),
 ("hand", "手・足", "Hands & Feet", "hands-feet", [("陥入爪","ingrown-nail-treatment"),("足の外傷・傷跡の修正","foot-injury-scar-revision")]),
]
def cat_cards(data, group, rose=False):
    out = []
    for cid, t, en, slug, subs in data:
        chips = "".join(f'<li><a href="{OLD}{s}/" target="_blank" rel="noopener">{n}</a></li>' for n, s in subs)
        det = (f'<p>気になる項目を選ぶと、各治療の詳しい解説ページ（現在の公式サイト）が開きます。</p>'
               f'<ul class="chips">{chips}</ul>' + RESERVE)
        out.append(card(group, cid, t, cls="r-cat" + (" rose" if rose else ""), detail=det, more=""))
    return "".join(out)

# ---------------------------------------------------------------- doctors
DOCS = [
 ("abe", "阿部 敏高", "ABE TOSHITAKA", "歯科医師・院長", "shoot/dr-abe-portrait.webp", "東京歯科大学", "歯科インプラント、音楽歯科、口腔外科、高齢者歯科",
  [("2002年4月","東京女子医科大学医学部歯科口腔外科学教室 入局（救急救命科・麻酔科・放射線科腫瘍部にて計12ヶ月研修）"),("2006年10月","東京女子医科大学 助教（〜2007年3月）"),("2007年4月","医療法人社団翠聖会 新宿西口歯科医院 副院長／山本歯科医院 副院長"),("2009年10月","新宿御苑前歯科 院長"),("2011年3月","医療法人社団優響会 理事長"),("2014年5月","あべ歯科医院 院長"),("2017年2月","医療法人社団優響会 理事"),("2017年5月","医療法人社団かえで会 理事長"),("2020年12月","㈱スマートチェックアウト 顧問"),("2024年12月","新宿駅前サイナス歯科・矯正歯科 退職"),("2025年4月","新宿かえで歯科・形成外科 院長")],
  ["公益社団法人日本口腔インプラント学会 専門医 専修医","公益社団法人日本口腔外科学会 所属","一般社団法人インプラント再建歯学研究会 理事"],
  "私は患者様の生活を第一に考えた診察をしたいと思っています。まずはお仕事や生活習慣についてお聞かせください。患者様に寄り添える治療プランを何回でも提案させていただきます。<br>例えば管楽器を演奏される患者様であれば、マウスピースやリードと歯の当たり方に、弦楽器では咬み合わせについて配慮し、治療前と音色が変わらないよう最善の努力をいたします。当院は完全個室ですので、楽器を演奏しながら調整することができます。歯科医師が達成感を感じるよりも、患者様にご満足いただけることが大切だと考えていますので、どうか遠慮なさらず思ったことをおっしゃってください。",
  "趣味：バイオリン演奏、家電量販店めぐり"),
 ("tsuji", "逵 佐穂", "TSUJI SAHO", "歯科医師", "dr-tsuji.webp", "昭和大学", "歯科麻酔（静脈内鎮静法等）、インプラント治療、審美歯科、口腔外科、一般歯科、訪問歯科",
  [("2016年4月","東京女子医科大学病院 歯科口腔外科 入局（医科麻酔科、救命救急科にて計6ヶ月研修）"),("2018年3月","東京女子医科大学病院 退職"),("2019年4月","複数個所クリニック 勤務"),("2024年12月","新宿駅前サイナス歯科・矯正歯科 院長退任")],
  ["公益社団法人日本口腔インプラント学会 専修医","一般社団法人インプラント再建歯学研究会 所属"],
  "歯科治療には、ハードルがたくさんあります。治療は痛いのか、金額はどれぐらいかかるのか、何回通えば治るのか、またあの音を聞かなきゃいけないのか…などなど。<br>私はもともと親族にも身近にも歯科関係の人間がおらず、大学である程度学ぶまでは、どちらかというと歯に無頓着で、治療の意味もよく分かっていませんでした。だからこそ、“歯医者のこういうところが嫌だ”、“よくわからない”を、患者様と近い目線でお話できると思っております。歯に求めているもの、ご不安な点、どんなことでもまずは打ち明けにいらしてください。",
  "趣味：読書、旅行"),
 ("sekiguchi", "関口 早由良", "SEKIGUCHI SAYURA", "歯科医師", "dr-sekiguchi.webp", "鹿児島大学", "審美歯科、インプラント、歯周治療",
  [("","鹿児島大学卒業"),("","北海道大学口腔外科入局"),("","都内大手歯科医院各所にて院長就任")],
  ["日本口腔インプラント学会 所属","日本歯周病学会","日本顎咬合学会認定医"],
  "まずは患者様の一番気になっていることをお聞かせ下さい。治療方法は一つではありません。様々な治療方法をご提案、ご相談させて頂き、患者様に合った治療をさせて頂きたいと思っております。<br>口腔内全体を健康に保ち、美味しく食べて、健康な毎日が送れるよう、サポートさせて下さい。",
  "趣味：楽器演奏、旅行"),
 ("hatta", "八田 美怜", "HATTA MIREI", "歯科医師", "dr-hatta.webp", "東京医科歯科大学", "矯正",
  [("2019年","東京医科歯科大学咬合機能矯正学分野 入局"),("2021年","フリーランスにて複数クリニックに勤務"),("2023年","東京医科歯科大学大学院総合研究科 卒業／咬合機能矯正学分野 退局")],
  ["歯学博士","日本矯正歯科学会","東京矯正歯科学会","日本デジタル矯正歯科学会"],
  "歯並びをきれいにするという審美的な面はもちろんのこと、よく噛めるという機能的な改善を目的に、矯正治療を通して患者様の生活のQOLを向上し、心も体もより良くなるような治療、素敵な笑顔をお届けできればと思っております。<br>みなさんのご希望お悩みに寄り添いながら最適な治療をご提案したいので、些細なことでもなんでもご相談ください！！",
  "趣味：旅行"),
 ("okazaki", "岡﨑 勝至", "OKAZAKI KATSUSHI", "歯科医師・技術顧問", "dr-okazaki.webp", "愛知学院大学歯学部", "歯内療法",
  [("1987年","愛知学院大学歯学部 卒業"),("2002年","愛知医科大学にて医学博士号取得"),("2002〜2012年","米国ミネソタ大学 Development and Surgical Sciences 科にて研究"),("2012年","米国ニューヨーク大学歯学部 歯内療法科大学院 修了"),("2015年","Distinguished Educators Award 受賞（ニューヨーク大学歯学部）"),("2018年","Research Award 受賞（ニューヨーク大学歯学部）"),("2019年","Dean’s Honors Day, A CELEBRATION OF EXCELLENCE 表彰（ニューヨーク大学歯学部）"),("現在","米国ニューヨーク大学歯学部歯内療法科 常勤准教授／レジデントコース主任、ニューヨーク大学医学部ランゴン医療センター 歯科診療室 歯内療法専門医")],
  ["歯学博士（愛知医科大学）","米国歯内療法専門医","米国ニューヨーク大学歯学部 常勤教官"],
  "歯内療法専門医として、非外科的・外科的根管治療、外傷歯の管理、口腔顎顔面痛の診断を専門に、教育・研究・臨床の三本柱で活動しています。米国の専門医養成プログラムで教育に携わる数少ない日本人として、常に最新の知見と技術を患者様と学生に還元できるよう努めています。",
  ""),
 ("hirano", "平野 由美", "HIRANO YUMI", "医師（形成外科）", "dr-hirano.webp", "東京女子医科大学", "形成外科一般、レーザー治療",
  [("","東京女子医科大学病院形成外科 助教"),("","東京女子医科大学附属足立医療センター形成外科 助教（兼務）"),("","牛久愛和総合病院形成外科 部長")],
  ["日本形成外科学会 専門医、指導医","日本レーザー医学会 レーザー専門医、分野指導医","日本熱傷学会 専門医、分野指導医","日本創傷外科学会 専門医、分野指導医"],
  "切り傷・やけど・傷跡・あざ・できもの・シミ・そばかす・二重手術など、ケガの治療からレーザー治療まで、お身体のことなら何でもご相談ください。<br>また、敷居の高くない安全で効果的なレーザー治療を提供します。治療後のアフターケアなど、改善するまできちんと診ていきます。",
  "趣味：紫色文房具収集、クラシック音楽鑑賞"),
]
def doc_cards():
    out = []
    for cid, n, en, role, img, univ, spec, hist, quals, msg, hobby in DOCS:
        h = "".join(f"<dt>{d}</dt><dd>{t}</dd>" if d else f"<dt>・</dt><dd>{t}</dd>" for d, t in hist)
        q = "".join(f"<li>{x}</li>" for x in quals)
        det = (f"<h3>{n}</h3><p class='en'>{en}　{role}</p>"
               f"<h4>メッセージ</h4><p>{msg}</p>"
               f"<h4>専門</h4><p>{spec}</p><h4>出身大学</h4><p>{univ}</p>"
               f"<h4>経歴</h4><dl class='hist'>{h}</dl><h4>資格・所属学会</h4><ul>{q}</ul>"
               + (f"<p style='color:var(--ink-3);font-size:13px'>{hobby}</p>" if hobby else ""))
        out.append(card("doctor", "doctor-" + cid, n, en, sm=role, img=img, alt=f"{role} {n}",
                        cls="r-doc" + (" rose" if cid == "hirano" else ""), detail=det, more=""))
    return "".join(out)

# ---------------------------------------------------------------- facilities
GAL = [
 ("shoot/reception-dr.webp", "受付・待合", "Reception", "明るく清潔感のある受付です。スリッパに履き替えず、土足のままお入りいただけます。"),
 ("room-a.webp", "完全個室の診療室", "Private Room", "診療室はすべて完全個室。診療時は原則として扉を閉めるため、会話が外に漏れません。"),
 ("shoot/explain.webp", "モニタでのご説明", "Explanation", "すべてのユニット正面に大画面モニタを設置し、レントゲン写真などをお見せしながらご説明します。"),
 ("shoot/microscope.webp", "マイクロスコープ", "Microscope", "最大20倍まで拡大できる歯科用顕微鏡を備えています。肉眼より精度の高い根管治療や口腔外科手術が可能になります。"),
 ("shoot/xray.webp", "レントゲン・CT", "X-ray & CT", "パノラマ、デンタル、セファロ、歯科用CTの撮影が可能です。従来より短時間・低線量での撮影ができる装置を採用しています。"),
 ("shoot/intraoral-camera.webp", "お口の写真撮影", "Photography", "お口の中を撮影し、歯や歯ぐきの状態を画像で確認しながらご説明します。"),
 ("shoot/cleaning.webp", "クリーニング", "Cleaning", "歯石や汚れを取り除き、むし歯や歯周病の予防につなげます。"),
 ("shoot/whitening-light.webp", "ホワイトニング", "Whitening", "光照射機「ブリリカ ビアンコ」を使った、短時間型のオフィスホワイトニングです。"),
]
ROOMS = [("受付・待合スペース","明るく清潔感のある空間で、診療時間までリラックスしてお待ちいただけます。土足のままでお入りいただけます。"),
 ("診療スペース","すべて完全個室。すべてのユニット正面に大画面モニタを設置し、資料をお見せしながら説明します。"),
 ("レントゲン撮影室","パノラマ、デンタル、正面・側方セファロ、歯科用CTの撮影が可能です。モリタ社製 Veraview X-800 を採用し、従来より短時間・低線量での撮影が可能です。"),
 ("歯科用オペ室","インプラントなど精密な外科処置に使用。2画面モニタでCT画像と顕微鏡の画像を同時に確認できます。インプラント埋入機械、ピエゾサージェリー、CO2レーザーなどを常備しています。"),
 ("消毒室","ヨーロッパ規格EN13060に準拠したクラスB滅菌機を導入。歯を削る機械はそれぞれ20本以上用意し、必ず滅菌したばかりの器材で処置を行います。"),
 ("医科診療室","形成外科（木・土）、耳鼻科・内科（不定期）の診療スペース。完全個室で、洗面台と鍵付きロッカーもご用意しています。")]
EQUIP = ["マイクロスコープ（歯科用顕微鏡）","エルビウム・ヤグレーザー（Adverl SH）","炭酸ガスレーザー（CO2レーザー）","Q-SWルビーレーザー（形成外科で使用）","iTero（口腔内スキャナー）","歯科用多目的超音波治療器","口腔外バキューム","乾燥・UV殺菌保管庫","高圧蒸気滅菌器（オートクレーブ）","小型滅菌器","歯科用ハンドピースメンテナンス装置","口腔内カメラ20K","X線診断装置（CT・パノラマ・セファロ）","ポータブル歯科用X線装置","インプランター Neo Plus2","超音波ボーンサージェリーシステム（VarioSurg® 3）"]
def gal_cards():
    return "".join(card("gallery", "g" + str(i), t, img=img, alt=t, cls="r-wide over",
                        detail=f"<h3>{t}</h3><p class='en'>{en}</p><p>{d}</p>", more="")
                   for i, (img, t, en, d) in enumerate(GAL))

# ---------------------------------------------------------------- price
def rows(r): return "<table>" + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in r) + "</table>"
PRICE = [
 ("p-crown", "セラミック・被せ物", "Ceramic", "66,000円〜", "<h4>インレー</h4>" + rows([("ジルコニアインレー","66,000円"),("E-max インレー","66,000円"),("ゴールドインレー","77,000円")]) + "<h4>クラウン</h4>" + rows([("ジルコニアクラウン","110,000円"),("E-maxクラウン","132,000円"),("ジルコニアボンド","165,000円"),("メタルボンド","165,000円"),("ゴールドクラウン","165,000円")])),
 ("p-implant", "インプラント", "Implant", "495,000円〜", rows([("通常埋入","495,000円"),("抜歯即時","550,000円"),("ソケットリフト（骨補填材含む）","55,000円"),("サイナスリフト（骨補填材含む）","110,000円"),("スプリットクレスト（骨補填材含む）","55,000〜110,000円"),("サイトプラスト","33,000円/1枚"),("チタンメッシュ","165,000円")])),
 ("p-denture", "入れ歯・歯ぐき", "Denture", "11,000円〜", "<h4>デンチャー</h4>" + rows([("スマイルデンチャー","110,000円〜"),("金属床義歯（PD）","275,000円〜"),("金属床義歯（FD）","385,000円〜")]) + "<h4>そのほか</h4>" + rows([("ガムピーリング","11,000円"),("歯槽骨整形（レングスニング含む）","55,000円")])),
 ("p-white", "ホワイトニング・鎮静", "Whitening", "5,500円〜", "<h4>衛生士メニュー</h4>" + rows([("エアフロー","5,500円"),("オフィスホワイトニング","22,000円"),("ホームホワイトニング","22,000円")]) + "<h4>点滴療法</h4>" + rows([("静脈内鎮静","77,000円")])),
 ("p-endo", "根管治療・歯周治療", "Endodontics", "110,000円〜", "<h4>歯内療法（自由診療・米国式根管治療）</h4>" + rows([("根管治療 前歯","110,000円"),("根管治療 小臼歯","132,000円"),("根管治療 大臼歯","154,000円"),("歯根端切除 前歯","132,000円"),("歯根端切除 小臼歯","154,000円"),("歯根端切除 大臼歯","176,000円")]) + "<p><small>保険診療での歯内療法の取り扱いもございます。</small></p><h4>歯周治療</h4>" + rows([("点滴併用 全顎SRP","110,000円")])),
 ("p-ortho", "矯正治療", "Orthodontics", "相談料無料", rows([("相談料","無料"),("検査・診断料","35,000円"),("成人矯正 金属ワイヤー","750,000円"),("成人矯正 ホワイトワイヤー","850,000円"),("成人矯正 インビザライン","950,000円"),("成人矯正 ハーフリンガル","1,050,000円"),("ワイヤー矯正","880,000円"),("舌側矯正","1,540,000円"),("インビザライン全顎","1,100,000円"),("iGo","440,000円"),("MTM","110,000円"),("リテーナー（当院全顎治療後）","無料（紛失の場合 22,000円）"),("リテーナー（当院iGo治療後）","55,000円"),("リテーナー（他院治療後）","110,000円")])),
 ("p-botox", "ボトックス注射", "Botox", "11,000円〜", rows([("エラ 50／100","27,500円／55,000円"),("オトガイ","11,000円"),("ガミースマイル","11,000円")])),
 ("p-plastic", "形成外科（自費）", "Plastic Surgery", "11,000円〜", "<h4>自費診察料</h4>" + rows([("初診料","5,000円"),("再診料","2,000円")]) + "<p><small>※元サイトでは「税抜き」表記です。歯科併診の場合、初診料は2,000円。</small></p><h4>レーザー治療</h4>" + rows([("シミ（1㎠まで）","11,000円"),("シミ（プラス1㎠毎）","11,000円（5㎠なら55,000円）"),("そばかす（ボーダー型）","33,000円"),("そばかす（蝶々型）","55,000円"),("ほくろ、イボ（1個）","11,000円"),("入れ墨（1回1発・4mm大）","1,100円（数回照射が必要）")]) + "<h4>美容外科</h4>" + rows([("二重手術（片側）","200,000円"),("二重手術（両側）","400,000円"),("目頭切開（両側）","350,000円")])),
]
def price_cards():
    out = []
    for cid, t, en, frm, tb in PRICE:
        det = f"<p style='font-size:12.5px;color:var(--ink-3)'>自由診療の料金です（税込表記）。保険診療の内容は診察時にご案内します。</p>{tb}"
        out.append(card("price", cid, t, en, cls="r-price" + (" rose" if cid == "p-plastic" else ""), detail=det,
                        price=frm + ("" if "無料" in frm else " <small>税込</small>")))
    return "".join(out)

# ---------------------------------------------------------------- faq
FAQ = [
 ("初めての受診には何を持参すればいいですか？","保険証かマイナンバーカードをお持ちください。常用されているお薬がありましたら、リストや過去の医療歴等をお持ちいただけるとスムーズです。"),
 ("予約は必要ですか？","事前にご予約いただいた方が、待ち時間が出にくくなります。オンライン予約、またはお電話でのご予約を承っております。ご予約なしでもお受けしていますが、日程・時間帯により待ち時間が生じるか、当日の処置ができない場合がございます。"),
 ("再診の予約はどうやって取ればいいですか？","①ご来院の際に直接お取りいただく、②お電話でお取りいただく、のいずれかでお願いします。現在のシステム上、Webからの再診予約では医師を指定できません。基本的に担当医は固定としておりますため、ご不便をおかけしますが上記いずれかでご予約ください。"),
 ("当日予約は可能ですか？","空き枠があればご案内できます。Webで選択できない場合でもご案内できることがありますので、お電話でご相談ください。"),
 ("予約をキャンセルしたい場合はどうすればよいですか？","お電話でご連絡ください。"),
 ("担当の先生と合わないのですが、どうしたらいいでしょうか？","受付にお申し付けください。ご相談に乗らせていただきます。"),
 ("かかりつけがあるのですが、応急処置はできますか？","可能です。ただし、歯列矯正関連のトラブルの場合は日によりお受けできないこともございますので、内容を事前にお電話でお伝えください。"),
 ("初診当日に治療できますか？","症状や診療内容によります。痛みや腫れがある場合は応急処置を優先することがあります。精密検査や治療計画が必要な場合は、説明後に次回以降の治療となることがあります。"),
 ("受診する科が分からない場合は？","症状や相談内容を予約時にお伝えください。内容を確認し、適した診療枠をご案内します。"),
 ("相談だけでも可能ですか？","可能です。治療をすぐに決める必要はありません。診察や検査を行い、現在の状態と選択肢をご説明します。"),
 ("支払方法は何がありますか？","現金・クレジットカードに対応しております。"),
 ("分割払いはできますか？","可能です。クリニック管理の場合は2回程度の分割となります。それ以上の回数をご希望の場合は、デンタルローンをご案内しております。"),
 ("領収書は発行されますか？","発行されます。"),
 ("医療費控除の対象となる治療はありますか？","審美目的の治療は基本的に対象となりませんが、機能的な改善を目的とする場合は、矯正治療やインプラント治療でも医療費控除の対象となります。対象となる治療費は税法に基づいて決まりますので、詳しくは税務署でご確認ください。<br>医療費控除は、1年間に支払った医療費の総額が10万円を超える場合、または合計所得金額の5％を超える場合に、一定の金額の所得控除を受けられる制度です（上限200万円）。"),
 ("他院での診断や治療方針に不安があります。相談できますか？","可能です。レントゲン等の資料をお持ちいただき、ご説明・ご相談のみの場合は、自由診療で税込7,700円／30分で承ります。当院でレントゲン・CTを含めた検査一式を行う場合は、通常の保険診療の検査費用で承ります。※審美目的の治療・矯正治療に関しては自由診療となります。"),
]

# ---------------------------------------------------------------- icons
I = {
 "tel": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "leaf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 3c3 3 6 5 6 9a6 6 0 0 1-12 0c0-4 3-6 6-9zM12 21V9"/></svg>',
 "prev": '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 18l-6-6 6-6"/></svg>',
 "next": '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18l6-6-6-6"/></svg>',
}

def hours_table(rose=False):
    if not rose:
        rows_ = [("9:30–13:30","●／／●●●／"),("15:00–19:00","●／／●●●／"),("10:00–13:30","／●●／／／／"),("15:00–20:30","／●●／／／／")]
        cap = "歯科"
    else:
        rows_ = [("9:30–13:30","／／／●／●／"),("15:00–19:00","／／／●／●／")]
        cap = "形成外科"
    body = ""
    for t, marks in rows_:
        body += f"<tr><td>{t}</td>" + "".join(f'<td class="{"on" if m=="●" else "x"}">{"●" if m=="●" else "—"}</td>' for m in marks) + "</tr>"
    return (f'<div class="tbl-wrap"><table class="hours{" rose" if rose else ""}"><caption>{cap}</caption>'
            '<thead><tr><th>診療時間</th><th>月</th><th>火</th><th>水</th><th>木</th><th>金</th><th>土</th><th>日</th></tr></thead>'
            f'<tbody>{body}</tbody></table></div>')

NAV = [("#menu","診療案内"),("#first","初めての方"),("#doctor","ドクター"),("#clinic","院内紹介"),("#price","料金"),("#faq","よくある質問"),("#access","アクセス")]

JSONLD = """{"@context":"https://schema.org","@type":"Dentist","name":"新宿かえで歯科・形成外科","alternateName":"Shinjuku Kaede Dental & Plasticsurgery Clinic","url":"https://kaede-dpc.com/","telephone":"+81-3-6908-6485","image":"https://silverfoxproductionatl-rgb.github.io/kaede-dpc/img/shoot/hero-explain.webp","address":{"@type":"PostalAddress","postalCode":"160-0023","addressRegion":"東京都","addressLocality":"新宿区","streetAddress":"西新宿7-10-19 西新宿ビル401号","addressCountry":"JP"},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Thursday","Friday","Saturday"],"opens":"09:30","closes":"19:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Tuesday","Wednesday"],"opens":"10:00","closes":"20:30"}],"medicalSpecialty":["Dentistry","PlasticSurgery"]}"""

STRIP_IMGS=["shoot/team-assist.webp","shoot/dh-room.webp","shoot/whitening-light.webp","shoot/team-fun.webp","shoot/microscope.webp","shoot/cleaning.webp","shoot/team-dh.webp","shoot/xray.webp","shoot/intraoral-camera.webp","shoot/room-staff.webp","shoot/team-dr.webp","shoot/care.webp"]
STRIP="".join(f'<img src="img/{x}" alt="" loading="lazy">' for x in STRIP_IMGS)
def page():
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    spnav = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV) + f'<li><a href="tel:{TEL.replace("-","")}">電話で予約</a></li><li><a href="{WEB}" target="_blank" rel="noopener">WEB予約</a></li>'
    one = lambda q, a: f'<details><summary>{q}</summary><div class="a"><p>{a}</p></div></details>'
    faq = "".join(one(q, a) for q, a in FAQ[:6]) + '<div class="faq-more" hidden>' + "".join(one(q, a) for q, a in FAQ[6:]) + '</div>'
    faqbtn = f'<p style="text-align:center;margin-top:18px"><button class="btn btn-line faq-btn" type="button" aria-expanded="false">すべての質問を見る（{len(FAQ)}件）</button></p>'
    rooms = "".join(f"<h4>{t}</h4><p>{d}</p>" for t, d in ROOMS)
    equip = "<ul>" + "".join(f"<li>{x}</li>" for x in EQUIP) + "</ul>"
    ftnav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV) + f'<a href="{OLD}recruit/" target="_blank" rel="noopener">スタッフ募集</a><a href="{OLD}contact/" target="_blank" rel="noopener">お問い合わせ</a>'
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>新宿の歯医者・形成外科｜新宿かえで歯科・形成外科（新宿西口駅 徒歩3分）</title>
<meta name="description" content="新宿西口駅から徒歩3分の歯科・形成外科。完全個室の診療室で、インプラント・根管治療・歯周病・矯正など各分野の専門医が診療。静脈内鎮静による歯科恐怖症への対応、保険対応の形成外科（木・土）も併設しています。">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="https://kaede-dpc.com/">
<meta property="og:type" content="website">
<meta property="og:title" content="新宿かえで歯科・形成外科">
<meta property="og:description" content="新宿西口駅から徒歩3分。完全個室・各分野専門医・形成外科併設の歯科医院です。">
<meta property="og:image" content="https://silverfoxproductionatl-rgb.github.io/kaede-dpc/img/shoot/hero-explain.webp">
<meta property="og:locale" content="ja_JP">
<meta name="theme-color" content="#fffdfa">
<link rel="icon" href="img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Shippori+Mincho+B1:wght@500;600&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="img/shoot/hero-explain.webp">
<link rel="stylesheet" href="assets/style.css?v={V}">
<script>try{{if(matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("no-cover");else document.documentElement.classList.add("covering")}}catch(e){{document.documentElement.classList.add("no-cover")}}</script>
<script type="application/ld+json">{JSONLD}</script>
</head>
<body>
<div id="cover" aria-hidden="true">
 <div class="cv-leaves"><i class="lf lf1"><svg viewBox="0 0 24 24"><path d="M12 1.5l1.7 4 2.7-1.5-.7 4.2 3.7-1-2.1 3.5 3.2 1-3.8 2.5 1 1.7-4.5-.4.2 4.8h-2.4l.2-4.8-4.5.4 1-1.7-3.8-2.5 3.2-1-2.1-3.5 3.7 1-.7-4.2 2.7 1.5z"/></svg></i><i class="lf lf2"><svg viewBox="0 0 24 24"><path d="M12 1.5l1.7 4 2.7-1.5-.7 4.2 3.7-1-2.1 3.5 3.2 1-3.8 2.5 1 1.7-4.5-.4.2 4.8h-2.4l.2-4.8-4.5.4 1-1.7-3.8-2.5 3.2-1-2.1-3.5 3.7 1-.7-4.2 2.7 1.5z"/></svg></i><i class="lf lf3"><svg viewBox="0 0 24 24"><path d="M12 1.5l1.7 4 2.7-1.5-.7 4.2 3.7-1-2.1 3.5 3.2 1-3.8 2.5 1 1.7-4.5-.4.2 4.8h-2.4l.2-4.8-4.5.4 1-1.7-3.8-2.5 3.2-1-2.1-3.5 3.7 1-.7-4.2 2.7 1.5z"/></svg></i><i class="lf lf4"><svg viewBox="0 0 24 24"><path d="M12 1.5l1.7 4 2.7-1.5-.7 4.2 3.7-1-2.1 3.5 3.2 1-3.8 2.5 1 1.7-4.5-.4.2 4.8h-2.4l.2-4.8-4.5.4 1-1.7-3.8-2.5 3.2-1-2.1-3.5 3.7 1-.7-4.2 2.7 1.5z"/></svg></i><i class="lf lf5"><svg viewBox="0 0 24 24"><path d="M12 1.5l1.7 4 2.7-1.5-.7 4.2 3.7-1-2.1 3.5 3.2 1-3.8 2.5 1 1.7-4.5-.4.2 4.8h-2.4l.2-4.8-4.5.4 1-1.7-3.8-2.5 3.2-1-2.1-3.5 3.7 1-.7-4.2 2.7 1.5z"/></svg></i><i class="lf lf6"><svg viewBox="0 0 24 24"><path d="M12 1.5l1.7 4 2.7-1.5-.7 4.2 3.7-1-2.1 3.5 3.2 1-3.8 2.5 1 1.7-4.5-.4.2 4.8h-2.4l.2-4.8-4.5.4 1-1.7-3.8-2.5 3.2-1-2.1-3.5 3.7 1-.7-4.2 2.7 1.5z"/></svg></i></div>
 <div class="cv-mid">
  <img class="cv-logo" src="img/logo.png" alt="" width="366" height="60">
  <svg class="cv-smile" viewBox="0 0 200 40" fill="none"><path d="M8 8 Q100 52 192 8"/></svg>
  <p class="cv-sub">Shinjuku Kaede Dental &amp; Plastic Surgery</p>
 </div>
 <button class="cv-skip" type="button" tabindex="-1">SKIP</button>
</div>
<a class="skip" href="#main">本文へ移動</a>
<header class="hd">
 <div class="wrap">
  <a class="hd-logo" href="./" aria-label="新宿かえで歯科・形成外科 トップへ"><img src="img/logo.png" alt="新宿かえで歯科・形成外科" width="207" height="34"></a>
  <nav class="gnav" aria-label="メインメニュー">{nav}</nav>
  <div class="hd-cta">
   <a class="btn btn-line" href="tel:{TEL.replace('-','')}">{I['tel']}{TEL}</a>
   <a class="btn btn-gold" href="{WEB}" target="_blank" rel="noopener">{I['cal']}WEB予約</a>
  </div>
  <button class="menu-btn" type="button" aria-label="メニュー" aria-expanded="false" aria-controls="spnav"><span></span><span></span><span></span></button>
 </div>
 <div class="hd-bar"><a href="tel:{TEL.replace('-','')}">{I['tel']}電話予約</a><a class="gold" href="{WEB}" target="_blank" rel="noopener">{I['cal']}WEB予約</a></div>
</header>
<nav class="spnav" id="spnav" aria-label="スマートフォン用メニュー"><ul>{spnav}</ul></nav>

<main id="main">
<section class="hero">
 <div class="kv">
  <div class="kv-slides">
   <img class="on" src="img/shoot/hero-explain.webp" alt="モニタで画像を見せながら説明する院長" fetchpriority="high" style="object-position:60% 40%">
   <img src="img/shoot/hero-room.webp" alt="明るい診療室とスタッフ" loading="lazy" style="object-position:70% 50%">
   <img src="img/shoot/hero-whitening.webp" alt="ホワイトニングの施術" loading="lazy" style="object-position:65% 50%">
   <img src="img/fac-3.webp" alt="完全個室の診療室" loading="lazy">
  </div>
  <div class="kv-in wrap">
   <p class="eyebrow">Shinjuku Kaede Dental &amp; Plastic Surgery</p>
   <h1><span class="ln">歯科治療で患者様の人生を</span><br><span class="ln">彩り豊かに変えたい</span><small>新宿西口駅 徒歩3分｜歯科・形成外科</small></h1>
   <div class="hero-cta">
    <a class="btn btn-gold" href="{WEB}" target="_blank" rel="noopener">{I['cal']}WEBで予約する</a>
    <a class="btn btn-glass" href="tel:{TEL.replace('-','')}">{I['tel']}電話 {TEL}</a>
   </div>
  </div>
  <div class="kv-dots" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i></div>
 </div>
 <div class="wrap"><div class="today" id="today" aria-live="polite"></div></div>
 <div class="wrap facts">
  <div class="facts-box">
   <div class="fact"><span class="ic">{I['clock']}</span><b>歯科</b><span>月木金土 9:30–19:00／火水 10:00–20:30（日・祝休診）</span></div>
   <div class="fact rose"><span class="ic">{I['leaf']}</span><b>形成外科</b><span>木・土 9:30–19:00（保険対応）</span></div>
   <div class="fact"><span class="ic">{I['pin']}</span><b>アクセス</b><span>新宿西口駅 徒歩3分・西新宿ビル4F（ローソンのビル）</span></div>
  </div>
 </div>
</section>

<section class="sec" id="pickup">
 <div class="wrap">
  <div class="sec-hd rv"><div><p class="eyebrow">Pick up</p><h2>お悩みから選ぶ</h2></div></div>
  <div class="plist rv" data-size data-mw="680px" data-mh="min(660px,100%)">{pick_cards()}</div>
 </div>
</section>

<div class="strip" aria-label="院内の写真"><div class="strip-track">{STRIP}{STRIP}</div></div>

<section class="sec alt" id="feature">
 <div class="wrap">
  <div class="sec-hd rv"><div><p class="eyebrow">Feature</p><h2>当院の4つの特長</h2></div></div>
  <div class="grid g4 rv" data-size data-mw="640px" data-mh="min(620px,100%)" data-ma="4/3">{feat_cards()}</div>
 </div>
</section>

<section class="sec" id="menu">
 <div class="wrap">
  <div class="sec-hd rv"><div><p class="eyebrow">Menu</p><h2>診療案内</h2></div><a class="btn btn-line" href="#price">料金表を見る</a></div>
  <h3 class="sub-hd rv"><span class="tag">歯科</span></h3>
  <div class="grid g5 rv" data-size data-mw="620px" data-mh="min(520px,100%)">{cat_cards(DENTAL, "dental")}</div>
  <h3 class="sub-hd rv" style="margin-top:36px"><span class="tag rose">形成外科（木・土）</span></h3>
  <div class="grid g4 rv" data-size data-mw="620px" data-mh="min(460px,100%)">{cat_cards(PLASTIC, "plastic", True)}</div>
 </div>
</section>

<section class="sec alt" id="first">
 <div class="wrap">
  <div class="sec-hd rv"><div><p class="eyebrow">First visit</p><h2>初めて受診される方へ</h2><p class="desc">急な痛みや腫れは、まずお電話でご相談ください。</p></div></div>
  <div class="steps-ph rv">
   <figure><img src="img/shoot/guide.webp" alt="受付でのご案内" loading="lazy"><figcaption>受付・問診</figcaption></figure>
   <figure><img src="img/shoot/explain.webp" alt="画像を見ながらのご説明" loading="lazy"><figcaption>診察・ご説明</figcaption></figure>
   <figure><img src="img/shoot/treat.webp" alt="治療の様子" loading="lazy"><figcaption>治療</figcaption></figure>
  </div>
  <ol class="flow rv">
   <li><b>受付</b></li>
   <li><b>問診票</b></li>
   <li><b>カウンセリング</b></li>
   <li><b>診察・検査</b></li>
   <li><b>ご説明</b></li>
   <li><b>治療開始</b></li>
   <li><b>次回予約</b></li>
  </ol>
  <h3 class="sub-hd rv" style="margin-top:32px">当日の持ち物</h3>
  <ul class="bring rv"><li>保険証・マイナンバーカード</li><li>お薬手帳</li><li>紹介状・検査資料</li><li>使用中のマウスピース・入れ歯</li></ul>
 </div>
</section>

<section class="sec" id="doctor">
 <div class="wrap">
  <div class="sec-hd rv"><div><p class="eyebrow">Doctor</p><h2>ドクター紹介</h2></div></div>
  <div class="grid g6 rv" data-size data-mw="760px" data-mh="min(640px,100%)" data-layout="side">{doc_cards()}</div>
 </div>
</section>

<section class="sec team-sec" id="team">
 <div class="wrap">
  <div class="sec-hd rv"><div><p class="eyebrow">Team</p><h2>スタッフ</h2></div></div>
  <div class="team rv">
   <figure class="t-main"><img style="object-position:50% 75%" src="img/shoot/team.webp" alt="新宿かえで歯科・形成外科のスタッフ一同" loading="lazy"></figure>
   <figure><img src="img/shoot/team-dr.webp" alt="院長とスタッフ" loading="lazy"></figure>
   <figure><img src="img/shoot/team-assist.webp" alt="スタッフ" loading="lazy"></figure>
   <figure><img src="img/shoot/team-dh.webp" alt="スタッフ" loading="lazy"></figure>
   <figure><img src="img/shoot/team-fun.webp" alt="スタッフ" loading="lazy"></figure>
  </div>
 </div>
</section>

<section class="sec alt" id="clinic">
 <div class="wrap">
  <div class="sec-hd rv"><div><p class="eyebrow">Clinic</p><h2>院内紹介</h2></div></div>
  <div class="grid g4 rv" data-size data-mw="720px" data-mh="min(600px,100%)" data-ma="16/10">{gal_cards()}</div>
  <div class="grid g3 rv" style="margin-top:var(--gap)" data-size data-mw="640px" data-mh="min(620px,100%)">
   {card("facility","rooms","院内の各スペース", cls="r-cat", detail=rooms, more="")}
   {card("facility","equip","主な医療機器", cls="r-cat", detail=equip + ext("facilities","院内設備ページへ"), more="")}
   {card("facility","hygiene","滅菌・感染対策", cls="r-cat", detail="<p>院内で使う機材は消毒室で消毒・滅菌しています。小型高圧蒸気滅菌器に関するヨーロッパ規格EN13060に準拠したクラスB滅菌機を導入しています。</p><p>歯を削る機械（タービン・コントラアングルハンドピース・ストレートハンドピース）はそれぞれ20本以上用意し、必ず滅菌したばかりの器材で処置を行います。口腔外バキュームや乾燥・UV殺菌保管庫なども備え、院内感染のリスク低減に努めています。</p>", more="")}
  </div>
 </div>
</section>

<section class="sec" id="price">
 <div class="wrap">
  <div class="sec-hd rv"><div><p class="eyebrow">Price</p><h2>料金のめやす（自由診療）</h2><p class="desc">税込表記・保険診療にも対応しています。</p></div></div>
  <div class="grid g4 rv" data-size data-mw="640px" data-mh="min(640px,100%)">{price_cards()}</div>
  <p class="note rv">現金・クレジットカード・分割払い（デンタルローン）対応。価格は変更となる場合があります。</p>
 </div>
</section>

<section class="sec alt" id="faq">
 <div class="wrap">
  <div class="sec-hd rv"><div><p class="eyebrow">FAQ</p><h2>よくあるご質問</h2></div></div>
  <div class="faq rv">{faq}</div>{faqbtn}
 </div>
</section>

<section class="sec" id="access">
 <div class="wrap">
  <div class="sec-hd rv"><div><p class="eyebrow">Access &amp; Hours</p><h2>診療時間・アクセス</h2></div></div>
  <div class="two rv">
   <div>
    {hours_table()}
    {hours_table(True)}
    <p class="note">休診：日曜・祝日（形成外科は月・火・水・金も休診）。昼休み 13:30–15:00。最新の診療日は<a href="{OLD}#calendar" target="_blank" rel="noopener">営業日カレンダー</a>をご確認ください。</p>
   </div>
   <div>
    <div class="map"><iframe title="新宿かえで歯科・形成外科の地図" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%96%B0%E5%AE%BF%E5%8C%BA%E8%A5%BF%E6%96%B0%E5%AE%BF7-10-19&z=17&output=embed"></iframe></div>
    <p class="addr">{ADDR}<br><a href="https://maps.app.goo.gl/xJKY5APvWMvd3VT86" target="_blank" rel="noopener">Googleマップで開く</a>｜TEL <a href="tel:{TEL.replace('-','')}">{TEL}</a>（予約）／{TEL2}</p>
    <ul class="routes">
     <li><b>大江戸線 新宿西口駅</b></li>
     <li><b>JR新宿駅 西口</b></li>
     <li><b>西武新宿駅</b></li>
    </ul>
   </div>
  </div>
 </div>
</section>

<section class="sec alt" id="news">
 <div class="wrap two">
  <div class="rv">
   <div class="sec-hd"><div><p class="eyebrow">News</p><h2>お知らせ</h2></div><a class="btn btn-line" href="{OLD}blog/" target="_blank" rel="noopener">一覧を見る</a></div>
   <ul class="news">
    <li><time datetime="2025-05-30">2025.05.30</time><a href="{OLD}information/%e3%80%8c%e6%9d%b1%e4%ba%ac%e3%83%89%e3%82%af%e3%82%bf%e3%83%bc%e3%82%ba%e3%80%8d%e3%81%ab%e3%81%a6%e3%82%a4%e3%83%b3%e3%82%bf%e3%83%93%e3%83%a5%e3%83%bc%e8%a8%98%e4%ba%8b%e3%82%92%e6%8e%b2%e8%bc%89/" target="_blank" rel="noopener">「東京ドクターズ」にてインタビュー記事を掲載していただきました</a></li>
    <li><time datetime="2025-03-30">2025.03.30</time><a href="{OLD}information/4-1%ef%bc%88%e7%81%ab%ef%bc%89%e6%96%b0%e5%ae%bf%e3%81%8b%e3%81%88%e3%81%a7%e6%ad%af%e7%a7%91open%e8%a8%98%e5%bf%b5%e3%81%a7%e8%a6%8b%e5%ad%a6%e4%bc%9a%e3%82%92%e5%ae%9f%e6%96%bd%ef%bc%81%e6%9c%9f/" target="_blank" rel="noopener">4/1（火）新宿かえで歯科OPEN記念で見学会を実施しました</a></li>
    <li><time>メディア</time><a href="https://kireireport.com/clinics/89210/articles/1099" target="_blank" rel="noopener">「キレイレポ」に逵 佐穂 先生の「ホワイトニングについて」の記事が掲載されました</a></li>
    <li><time>メディア</time><a href="https://kireireport.com/clinics/89210/articles/1100" target="_blank" rel="noopener">「キレイレポ」に平野 由美 先生の「糸リフトについて」の記事が掲載されました</a></li>
   </ul>
  </div>
  <div class="rv">
   <div class="sec-hd"><div><p class="eyebrow">Links</p><h2>関連サイト・お問い合わせ</h2></div></div>
   <div class="links" style="grid-template-columns:1fr 1fr">
    <a class="lnk" href="https://kaede-dpc.jp/" target="_blank" rel="noopener"><b>歯科コラム</b><span>お口の健康に役立つ情報</span><span class="ext">kaede-dpc.jp ↗</span></a>
    <a class="lnk" href="https://shinjuku-kaede.com/" target="_blank" rel="noopener"><b>形成外科 公式サイト</b><span>形成外科の詳しいご案内</span><span class="ext">shinjuku-kaede.com ↗</span></a>
    <a class="lnk" href="{OLD}recruit/" target="_blank" rel="noopener"><b>スタッフ募集</b><span>歯科医師・歯科衛生士・歯科助手</span><span class="ext">採用ページ ↗</span></a>
    <a class="lnk" href="{OLD}contact/" target="_blank" rel="noopener"><b>お問い合わせ</b><span>診療以外のご連絡はこちら</span><span class="ext">お問い合わせフォーム ↗</span></a>
   </div>
  </div>
 </div>
</section>

<section class="band">
 <div class="wrap">
  <div><h2>ご予約・ご相談</h2><p>当日予約は空き枠があればご案内できます。お気軽にお電話ください。</p></div>
  <div class="acts">
   <a class="tel" href="tel:{TEL.replace('-','')}"><small>電話で予約</small>{TEL}</a>
   <a class="btn btn-gold" href="{WEB}" target="_blank" rel="noopener">{I['cal']}WEBで予約（24時間）</a>
  </div>
 </div>
</section>
</main>

<footer class="ft">
 <div class="wrap">
  <div class="top">
   <div class="ft-logo"><img src="img/logo-footer.png" alt="新宿かえで歯科・形成外科" width="220" height="50" loading="lazy">
    <p>{ADDR}<br>TEL {TEL}／{TEL2}</p></div>
   <nav aria-label="フッターメニュー">{ftnav}</nav>
  </div>
  <div class="bottom">
   <span>Copyright © Shinjuku Kaede Dental &amp; Plasticsurgery Clinic All rights reserved.</span>
   <span class="credit">Website designed by <a href="https://silverfoxpro.com/jap/" target="_blank" rel="noopener"><b>Silver Fox Production ATL, Inc.</b></a></span>
  </div>
 </div>
</footer>


<div class="modal" id="modal" aria-hidden="true">
 <div class="scrim"></div>
 <div class="stage">
  <div class="track"></div>
 </div>
 <button class="m-nav m-prev" type="button" aria-label="前のカード">{I['prev']}</button>
 <button class="m-nav m-next" type="button" aria-label="次のカード">{I['next']}</button>
 <div class="m-count" aria-live="polite"></div>
</div>
<script src="assets/app.js?v={V}" defer></script>
</body>
</html>
"""

if __name__ == "__main__":
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(page())
    print("built index.html", V)
