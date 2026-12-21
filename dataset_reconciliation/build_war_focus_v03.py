"""Codebook v0.3: draft article-level WAR-FOCUS rating for the 413 approved articles.

Adds a separate rating requested by the user on 2026-12-20 ("we are focusing on
war based suffering"). It does NOT change thematic_relevance (suffering relevance).

Levels (see annotation_codebook_v0.3_war_focus.md):
  Central     - organized armed conflict (current or historical, incl. its direct
                aftermath such as the atomic bombings, war memory, occupation, or the
                threat/prevention of war) is what the article is about.
  Substantial - war is developed across several passages but shares focus with
                another subject (e.g. base politics, diplomacy, a biography).
  Secondary   - war is meaningful context that supports another argument or story.
  Incidental  - war is absent, passing, or metaphorical.

Method: a reproducible baseline from the existing paragraph labels (share of
paragraphs carrying theme_war_armed_conflict, plus the article's domains), then
an explicit override table reviewed article by article. Every override carries a
reason. Boundary cases (violence or militarism outside armed conflict, disasters
in war zones) are flagged for the user's decision.

Input : outputs/full_corpus_annotation/draft_annotations_current.jsonl
Output: outputs/full_corpus_annotation/war_focus_ratings_v03.jsonl / .csv
Run order: consolidate -> this script -> consolidate again (merges the columns)
-> build_review_workbook.py -> audit_full_corpus_drafts.py
"""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "full_corpus_annotation"
SRC = OUT / "draft_annotations_current.jsonl"
LEVELS = ["Central", "Substantial", "Secondary", "Incidental"]
WAR = "War and armed conflict"
STATUS = "Assistant draft — unreviewed (codebook v0.3 war-focus)"

B_NONWAR = "Boundary: political or state violence outside armed conflict"
B_MIL = "Boundary: military presence/incident in peacetime, not armed conflict"
B_DIS = "Boundary: disaster in a war-affected setting"
B_COLD = "Boundary: Cold War / nuclear tension without fighting"

# article_id: (rating, reason, boundary_flag or "")
OVERRIDES = {
    "14062298": ("Central", "The songwriter's wartime childhood and displacement organize the column.", ""),
    "14191005": ("Incidental", "Peacetime collision between a U.S. Navy submarine and a training boat; military, not war.", B_MIL),
    "14316571": ("Substantial", "Refugees fleeing wartime Nazi persecution are the subject; port memorial frames it.", ""),
    "14333072": ("Incidental", "State repression of Uighurs; no armed conflict.", B_NONWAR),
    "14355611": ("Incidental", "Detention deaths compared with prewar policing; no armed conflict.", B_NONWAR),
    "14435416": ("Secondary", "Historian's life; war-era experience supports the portrait.", ""),
    "14532976": ("Incidental", "Science column; war mention is passing.", ""),
    "14546996": ("Central", "Poet's response to the war on Ukraine.", ""),
    "14570458": ("Substantial", "Economic consequences of the invasion share focus with business news.", ""),
    "14582270": ("Central", "Exiled Syrian writer's reflection on the war in Ukraine organizes the piece.", ""),
    "14583552": ("Incidental", "Domestic court ruling; Russia is a passing comparison.", ""),
    "14585680": ("Substantial", "Film quotes on the Troubles and present conflicts.", ""),
    "14590223": ("Central", "Bucha atrocity and the Katyn massacre are the subject.", ""),
    "14598803": ("Central", "Guernica as a warning about the suffering of war in Ukraine.", ""),
    "14603177": ("Substantial", "Diplomatic expulsions framed by the ongoing invasion.", ""),
    "14616189": ("Incidental", "Personal column on mothers; war mention is passing.", ""),
    "14627612": ("Substantial", "India's diplomacy over the war; the war itself is context.", ""),
    "14634677": ("Incidental", "Illness memoir; 'battle' is figurative.", ""),
    "14646015": ("Central", "Aid for Ukraine during the Russian invasion.", ""),
    "14671590": ("Central", "First atomic test and nuclear war; war-framed throughout.", ""),
    "14690698": ("Central", "A-bomb survivor tree teaches the horrors of the Nagasaki bombing.", ""),
    "14688498": ("Central", "Hiroshima bombing and present nuclear danger.", ""),
    "14700641": ("Substantial", "Ukrainian war refugees rebuilding lives in Japan; war is the cause.", ""),
    "14717280": ("Substantial", "Okinawa base politics; war legacy shares focus with present politics.", ""),
    "14722245": ("Central", "Physical remains of Japan's wartime rule in China.", ""),
    "14727516": ("Secondary", "Khmer Rouge atrocities, which followed civil war; regime violence rather than war.", B_NONWAR),
    "14740160": ("Substantial", "Jurist's prewar career set against militarism and war.", ""),
    "14767521": ("Substantial", "Vonnegut's Dresden experience informs a reflection on hard times.", ""),
    "14791005": ("Substantial", "Defense-policy language about pre-emptive strikes.", ""),
    "14803482": ("Incidental", "Library labor issues; wartime censorship is a passing reference.", ""),
    "14812976": ("Substantial", "Okinawa's military burden; war legacy shares focus with base politics.", ""),
    "14822065": ("Incidental", "Weather warning; war reference is passing.", ""),
    "14824767": ("Incidental", "Crime story; no war content of substance.", ""),
    "14828785": ("Secondary", "Myanmar's military rule and conflict are context for a democracy story.", ""),
    "14832724": ("Incidental", "Domestic politics; war reference is passing.", ""),
    "14833351": ("Substantial", "Balloon shootdown compared with the U-2 crisis; tension without fighting.", B_COLD),
    "14836317": ("Substantial", "Earthquake on top of civil-war suffering in Syria; both subjects share focus.", B_DIS),
    "14902550": ("Substantial", "Okinawa contamination linked to military bases.", ""),
    "14912711": ("Central", "Hiroshima atomic bombing.", ""),
    "14916885": ("Incidental", "Cultural preservation column; war mention passing.", ""),
    "14927444": ("Substantial", "Korean woman taken to Japan during the 1590s invasions.", ""),
    "14935871": ("Incidental", "Italian political obituary.", ""),
    "14945030": ("Incidental", "War vocabulary used as metaphor for shareholder tactics.", ""),
    "14989073": ("Substantial", "Wagner chief's demise in the context of the Ukraine war.", ""),
    "15020303": ("Substantial", "Totto-chan sequel centered on wartime evacuation and childhood.", ""),
    "15040707": ("Incidental", "Chinese political obituary.", ""),
    "15056918": ("Substantial", "Summit plea focused on wars in Ukraine and Gaza.", ""),
    "15086561": ("Central", "Selective history versus the horrors of the war.", ""),
    "15090105": ("Substantial", "Okinawa base relocation ruling; war legacy shares focus with politics.", ""),
    "15091507": ("Incidental", "Expo planning column.", ""),
    "15094123": ("Incidental", "Bereaved mothers' cooking class; war mention passing.", ""),
    "15110666": ("Secondary", "Earthquake evacuation of children, compared with wartime evacuation.", ""),
    "15183709": ("Substantial", "Bikini H-bomb test radiation; nuclear weapons legacy without war.", B_COLD),
    "15203019": ("Substantial", "Journalist known for reporting the Chechen war.", ""),
    "15208794": ("Substantial", "Okinawan treasures lost in the Battle of Okinawa.", ""),
    "15248647": ("Substantial", "Military pact politics; no fighting described.", ""),
    "15258707": ("Central", "Protest over the war in Gaza.", ""),
    "15284544": ("Central", "Auschwitz and the Holocaust during World War II.", ""),
    "15300630": ("Substantial", "North Korean balloons as a reminder of WWII balloon bombs.", ""),
    "15328628": ("Secondary", "Sexual assaults by U.S. military personnel; military presence, not war.", B_MIL),
    "15341427": ("Central", "Military tension and defense alignment in the South China Sea.", B_COLD),
    "15362420": ("Secondary", "Olympic peace ideals invoked against present wars.", ""),
    "15377205": ("Central", "Play about an A-bomb survivor.", ""),
    "15402653": ("Central", "Wartime evacuees and war's displacement.", ""),
    "15420896": ("Central", "Terminology used for atomic-bomb survivors.", ""),
    "15463158": ("Central", "Nobel prize for the A-bomb survivors' organization.", ""),
    "15536839": ("Substantial", "Martial law recalls the 1980 Gwangju massacre; military violence, not war.", B_NONWAR),
    "15550939": ("Substantial", "Syrian regime prison horrors during the civil-war era.", ""),
    "15581291": ("Secondary", "Sexual violence by U.S. base personnel in Okinawa; military, not war.", B_MIL),
    "15583519": ("Secondary", "Territorial rhetoric over Greenland; war is not developed.", ""),
    "15614544": ("Central", "Trump's proposals for war-devastated Gaza.", ""),
    "15622007": ("Central", "War correspondent's flag and family history.", ""),
    "15630082": ("Central", "Gaza crisis beyond the cease-fire.", ""),
    "15671272": ("Substantial", "Film on violence and displacement in the occupied West Bank.", ""),
    "15695299": ("Central", "Iwo Jima flag raiser and the battle's toll.", ""),
    "15765429": ("Substantial", "Palestinian neighborhoods before the 1948 war and displacement.", ""),
    "15774066": ("Substantial", "Cancelled Tokyo Expo tied to Japan's war history.", ""),
    "15816026": ("Central", "Photos of the Hiroshima bombing's aftermath.", ""),
    "15822546": ("Incidental", "Tiananmen crackdown refusal; no armed conflict.", B_NONWAR),
    "15877441": ("Central", "Starving Gazans killed at food centers during the war.", ""),
    "15883988": ("Substantial", "ICC chief under pressure over war-crimes cases.", ""),
    "15935320": ("Central", "Children in Gaza's war-made famine.", ""),
    "15946512": ("Substantial", "WWII anniversary statement tradition.", ""),
    "15948594": ("Substantial", "Nuclear power and weapons imagery in pop culture.", ""),
    "15951396": ("Central", "Girl's diary before the Hiroshima bombing.", ""),
    "15958891": ("Central", "Nagasaki atomic bomb survivors' testimony.", ""),
    "15965201": ("Substantial", "Wartime 'senninbari' amulets as a warning about blind allegiance.", ""),
    "15973786": ("Central", "The press's role in mobilizing Japan for war.", ""),
    "15982875": ("Substantial", "Celebrity criticism over Gaza famine.", ""),
    "16007668": ("Substantial", "Leaders' photo at a military parade; geopolitics rather than fighting.", ""),
    "16035084": ("Substantial", "Manchurian Incident anniversary and the newspaper's war role.", ""),
    "16045413": ("Central", "Plea to Israel to stop killing in Gaza.", ""),
    "16139291": ("Central", "Consequences of the 'war on terror'.", ""),
    "16178508": ("Substantial", "Healing among survivors of the Rwanda genocide during civil war.", ""),
    "15690579": ("Secondary", "Calibrated with the user 2026-12-20: an earthquake article in which the civil war is context, so low war focus.", B_DIS),
    "15413589": ("Substantial", "Philosopher's wartime service in a combat zone frames a media argument.", ""),
    "15369205": ("Substantial", "Sunflower column; the war in Ukraine is developed in its second half.", ""),
    "16271702": ("Secondary", "Translation of a U.S. doctrine term; military history is context.", ""),
}


# User rulings, 2026-12-20 (thread message): "do count state violence as war
# related but secondary, rate natural disasters in war torn nations as low".
# "Low" is applied as Incidental, the bottom level. These rulings take precedence
# over OVERRIDES and the baseline.
R_STATE = "User ruling 2026-12-20: state violence counts as war-related but Secondary."
R_DIS = "User ruling 2026-12-20: natural disasters in war-torn nations are rated low (Incidental)."
USER_RULINGS = {
    "14333072": ("Secondary", R_STATE),  # Uighur repression
    "14355611": ("Secondary", R_STATE),  # deaths in detention vs prewar policing
    "14727516": ("Secondary", R_STATE),  # Khmer Rouge
    "15536839": ("Secondary", R_STATE),  # Gwangju 1980 / martial law
    "15822546": ("Secondary", R_STATE),  # Tiananmen
    "14998366": ("Secondary", R_STATE),  # 1923 massacre of Koreans
    "15223258": ("Secondary", R_STATE),  # massacre after rumors
    "14836317": ("Incidental", R_DIS),   # Syria earthquake
    "15690579": ("Incidental", R_DIS),   # Myanmar earthquake
    "15014023": ("Incidental", R_DIS),   # Libya flood amid divided civil-war state
    "15565779": ("Incidental", R_DIS),   # Indian Ocean tsunami / Aceh conflict
}


def baseline(pd, has_war_domain, share):
    if pd == WAR and share >= 0.5:
        return "Central"
    if (pd == WAR and share >= 0.25) or (has_war_domain and share >= 0.4):
        return "Substantial"
    if share >= 0.15 or has_war_domain:
        return "Secondary"
    return "Incidental"


def main():
    recs = [json.loads(l) for l in SRC.open(encoding="utf-8")]
    arts = [r for r in recs if r["record_type"] == "article"]
    paras = {}
    for r in recs:
        if r["record_type"] == "paragraph":
            paras.setdefault(r["article_id"], []).append(r)
    unknown = set(OVERRIDES) - {a["article_id"] for a in arts}
    assert not unknown, f"override for unknown article: {unknown}"
    out = []
    for a in arts:
        aid = a["article_id"]
        ps = sorted(paras.get(aid, []), key=lambda p: p["paragraph_index"])
        war_ids = [p["segment_id"] for p in ps if p.get("theme_labels", {}).get("theme_war_armed_conflict") == "Yes"]
        share = round(len(war_ids) / len(ps), 2) if ps else 0.0
        pd = a.get("primary_domain", "")
        has_war = pd == WAR or WAR in (a.get("secondary_domains") or [])
        base = baseline(pd, has_war, share)
        # Articles not relevant to suffering and without a War domain cannot be
        # more than Incidental on a weak paragraph signal.
        if base == "Secondary" and a.get("thematic_relevance") == "Incidental" and not has_war and share < 0.25:
            base = "Incidental"
        rating, reason, flag = OVERRIDES.get(aid, (base, "", ""))
        ruled = aid in USER_RULINGS
        if ruled:
            rating, rule = USER_RULINGS[aid]
            reason = rule + (" Assistant note: " + reason if reason else "")
        evidence = f"{len(war_ids)} of {len(ps)} paragraphs carry the war/armed-conflict theme; primary domain: {pd}."
        rationale = (reason + " " if reason else "") + evidence
        out.append({
            "article_id": aid,
            "headline": a.get("headline", ""),
            "war_focus": rating,
            "war_focus_rationale": rationale,
            "war_focus_confidence": "High" if ruled else ("Low" if flag else "Medium"),
            "war_focus_evidence_ids": war_ids,
            "war_focus_paragraph_share": share,
            "war_focus_baseline": base,
            "war_focus_overridden": "Yes" if rating != base else "No",
            "war_focus_user_ruling": "Yes" if ruled else "No",
            "war_focus_boundary_flag": flag,
            "thematic_relevance": a.get("thematic_relevance", ""),
            "codebook": "v0.3",
            "draft_status": STATUS,
            "adjudication_war_focus": "",
        })
    assert len(out) == 413 and all(o["war_focus"] in LEVELS for o in out)
    with (OUT / "war_focus_ratings_v03.jsonl").open("w", encoding="utf-8") as f:
        for o in out:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")
    cols = list(out[0].keys())
    with (OUT / "war_focus_ratings_v03.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for o in out:
            w.writerow({**o, "war_focus_evidence_ids": " | ".join(o["war_focus_evidence_ids"])})
    print("war_focus", dict(Counter(o["war_focus"] for o in out)))
    print("user_ruled", sum(o["war_focus_user_ruling"] == "Yes" for o in out))
    print("overridden", sum(o["war_focus_overridden"] == "Yes" for o in out), "boundary", sum(bool(o["war_focus_boundary_flag"]) for o in out))
    xt = Counter((o["thematic_relevance"], o["war_focus"]) for o in out)
    for rel in ["Central", "Substantial", "Secondary", "Incidental"]:
        print(rel, [xt[(rel, l)] for l in LEVELS])


if __name__ == "__main__":
    main()
