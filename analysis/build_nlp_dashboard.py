"""Build the offline HTML dashboard for the 970-record archive NLP analysis.

Reads analysis/outputs/{articles_enriched.csv, clusters.csv, lda_topics.csv, entities.csv,
pipeline_metrics.json} and writes outputs/dashboard/archive_nlp.html (single file, no
server or internet needed). Standard library only.
"""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "analysis" / "outputs"
OUT = ROOT / "outputs" / "dashboard" / "archive_nlp.html"

# Analyst-assigned names, given after reading each group's top terms and example titles.
# Applied only when the group's top c-TF-IDF / LDA terms still match (fixed seeds make
# the run reproducible); otherwise the automatic term label is shown.
CLUSTER_NAMES = {
    ("school", "child", "feel"): "Everyday life, family & schools",
    ("japan", "government", "party"): "Economy, work & governance",
    ("japan", "rice", "human"): "Nature, seasons & disasters",
    ("war", "japanese", "world"): "War & human suffering",
    ("party", "minister", "member"): "Party politics & scandals",
    ("war", "japan", "world"): "Geopolitics, nuclear & Okinawa",
}
TOPIC_NAMES = {
    ("police", "case", "crime"): "Crime, police & justice",
    ("rice", "price", "yen"): "Prices, food & labour",
    ("trump", "president", "democracy"): "U.S. politics & democracy",
    ("school", "child", "student"): "Schools & young people",
    ("war", "russian", "ukraine"): "Russia–Ukraine & world conflicts",
    ("party", "minister", "government"): "Japanese party politics",
    ("gaza", "israeli", "woman"): "Gaza & Palestine",
    ("life", "world", "japanese"): "Culture, books & film",
    ("war", "japanese", "okinawa"): "Japan's wartime history & Okinawa",
    ("disaster", "prefecture", "home"): "Disasters & regional life",
    ("star", "japanese", "zoo"): "Miscellany (small, mixed)",
    ("nuclear", "power", "human"): "Nuclear power & weapons",
}


def read(name):
    return list(csv.DictReader((A / name).open(encoding="utf-8-sig")))


def name_for(terms, table, fallback):
    return table.get(tuple(terms[:3]), fallback)


def main():
    arts = read("articles_enriched.csv")
    clusters = read("clusters.csv")
    topics = read("lda_topics.csv")
    ents = read("entities.csv")
    metrics = json.loads((A / "pipeline_metrics.json").read_text(encoding="utf-8"))
    cname, tname = {}, {}
    for c in clusters:
        t = c["ctfidf_terms"].split(" | ")
        cname[c["cluster"]] = name_for(t, CLUSTER_NAMES, ", ".join(t[:3]))
        c["name"] = cname[c["cluster"]]
    for t in topics:
        terms = t["top_terms"].split(" | ")
        tname[t["topic"]] = name_for(terms, TOPIC_NAMES, ", ".join(terms[:3]))
        t["name"] = tname[t["topic"]]
    ent_by = {}
    for e in ents:
        ent_by.setdefault(e["article_id"], []).append([e["entity"], e["label"]])
    data = []
    for a in arts:
        data.append({
            "id": a["article_id"], "t": a["title"], "d": a["publication_date"], "y": a["year"], "u": a["url"],
            "w": int(a["word_count"] or 0), "p": int(a["paragraph_count"] or 0),
            "c": int(a["cluster"]), "k": int(a["lda_topic"]), "kw": float(a["lda_weight"]),
            "x": float(a["x"]), "yy": float(a["y"]), "e": a["top_entities"], "ent": ent_by.get(a["article_id"], []),
            "yrs": a["years_mentioned"], "in": a["in_annotated_corpus_413"], "wf": a["war_focus_draft"],
            "rel": a["suffering_relevance_draft"], "dom": a["primary_domain_draft"],
            "ks": a["keyword_screen"], "rs": a["relevance_status"], "q": a["quality_flags"], "st": a["source_type"],
            "ps": a["provenance_sources"], "pp": a["provenance_paths"], "h": a["body_sha256"], "b": a["body"],
        })
    ent_tot = Counter()
    for e in ents:
        if e["entity"] != "The Asahi Shimbun":
            ent_tot[(e["entity"], e["label"])] += 1
    payload = {
        "data": data,
        "clusters": [{"id": int(c["cluster"]), "name": c["name"], "size": int(c["size"]), "terms": c["ctfidf_terms"], "ex": c["example_titles"]} for c in clusters],
        "topics": [{"id": int(t["topic"]), "name": t["name"], "size": int(t["dominant_in_articles"]), "terms": t["top_terms"], "ex": t["example_titles"]} for t in topics],
        "ents": [[e, l, n] for (e, l), n in ent_tot.most_common(40)],
        "m": {k: metrics[k] for k in ("records", "chosen_k", "kmeans_silhouette_by_k", "lda", "nmi_clusters_vs_lda", "embedding", "spacy", "years")},
    }
    js = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(TEMPLATE.replace("__DATA__", js), encoding="utf-8")
    print("wrote", OUT, len(data), "articles")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Asahi Vox Populi archive · NLP analysis</title>
<style>
:root{--navy:#17324d;--ink:#2a3d52;--muted:#6b7c8f;--line:#e3e9ef;--bg:#f5f7fa;--accent:#2f7f79}
*{box-sizing:border-box}body{margin:0;font:13px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg)}
header{background:var(--navy);color:#fff;padding:16px 24px}header h1{margin:0;font-size:18px}header p{margin:3px 0 0;color:#c4d3e2;font-size:12px}header a{color:#9fd8d2}
main{max-width:1280px;margin:0 auto;padding:18px 20px 40px}
.kpis{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}.kpi{background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px 14px}.kpi b{display:block;font-size:24px;color:var(--navy)}.kpi span{color:var(--muted);font-size:11px}
.grid{display:grid;grid-template-columns:1.25fr 1fr;gap:14px;margin-top:14px}.panel{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 16px}.panel h2{margin:0 0 2px;font-size:14px;color:var(--navy)}.panel .sub{margin:0 0 10px;color:var(--muted);font-size:11px}.full{grid-column:1/-1}
svg text{font-size:10px;fill:#5b6d80}.legend{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:6px;font-size:11px}.legend button{border:0;background:none;padding:0;cursor:pointer;color:var(--ink);font:inherit}.sw{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:5px;vertical-align:-1px}
.bars button{display:grid;grid-template-columns:200px 1fr 36px;gap:8px;align-items:center;width:100%;border:0;background:none;padding:3px 0;cursor:pointer;text-align:left;font:inherit;color:var(--ink)}.bars button:hover{background:#f3f7fa}.track{height:10px;background:#eef2f6;border-radius:5px;overflow:hidden}.track i{display:block;height:100%}.bars .n{text-align:right;color:var(--muted);font-variant-numeric:tabular-nums}
.heat td,.heat th{padding:3px 5px;font-size:10px;text-align:center}.heat th{color:var(--muted);font-weight:600}.heat td.l{text-align:left;white-space:nowrap;color:var(--ink)}
.chips span{display:inline-block;margin:2px 3px;padding:2px 7px;border-radius:999px;background:#eef4f8;font-size:11px;cursor:pointer}.chips span:hover{background:#dcebf3}
.filters{display:grid;grid-template-columns:2fr repeat(5,1fr) auto auto;gap:8px;align-items:end;margin-bottom:8px}.filters label{display:block;font-size:10px;font-weight:700;color:var(--muted);margin-bottom:3px}.filters input,.filters select{width:100%;height:32px;border:1px solid #d3dce5;border-radius:6px;padding:0 8px;font:inherit;font-size:12px;background:#fff}
.btn{height:32px;border:1px solid #c9d5e0;border-radius:6px;background:#fff;padding:0 10px;font:inherit;font-size:12px;font-weight:600;color:#284763;cursor:pointer}.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}
.tablewrap{max-height:520px;overflow:auto;border-top:1px solid var(--line)}table.list{width:100%;border-collapse:collapse}table.list th{position:sticky;top:0;background:#f2f5f9;text-align:left;font-size:10px;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);padding:7px 8px}table.list td{border-top:1px solid #eef2f5;padding:6px 8px;vertical-align:top;font-size:12px}table.list tr:hover td{background:#f8fbfd}.link{color:#1d5777;font-weight:600;cursor:pointer}.tag{display:inline-block;padding:1px 6px;border-radius:999px;font-size:10px;background:#eef5f3;color:#24635d;white-space:nowrap}
.result{display:flex;justify-content:space-between;color:var(--muted);font-size:11px;margin:4px 0 6px}
#detail{position:fixed;inset:0 0 0 auto;width:min(720px,100%);background:#fff;box-shadow:-8px 0 30px rgba(0,0,0,.15);transform:translateX(105%);transition:transform .2s;overflow:auto;padding:18px 22px;z-index:5}#detail.open{transform:none}#detail h3{margin:0 0 4px;color:var(--navy)}.meta{color:var(--muted);font-size:11px}.box{border:1px solid var(--line);border-radius:8px;padding:10px 12px;margin-top:10px}.box h4{margin:0 0 5px;font-size:11px;text-transform:uppercase;letter-spacing:.04em;color:var(--muted)}.box p{margin:0}.body{white-space:pre-wrap;font-size:12.5px;max-height:340px;overflow:auto}code{font-size:11px;word-break:break-all}
.note{font-size:11px;color:var(--muted);margin-top:8px}
@media(max-width:900px){.grid{grid-template-columns:1fr}.kpis{grid-template-columns:repeat(2,1fr)}.filters{grid-template-columns:1fr 1fr}}
</style></head><body>
<header><h1>Asahi Vox Populi archive · NLP analysis</h1><p>spaCy NLP, embedding clustering and topic modeling over the full archive · <a href="index.html">Open the annotated-corpus dashboard (413)</a></p></header>
<main>
<section class="kpis" id="kpis"></section>
<section class="grid">
 <div class="panel"><h2>Embedding map</h2><p class="sub">Each dot is an article. Position = UMAP projection of its spaCy document embedding; colour = k-means cluster. Click a dot to open it, or a legend item to filter.</p><svg id="map" viewBox="0 0 640 420" width="100%"></svg><div class="legend" id="legend"></div></div>
 <div class="panel"><h2>LDA topics</h2><p class="sub">Articles whose dominant topic is each LDA topic (12 topics). Click to filter.</p><div class="bars" id="topics"></div></div>
 <div class="panel full"><h2>Topics over time</h2><p class="sub">Share of each year's articles whose dominant topic is the row topic. Darker = larger share.</p><div id="heat" style="overflow:auto"></div></div>
 <div class="panel full"><h2>Most frequent named entities (spaCy NER)</h2><p class="sub">Number of articles mentioning each place, nationality, person, event or organisation. Click to search.</p><div class="chips" id="ents"></div></div>
 <div class="panel full"><h2>Article explorer</h2><p class="sub">Search titles, full text and entities; filter by cluster, topic and year; open a record to review its provenance; export what you see.</p>
  <div class="filters">
   <div><label for="q">Search</label><input id="q" type="search" placeholder="e.g. Hiroshima, Gaza, an article ID"></div>
   <div><label for="fy">Year</label><select id="fy"></select></div>
   <div><label for="fc">Cluster</label><select id="fc"></select></div>
   <div><label for="ft">Topic</label><select id="ft"></select></div>
   <div><label for="fi">Annotated corpus</label><select id="fi"><option value="">All 970</option><option value="Yes">In the 413</option><option value="No">Not in the 413</option></select></div>
   <div><label for="fw">War focus (draft)</label><select id="fw"><option value="">Any</option><option>Central</option><option>Substantial</option><option>Secondary</option><option>Incidental</option></select></div>
   <button class="btn" id="reset">Reset</button><button class="btn primary" id="export">Export CSV</button>
  </div>
  <div class="result"><span id="count"></span><span>Click a headline for full text and provenance</span></div>
  <div class="tablewrap"><table class="list"><thead><tr><th>Date</th><th>Headline</th><th>Cluster</th><th>Topic</th><th>Key entities</th><th>War focus</th></tr></thead><tbody id="rows"></tbody></table></div>
 </div>
 <div class="panel full"><h2>Method</h2><div id="method" class="note"></div></div>
</section>
</main>
<aside id="detail" aria-live="polite"></aside>
<script>
const P=__DATA__;const D=P.data;const $=id=>document.getElementById(id);
const COL=["#2f7f79","#d1782b","#4a6fb5","#b5475b","#7b5ea7","#6b8e23","#c19a00","#3a9bc6"];
const CN=Object.fromEntries(P.clusters.map(c=>[c.id,c.name])),TN=Object.fromEntries(P.topics.map(t=>[t.id,t.name]));
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const IDX=D.map(d=>(d.id+" "+d.t+" "+d.b+" "+d.e).toLowerCase());
let F=D.slice();
const years=[...new Set(D.map(d=>d.y))].sort();
$("kpis").innerHTML=[[P.m.records,"articles in the archive"],[years[0]+"–"+years[years.length-1],"publication years"],[P.m.chosen_k,"embedding clusters (k by silhouette)"],[P.m.lda.n_topics,"LDA topics"],[D.filter(d=>d.in==="Yes").length,"articles hand-annotated in depth"]].map(([v,l])=>`<div class="kpi"><b>${esc(v)}</b><span>${esc(l)}</span></div>`).join("");
function opt(id,items,all){$(id).innerHTML=`<option value="">${all}</option>`+items.map(([v,l])=>`<option value="${esc(v)}">${esc(l)}</option>`).join("")}
opt("fy",years.map(y=>[y,y]),"All years");opt("fc",P.clusters.map(c=>[c.id,c.name]),"All clusters");opt("ft",P.topics.map(t=>[t.id,t.name]),"All topics");
function drawMap(){const xs=D.map(d=>d.x),ys=D.map(d=>d.yy),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys);const W=640,H=420,pad=12;const sel=new Set(F.map(d=>d.id));
 $("map").innerHTML=D.map(d=>{const cx=pad+(d.x-x0)/(x1-x0)*(W-2*pad),cy=pad+(1-(d.yy-y0)/(y1-y0))*(H-2*pad);const on=sel.has(d.id);return `<circle cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${on?3.2:2.2}" fill="${COL[d.c%8]}" fill-opacity="${on?0.85:0.12}" data-id="${d.id}"><title>${esc(d.t)} (${esc(CN[d.c])})</title></circle>`}).join("");
 $("legend").innerHTML=P.clusters.map(c=>`<button data-c="${c.id}"><span class="sw" style="background:${COL[c.id%8]}"></span>${esc(c.name)} (${c.size})</button>`).join("");}
$("map").addEventListener("click",e=>{const id=e.target.dataset&&e.target.dataset.id;if(id)show(id)});
$("legend").addEventListener("click",e=>{const b=e.target.closest("button");if(b){$("fc").value=b.dataset.c;apply()}});
function drawTopics(){const cnt={};F.forEach(d=>cnt[d.k]=(cnt[d.k]||0)+1);const max=Math.max(1,...Object.values(cnt));$("topics").innerHTML=P.topics.slice().sort((a,b)=>(cnt[b.id]||0)-(cnt[a.id]||0)).map(t=>`<button data-t="${t.id}" title="${esc(t.terms)}"><span>${esc(t.name)}</span><span class="track"><i style="width:${(cnt[t.id]||0)/max*100}%;background:#4a6fb5"></i></span><span class="n">${cnt[t.id]||0}</span></button>`).join("")}
$("topics").addEventListener("click",e=>{const b=e.target.closest("button");if(b){$("ft").value=b.dataset.t;apply()}});
function drawHeat(){const yc={},tc={};D.forEach(d=>{yc[d.y]=(yc[d.y]||0)+1;const k=d.k+"|"+d.y;tc[k]=(tc[k]||0)+1});let h=`<table class="heat"><tr><th></th>${years.map(y=>`<th>${y}<br><span style="font-weight:400">n=${yc[y]}</span></th>`).join("")}</tr>`;P.topics.forEach(t=>{h+=`<tr><td class="l">${esc(t.name)}</td>`+years.map(y=>{const s=(tc[t.id+"|"+y]||0)/yc[y];return `<td style="background:rgba(47,127,121,${Math.min(1,s*3.5).toFixed(2)});color:${s>0.16?"#fff":"#334"}">${Math.round(s*100)}%</td>`}).join("")+"</tr>"});$("heat").innerHTML=h+"</table>"}
$("ents").innerHTML=P.ents.map(([e,l,n])=>`<span data-e="${esc(e)}" title="${esc(l)}">${esc(e)} · ${n}</span>`).join("");
$("ents").addEventListener("click",e=>{const s=e.target.closest("span");if(s){$("q").value=s.dataset.e;apply();$("q").scrollIntoView({behavior:"smooth",block:"center"})}});
function apply(){const q=$("q").value.trim().toLowerCase(),y=$("fy").value,c=$("fc").value,t=$("ft").value,i=$("fi").value,w=$("fw").value;F=D.filter((d,j)=>(!q||IDX[j].includes(q))&&(!y||d.y===y)&&(c===""||d.c==c)&&(t===""||d.k==t)&&(!i||d.in===i)&&(!w||d.wf===w));render()}
function render(){$("count").textContent=`${F.length} of ${D.length} articles`;const rows=F.slice().sort((a,b)=>b.d.localeCompare(a.d)).slice(0,400);$("rows").innerHTML=rows.map(d=>`<tr><td style="white-space:nowrap">${esc(d.d)}</td><td><span class="link" data-id="${d.id}">${esc(d.t)}</span></td><td><span class="tag" style="background:${COL[d.c%8]}22;color:${COL[d.c%8]}">${esc(CN[d.c])}</span></td><td>${esc(TN[d.k])}</td><td style="color:#5b6d80">${esc(d.e.split("; ").slice(0,4).join(", "))}</td><td>${esc(d.wf||"—")}</td></tr>`).join("")+(F.length>400?`<tr><td colspan="6" class="note">Showing the 400 most recent; export CSV for all ${F.length}.</td></tr>`:"");drawMap();drawTopics()}
$("rows").addEventListener("click",e=>{const s=e.target.closest(".link");if(s)show(s.dataset.id)});
function show(id){const d=D.find(x=>x.id===id);if(!d)return;const url=/^https:\/\/www\.asahi\.com\//.test(d.u)?d.u:"";let paths=d.pp;try{paths=JSON.parse(d.pp.replace(/'/g,'"').replace(/\\\\/g,"\\\\"))}catch(e){paths=[d.pp]}
 $("detail").innerHTML=`<button class="btn" id="close" style="float:right">Close</button><h3>${esc(d.t)}</h3><div class="meta">Article ${esc(d.id)} · ${esc(d.d)} · ${d.w} words · ${d.p} paragraphs</div>
 <div class="box"><h4>NLP results</h4><p><b>Cluster:</b> ${esc(CN[d.c])}<br><b>Dominant LDA topic:</b> ${esc(TN[d.k])} (weight ${d.kw})<br><b>Years mentioned in text:</b> ${esc(d.yrs||"—")}</p></div>
 <div class="box"><h4>Named entities (spaCy)</h4><div class="chips">${d.ent.map(([e,l])=>`<span title="${esc(l)}">${esc(e)} <small style="color:#889">${esc(l)}</small></span>`).join("")||"—"}</div></div>
 <div class="box"><h4>Annotation status</h4><p>${d.in==="Yes"?`In the 413-article annotated corpus · primary domain: ${esc(d.dom)} · suffering relevance: ${esc(d.rel)} · war focus: ${esc(d.wf)} <span class="meta">(assistant drafts, user-approved)</span>`:"Not in the annotated corpus (archive only)"}<br>Keyword screen: ${esc(d.ks)} · screening status: ${esc(d.rs)}</p></div>
 <div class="box"><h4>Provenance</h4><p>Source type: ${esc(d.st)} · sources: ${esc(d.ps)}<br>Quality flags: ${esc(d.q)}<br>Source file(s): ${(Array.isArray(paths)?paths:[paths]).map(p=>`<code>${esc(String(p).split(/[\\/]/).pop())}</code>`).join("<br>")}<br>Body SHA-256: <code>${esc(d.h)}</code></p>${url?`<p style="margin-top:6px"><a href="${esc(url)}" target="_blank" rel="noopener noreferrer">Open original on asahi.com</a></p>`:""}</div>
 <div class="box"><h4>Full extracted text</h4><div class="body">${esc(d.b)}</div></div>`;$("detail").classList.add("open");$("close").onclick=()=>$("detail").classList.remove("open")}
["q"].forEach(id=>$(id).addEventListener("input",apply));["fy","fc","ft","fi","fw"].forEach(id=>$(id).addEventListener("change",apply));
$("reset").onclick=()=>{["q","fy","fc","ft","fi","fw"].forEach(id=>$(id).value="");apply()};
$("export").onclick=()=>{const cols=[["id","Article ID"],["d","Publication date"],["t","Headline"],["u","URL"],["c","Cluster ID"],["cn","Cluster"],["k","LDA topic ID"],["kn","LDA topic"],["kw","Topic weight"],["e","Top entities"],["yrs","Years mentioned"],["in","In annotated 413"],["wf","War focus (draft)"],["rel","Suffering relevance (draft)"],["st","Source type"],["ps","Provenance sources"],["h","Body SHA-256"],["w","Words"]];const csv=[cols.map(c=>c[1]).join(","),...F.map(d=>cols.map(([k])=>{const v=k==="cn"?CN[d.c]:k==="kn"?TN[d.k]:d[k];return '"'+String(v??"").replace(/"/g,'""')+'"'}).join(","))].join("\r\n");const a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["\uFEFF"+csv],{type:"text/csv;charset=utf-8"}));a.download="asahi-archive-nlp-filtered.csv";a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)};
const m=P.m;$("method").innerHTML=`<b>Data:</b> ${m.records} Vox Populi columns (${Object.entries(m.years).map(([y,n])=>y+": "+n).join(", ")}); standard attribution and column blurb removed before analysis.<br><b>spaCy ${esc(m.spacy)} (en_core_web_md):</b> tokenisation, lemmatisation, stop-word removal, named-entity recognition.<br><b>Embeddings:</b> ${esc(m.embedding)}.<br><b>Clustering:</b> k-means on the embeddings, k chosen by cosine silhouette over 6–14 (best k=${m.chosen_k}, silhouette ${m.kmeans_silhouette_by_k[m.chosen_k]}); clusters described by class-based TF-IDF terms (the BERTopic labelling method); 2-D map by UMAP.<br><b>Topic model:</b> LDA, ${m.lda.n_topics} topics over a ${m.lda.vocab_size}-lemma vocabulary. Agreement between clusters and topics: NMI ${m.nmi_clusters_vs_lda} (they capture related but different structure). Names are analyst labels assigned after reading each group's top terms and example titles.`;
drawHeat();apply();
</script></body></html>"""

if __name__ == "__main__":
    main()
