import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASOF = "2026-11-03"

with open(ROOT / "review_413_data.json", encoding="utf-8") as f:
    records = json.load(f)
with open(ROOT / "cleaned_master_dataset.jsonl", encoding="utf-8") as f:
    master = {r["article_key"]: r for r in (json.loads(line) for line in f)}

domains = {
    "War and armed conflict": re.compile(r"\bwar\b|\bwartime\b|\bconflict\b|\bmilitary\b|\binvasion\b|\bbattle\b|\bsiege\b|\bshelling\b|\boccupation\b|\barmed forces\b|\bair raid\b|\bbomb(?:ing|ed)?\b|\bUkraine\b|\bGaza\b|\bIsrael\b|\bPalestin(?:e|ian)\b|\bRussia\b|\bHiroshima\b|\bNagasaki\b|\bWWII\b|\bWorld War\b", re.I),
    "Humanitarian crises": re.compile(r"humanitarian|refugee|displac(?:ed|ement)|evacuat|famine|starv|hunger|food aid|relief aid|asylum|shelter|aid workers|internally displaced|crisis", re.I),
    "Natural disasters": re.compile(r"earthquake|tsunami|typhoon|hurricane|cyclone|flood(?:ing)?|wildfire|forest fire|volcan|landslide|avalanche|drought|heat wave|tornado|natural disaster", re.I),
    "Historical suffering": re.compile(r"Hiroshima|Nagasaki|hibakusha|atomic bomb|A-bomb|Holocaust|Nanjing|Nakba|genocide|massacre|atrocit|colonial violence|slavery|internment|historical memory|war crime|war crimes|World War|WWII|air raid|firebomb", re.I),
    "Social tragedies": re.compile(r"accident|crash|derail|explosion|fire that|suicide|murder|killed|fatalit|casualt|poverty|discriminat|abuse|domestic violence|illness|epidemic|pandemic|victim|grief|suffer|pain|tragedy|child abuse|sexual violence|institutional violence", re.I),
}

def classify(title, body):
    text = title + "\n" + body
    scores = {}
    evidence = {}
    for name, pattern in domains.items():
        found = list(dict.fromkeys(m.group(0).lower() for m in pattern.finditer(text)))
        title_hits = list(dict.fromkeys(m.group(0).lower() for m in pattern.finditer(title)))
        if found:
            # Count unique cues; title evidence gets extra weight when ranking the primary domain.
            scores[name] = len(found) + 2 * len(title_hits)
            evidence[name] = found[:8]
    if not scores:
        return "Other relevant subject", "Other relevant subject", "No specific domain cue matched the screening lexicon; retain for human refinement."
    ordered = sorted(scores, key=lambda k: (-scores[k], list(domains).index(k)))
    primary = ordered[0]
    secondary = " | ".join(ordered[1:]) if len(ordered) > 1 else ""
    rationale = "; ".join(f"{k}: {', '.join(evidence[k][:5])}" for k in ordered)
    return primary, secondary, rationale

for r in records:
    aid = str(r["Article ID"])
    item = next((x for x in master.values() if x["canonical_url"].rstrip("/").endswith("/" + aid)), None)
    body = item["body"] if item else ""
    primary, secondary, rationale = classify(r.get("Headline", ""), body)
    r["Subject-domain (preliminary)"] = primary
    r["Additional subject domains (preliminary)"] = secondary
    r["Subject-domain rationale (keyword cues)"] = rationale
    r["Human decision"] = "Include"
    r["Reviewer notes"] = f"Approved by user for initial computational research corpus on {ASOF}. Subject domain is a preliminary keyword-based classification."

assert len(records) == 413, f"Expected 413 candidates, found {len(records)}"
assert len({r["Article ID"] for r in records}) == 413, "Candidate IDs are not unique"
assert sum(r["Human decision"] == "Include" for r in records) == 413

with open(ROOT / "review_413_data.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

with open(ROOT / "workbook_data.json", encoding="utf-8") as f:
    wb = json.load(f)
by_id = {r["Article ID"]: r for r in records}
wb["review"] = [by_id.get(r["Article ID"], r) for r in wb["review"]]
wb["literal"] = [by_id.get(r["Article ID"], r) for r in wb["literal"]]
wb["approved"] = list(wb["review"])
with open(ROOT / "workbook_data.json", "w", encoding="utf-8") as f:
    json.dump(wb, f, ensure_ascii=False)

fields = ["Article ID", "Headline", "Publication date", "Original Asahi URL",
          "Subject-domain (preliminary)", "Additional subject domains (preliminary)",
          "Subject-domain rationale (keyword cues)", "Conflict category (screening cue)",
          "Keywords responsible for selection", "Preliminary thematic relevance (heuristic)",
          "Thematic rationale (heuristic)", "Preliminary narrative suitability (heuristic)",
          "Narrative rationale (heuristic)", "Human decision", "Reviewer notes",
          "Article paragraphs", "Body word count", "Source provenance"]
with open(ROOT / "approved_corpus_inventory.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    writer.writeheader(); writer.writerows(records)
with open(ROOT / "approved_computational_corpus_413.jsonl", "w", encoding="utf-8") as f:
    for r in records:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

primary_counts = Counter(r["Subject-domain (preliminary)"] for r in records)
all_counts = Counter()
for r in records:
    for label in [r["Subject-domain (preliminary)"]] + [x for x in r["Additional subject domains (preliminary)"].split(" | ") if x]:
        all_counts[label] += 1

with open(ROOT / "corpus_statistics.json", encoding="utf-8") as f:
    stats = json.load(f)
stats["approved_initial_computational_corpus"] = {
    "unique_articles": len(records),
    "approval_date": ASOF,
    "approval_basis": "User approved all 413 unique records in the Review 413 sheet.",
    "literal_war_matches_subset": 296,
    "literal_matches_added_as_new_records": 0,
    "archive_retained_separately": stats["canonical_records"],
    "article_paragraphs_total": sum(int(r.get("Article paragraphs", 0) or 0) for r in records),
    "article_paragraphs_mean": round(sum(int(r.get("Article paragraphs", 0) or 0) for r in records) / len(records), 1),
    "article_words_total": sum(int(r.get("Body word count", 0) or 0) for r in records),
    "article_words_mean": round(sum(int(r.get("Body word count", 0) or 0) for r in records) / len(records), 1),
    "subject_domain_primary_counts_preliminary": dict(primary_counts),
    "subject_domain_any_cue_counts_preliminary_overlap_allowed": dict(all_counts),
    "thematic_relevance_counts_preliminary": dict(Counter(r["Preliminary thematic relevance (heuristic)"] for r in records)),
    "narrative_suitability_counts_preliminary": dict(Counter(r["Preliminary narrative suitability (heuristic)"] for r in records)),
    "sentences": None,
    "annotation_or_modeling_started": False,
    "classification_note": "Subject domains and existing relevance/suitability values are lexical heuristics, not human-validated labels. All articles are included regardless of these ratings."
}
stats["eligible_articles"] = len(records)
stats["eligibility_note"] = "All 413 unique broad-screen candidates were approved by the user for initial corpus inclusion. This is a corpus decision, not a claim that every item is strongly war-relevant; thematic relevance and narrative suitability remain independent provisional cues."
with open(ROOT / "corpus_statistics.json", "w", encoding="utf-8") as f:
    json.dump(stats, f, ensure_ascii=False, indent=2)

print(json.dumps({"approved": len(records), "primary_domains": primary_counts, "overlap_domains": all_counts,
                  "paragraphs": stats["approved_initial_computational_corpus"]["article_paragraphs_total"],
                  "words": stats["approved_initial_computational_corpus"]["article_words_total"],
                  "theme": stats["approved_initial_computational_corpus"]["thematic_relevance_counts_preliminary"],
                  "narrative": stats["approved_initial_computational_corpus"]["narrative_suitability_counts_preliminary"]}, ensure_ascii=False, indent=2))
