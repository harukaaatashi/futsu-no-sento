import html, json, sys, urllib.parse

out = sys.argv[1]
data = json.load(open(sys.argv[2], encoding="utf-8"))
E = html.escape
GH = "https://github.com/harukaaatashi/futsu-no-sento/blob/main/vds/"


def vds_cell(no, label, text):
    unk = "[未設定]" in text
    cls = ' class="unk"' if unk else ""
    text = text.replace("[未設定]", "まだわからない")
    return f'<div{cls}><dt><span class="vno">{no}</span>{E(label)}</dt><dd>{E(text)}</dd></div>'


LAB = {
    "1": "n1顧客", "2": "超具体的な課題", "3": "手法", "4": "超具体的な価値",
    "5": "ターゲット顧客", "6": "最大公約数的な課題", "8": "最大公約数的な価値",
    "9": "競合と代わり", "10": "選ばれる理由", "11": "選ばれ続ける理由",
    "12": "仕組み", "13": "自分たちの手持ち", "14": "組む相手", "17": "届け方",
    "15": "たまるもの", "16": "強くなるもの",
    "18": "お金の入り方", "19": "値段", "20": "かかるお金と採算",
}
GROUPS = [
    ("コンセプト", [("ミクロ", ["1", "2", "3", "4"]), ("マクロ", ["5", "6", "8"])]),
    ("戦略", [("優位性", ["9", "10", "11"]), ("仕組み", ["12", "13", "14", "17"]), ("続け方", ["15", "16"])]),
    ("利益モデル", [("", ["18", "19", "20"])]),
]

parts = []
toc = []
for i, c in enumerate(data["concepts"], 1):
    cid = f"c{i}"
    toc.append(f'<li><a href="#{cid}"><span class="mark">{i}</span><span>{E(c["name"])}</span></a></li>')
    rate = "".join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in c["rate"])
    vds = []
    for g, subs in GROUPS:
        cols = []
        for s, nos in subs:
            head = f"<h4>{E(s)}</h4>" if s else ""
            cells = "".join(vds_cell(n, LAB[n], c["vds"][n]) for n in nos)
            cols.append(f'<div class="vds-sub">{head}<dl>{cells}</dl></div>')
        vds.append(f'<section class="vds-g"><h3>{E(g)}</h3>{"".join(cols)}</section>')
    talk = "".join(f"<li>{E(t)}</li>" for t in c["talk"])
    link = GH + urllib.parse.quote(c["file"])
    parts.append(f'''
  <article class="cs" id="{cid}">
    <p class="cs-no"><span class="mark">{i}</span>{E(c["tag"])}</p>
    <h2>{E(c["name"])}</h2>
    <p class="one">{E(c["one"])}</p>
    <dl class="rate">{rate}</dl>
    <div class="vds">{"".join(vds)}</div>
    <div class="talk-box"><h3>なると話すこと</h3><ul class="dots">{talk}</ul></div>
    <p class="note">VDSのくわしい中身と、要素どうしの食い違いの記録は <a href="{link}">{E(c["file"])}</a> にあります。</p>
  </article>''')

page = f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>4つのコンセプト｜普通の銭湯研究所</title>
<meta name="description" content="なると話すための、4つのコンセプトシートとVDSのドラフト">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<style>
/* コンセプトシートのページだけで使う形。値はstyle.cssの決まりだけを使う */
.toc {{ display: grid; gap: var(--s2); margin-top: var(--s6); }}
.toc a {{ display: inline-flex; align-items: center; gap: var(--s2); color: var(--ink); text-decoration: none; }}
.toc a:hover span:last-child {{ text-decoration: underline; }}
.cs {{ margin-top: var(--s16); padding-top: var(--s10); border-top: 3px solid var(--ink); }}
.cs-no {{ display: flex; align-items: center; gap: var(--s2); font-size: var(--t-s); color: var(--sub); }}
.cs h2 {{ margin-top: var(--s2); }}
.one {{ margin-top: var(--s4); max-width: 34em; font-size: var(--t-l); line-height: 1.6; font-family: var(--maru); font-weight: 700; }}
.rate {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: var(--s3); margin-top: var(--s6); }}
.rate > div {{ background: var(--water); border-radius: var(--s2); padding: var(--s3) var(--s4); }}
.rate dt {{ font-size: var(--t-xs); color: var(--sub); }}
.rate dd {{ font-size: var(--t-s); font-weight: 700; line-height: 1.5; }}
.vds {{ display: grid; gap: var(--s6); margin-top: var(--s8); }}
.vds-g > h3 {{ font-size: var(--t-m); font-weight: 900; padding-bottom: var(--s2); border-bottom: 2px solid var(--ink); }}
.vds-sub {{ margin-top: var(--s4); }}
.vds-sub h4 {{ font-size: var(--t-xs); color: var(--sub); font-weight: 700; }}
.vds-sub dl {{ display: grid; gap: var(--s3); margin-top: var(--s2); }}
.vds-sub dl > div {{ border-left: 3px solid var(--grout); padding-left: var(--s3); }}
.vds-sub dl > div.unk {{ border-left-style: dashed; }}
.vds-sub dt {{ display: flex; align-items: baseline; gap: var(--s2); font-size: var(--t-xs); color: var(--sub); }}
.vds-sub dt .vno {{ font-variant-numeric: tabular-nums; font-weight: 700; color: var(--ink); }}
.vds-sub dd {{ font-size: var(--t-s); line-height: 1.6; }}
.unk dd {{ color: var(--sub); }}
.talk-box {{ margin-top: var(--s8); background: var(--water); border-radius: var(--s2); padding: var(--s5) var(--s4); max-width: 40em; }}
.talk-box h3 {{ font-size: var(--t-m); font-weight: 900; }}
.talk-box ul {{ margin-top: var(--s2); list-style: disc; padding-left: 1.2em; }}
.cs > .note {{ margin-top: var(--s4); font-size: var(--t-xs); color: var(--sub); }}
.cs-legend {{ margin-top: var(--s4); font-size: var(--t-xs); color: var(--sub); }}
@media (min-width: 900px) {{
  .vds {{ grid-template-columns: 1.15fr 1.15fr 0.9fr; gap: var(--s8); }}
}}
@media print {{
  .cs {{ break-before: page; border-top: 0; margin-top: 0; }}
  .toc, .crumb {{ display: none; }}
}}
</style>
</head>
<body>
<main>
  <a class="brand" href="index.html">普通の銭湯研究所</a>
  <nav class="crumb" aria-label="いまいる場所"><a href="index.html">全体</a><span aria-hidden="true">›</span><span>4つのコンセプト</span></nav>
  <div class="idea-head">
    <h1>4つのコンセプト</h1>
    <p class="lead">{E(data["lead"])}</p>
    <p class="cs-legend">名前はどれも仮です。点線の枠は、まだわからないところです。</p>
  </div>
  <ol class="toc">{"".join(toc)}</ol>
{"".join(parts)}
  <footer><a href="index.html">全体のページに戻る</a>。どこに立つかの評価は <a href="https://github.com/harukaaatashi/futsu-no-sento/blob/main/landscape.md">landscape.md</a> にあります。</footer>
</main>
</body>
</html>
'''
open(out, "w", encoding="utf-8").write(page)
