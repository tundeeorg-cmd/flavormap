# Decision log

Every `[HD]` gate in FlavorMap — the judgment calls that are the project's intellectual
content. Twenty gates, roughly 225 hours (Bible §13).

**This file is not bookkeeping.** It is interview preparation, methods-section source
material, and the single best answer to "how much help did you have?" A student who can
open a dated file and show two hundred documented judgment calls is not answering that
question defensively.

## How to use it

Claude Code may append a **stub** — the gate number, the date, the options presented, and
the consequences of each. **The Decision and Reasoning fields are the researcher's and are
never written by the agent.** A gate with an empty Decision field is an open gate, and no
work proceeds past it.

Format per gate:

```
## HD-n — <short title>
**Date presented:** YYYY-MM-DD
**Options presented:**
  A. …  (consequence: …)
  B. …  (consequence: …)
**Recommendation given:** …
**Decision:**            ← researcher
**Reasoning:**           ← researcher
**Date decided:**        ← researcher
```

Gates are listed in `CLAUDE.md` §9. Numbering there is a proposal reconciled from the v2
plan; confirm it before citing a gate number anywhere external.

---

*First entry: 2026-08-16. No gates decided yet.*

## HD-1 — Dialect-group assignment for the 77 provinces
**Date presented:** 2026-08-16
**Status:** OPEN — and as of 2026-08-22 `provinces.dialect_group` is **populated with
the unreviewed option-B proposal**, not NULL. See the loading note below.

**What depends on it:** RQ1's competing boundary set. Bible §5 RQ1 scope note picks
*linguistic* as the one comparison to run, so this column is the entire alternative
hypothesis. It also feeds `D_lang` in any partial-Mantel table and the upper-vs-lower
Isaan question that Surin was chosen to sit on.

**Options presented:**
  A. Five-way split (Central / Kam Mueang / Isaan-Lao / Dambro-Southern / Malay), assign
     ambiguous provinces to their majority group.
     Consequence: clean categorical variable, one province one label. Boundary provinces
     are misdescribed, and they are exactly where RQ1 looks for a change point.
  B. Five-way split with an explicit `transitional` sixth value for the ambiguous set.
     Consequence: honest, and `transitional` provinces can be reported separately or
     excluded in a sensitivity run. Costs a category that no ethnolinguistic map uses.
  C. Per-province membership weights over the five groups instead of a single label.
     Consequence: most faithful to the linguistic reality and supports a continuous
     `D_lang`. Substantially more work, and no published source gives the weights — they
     would be judgment calls needing individual defence.

**Recommendation given:** B.
**Consequence of choosing otherwise:** A makes the RQ1 result harder to defend precisely
at the boundaries the question is about. C is defensible but adds ~10 hours of sourcing
and turns one gate into fifteen.

**Ambiguous provinces found:** Tak, Phetchaburi, Ratchaburi, Chumphon, Prachuap Khiri
Khan, Uthai Thani, Nakhon Sawan, Phetchabun, Loei, Nakhon Ratchasima, Kanchanaburi,
Satun. Rationale for each is in the session report accompanying this entry.

**Selected: option B** (communicated in session, 2026-08-16).

*Implementation note (machine-written, not a substitute for the fields below).*
Migration `013_dialect_group_taxonomy.sql` adds a CHECK constraint permitting
`Central | Kam_Mueang | Isaan_Lao | Dambro | Malay | Transitional`. NULL remains
permitted — an unassigned province is honest, a wrongly-assigned one is not.
`data/reference/provinces.csv` is populated: Central 26, Isaan_Lao 18, Transitional 12,
Kam_Mueang 9, Dambro 9, Malay 3. **The per-province assignment is a proposal and has not
been reviewed** — see the session report for the three calls most worth checking
(Surin/Si Sa Ket/Buri Ram, Sukhothai/Phitsanulok, Nakhon Ratchasima).

*Loading note, 2026-08-22 (machine-written).* `scripts/load_geometry.py` has now been run
and all 77 rows are in `provinces`, with the same distribution as the CSV. This was a
deliberate choice to keep the database usable while the gate is open, taken in session on
2026-08-22 when the alternative — loading everything except this column — would have meant
a second load later. **The column therefore holds an unreviewed proposal and must not be
read as decided.** Nothing downstream may cite `dialect_group` until the fields below are
filled. To revert to the state this entry originally described:

```sql
UPDATE provinces SET dialect_group = NULL;
```

The earlier claim in this entry that the column "is NULL for all 77 rows and stays that way"
was accurate when written and is superseded by this note.

**Decision:**
**Reasoning:**
**Date decided:**

---

## HD-2 — Land-border definition
**Date presented:** 2026-08-16
**Status:** OPEN — `provinces.border_country` is populated with land borders only, and the
multi-border encoding is provisional.

**What depends on it:** `D_border` in any boundary comparison, and the "border province"
framing in RQ1/RQ3 discussion.

**Two questions, one gate.**

**(a) Does coastal proximity to Malaysia count as a border?**
  A. Land borders only. Satun, Songkhla, Yala, Narathiwat are MY; nothing else.
     Consequence: defensible, matches every official boundary dataset. Excludes Pattani,
     which is culturally continuous with the Malay-speaking south and has obvious
     maritime contact but no land border.
  B. Land borders plus maritime adjacency. Adds Pattani (and arguably Trang, Krabi,
     Phuket for Andaman-side contact).
     Consequence: better matches culinary reality in the deep south. "Maritime adjacency"
     has no standard definition, so the threshold becomes another judgment call to defend.

**Recommendation given:** A, with Pattani noted in the limitations register as a known
case where the administrative definition and the cultural reality diverge.

**(b) How are multi-border provinces encoded?** Chiang Rai borders both Myanmar and Laos;
Ubon Ratchathani borders both Laos and Cambodia. `border_country` is a single TEXT column.
  A. Pipe-delimited string (`MM|LA`) — what the CSV currently holds. Cheap; needs parsing
     everywhere and cannot be indexed or joined cleanly.
  B. `TEXT[]` array via a forward migration. Queryable, indexable, honest about
     cardinality. Costs one migration.
  C. A `province_borders` junction table. Most normalised; heaviest for two rows of data.

**Recommendation given:** B.
**Consequence of choosing otherwise:** A works but every consumer re-implements the split
and one of them will forget. C is correct and disproportionate at n=2.

**Selected: (a) option A, (b) option B** (communicated in session, 2026-08-16).

*Implementation note (machine-written, not a substitute for the fields below).*
(a) Land borders only. Pattani carries no `border_country`; the divergence from cultural
reality is recorded as limitation L17 rather than encoded.
(b) Migration `014_border_country_array.sql` converts `border_country` to `TEXT[]` with a
CHECK against `{LA,KH,MM,MY}` and a GIN index. Chiang Rai and Ubon Ratchathani are the two
multi-border rows. The CSV keeps the pipe-delimited form because CSV has no array type;
`scripts/load_geometry.py` splits on load.

**Decision:**
**Reasoning:**
**Date decided:**

---

## HD-3 (dcp_food) — Does `food.culture.go.th`'s `ai-train=no` signal apply to this project?
**Date presented:** 2026-08-16
**Status:** OPEN — nothing has been fetched from this domain beyond `robots.txt`.

**The finding.** The site's robots.txt permits `FlavorMapResearchBot` to fetch every
candidate path (`User-agent: * → Allow: /`, confirmed with `urllib.robotparser`). The same
file separately:

- sets `Content-Signal: search=yes,ai-train=no,use=reference`
- states these are **express reservations of rights under Article 4 of EU Directive 2019/790**
- issues `Disallow: /` to nine named AI crawlers, including **ClaudeBot**

So the letter permits the fetch and the signal reserves rights against AI use. This
project sits in the gap: it is academic research, and it feeds fetched text to the Claude
API for field extraction, and it publishes a derived dataset to HuggingFace.

**Three separable questions:**

1. *Is fetching allowed?* Yes, unambiguously, for our UA.
2. *Is extraction with an LLM "ai-train"?* Almost certainly not — no model is trained or
   fine-tuned. It is closer to `ai-input`, which the operator left **unspecified**, meaning
   neither granted nor restricted. But the nine-crawler blocklist shows the operator's
   general intent regarding AI, and ClaudeBot is on it.
3. *Does releasing a derived dataset conflict with `ai-train=no`?* The release contains
   normalised ingredient lists, province labels and dates — **not recipe prose** (Bible §7
   and §16 already forbid publishing the text). Someone could still train on the derived
   fields. The mitigation is real but not total.

**Options presented:**
  A. **Proceed as planned.** Fetch, parse, publish derived fields only.
     Consequence: defensible on the letter, and the derived-only release is a genuine
     mitigation. Risk: a reviewer, or the Department itself, reads the ClaudeBot block and
     `ai-train=no` as covering exactly this and the project looks like it lawyered a
     signal rather than honoured it. This is a Thai government cultural-heritage body and
     the researcher is a Thai student — the relationship matters beyond this dataset.
  B. **Write to the Department first**, describe the project, and ask for written
     permission. Proceed on a yes; drop or restrict on a no or on silence after a stated
     deadline.
     Consequence: slowest, and the strongest possible position. A permission email in
     `ETHICS.md` converts the project's biggest ethical exposure into a credibility asset,
     and Bible §13's "how much help did you have" logic applies here too. Costs 1–3 weeks
     of calendar in a window that has slack (Bible §19 puts deliberate slack in Oct–Dec).
  C. **Use it as a reference layer only**, never redistributed: fetch, parse, use for the
     RQ3 coverage comparison, and exclude every DCP-derived row from the HuggingFace
     release.
     Consequence: honours `use=reference` almost literally. Keeps the analytical value —
     RQ3's institutional-vs-commercial comparison is the point of this corpus — while
     removing the redistribution question entirely. Costs a source-exclusion flag through
     the export path, which the schema already supports via `source_type`.
  D. **Drop the source.** Consequence: loses the complete-by-design 77-province baseline
     that makes RQ3 a comparison rather than a bare blank map. Materially weakens the
     strongest research question.

**Recommendation given:** **B, with C as the fallback** if there is no reply. They are
compatible: send the email now, start under C's constraints, and relax to A only on an
explicit yes. That way the calendar does not stall on a reply that may never come, and
nothing is published that would have to be retracted.

**Note on scale.** Whatever is decided, the fetch is ~231 PDFs at 1 req/sec — about four
minutes of traffic. Volume is not the concern here; permission is.

**Decision:**
**Reasoning:**
**Date decided:**

---

## HD-21 — Does ตำบล (subdistrict) enter the database?
**Date presented:** 2026-08-22
**Status:** OPEN — no sub-provincial column exists on the recipe side at all, so nothing
has been implemented in either direction. `ETHICS.md` currently states both answers.

**Numbering note.** Proposed as HD-21, *not* HD-4. This gate was called "HD-4" in session
on 2026-08-22 before the numbering was checked; `CLAUDE.md` §9 already assigns HD-4 to
"read 20 parsed recipes by hand and write the defect list." §9's own header flags its
numbering as a proposal, and the Bible describes twenty gates, so this is a twenty-first
surfaced by the DCP form. Renumber freely — but in `CLAUDE.md` §9 and this file together.

**Why this is open.** `ETHICS.md` contradicts itself inside one section:

> l.102–103 — forms "carry informant names, house numbers, roads, **subdistricts**,
> postcodes, and mobile numbers. These are **discarded during parsing**, before any write"
>
> l.108 — "Retained from such forms: administrative geography (**ตำบล** / อำเภอ / จังหวัด).
> Administrative geography is not contact detail."

ตำบล *is* subdistrict. The document says it is both discarded and retained. Separately, the
session brief of 2026-08-22 asks for district **and** subdistrict on the schema, while
`db/migrations/008_fieldwork.sql` comments "District only — never subdistrict-plus-address."
Three statements, three positions.

**What actually exists.** `informants.district` is the only sub-provincial column in the
schema. `recipes`, `raw_recipes` and `province_attribution` carry no district and no
subdistrict. Any option below needs a forward migration.

**Two streams, and the rule need not be the same for both.** `informants` holds people the
researcher interviews under written consent — PDPA data subjects in the ordinary sense. The
DCP corpus is a set of documents *already published by a government department*, where the
dish and its ตำบล are public and the personal data is the submitter's name, house number,
road, postcode and mobile. Treating the two identically is part of what produced the
contradiction. A decision that splits them is legitimate and should say so explicitly.

**Options presented:**
  A. **Province only.** Discard ตำบล and อำเภอ at parse time, both streams.
     Consequence: strongest PDPA position, no re-identification surface. Loses the
     sub-provincial stamping that is one of the few things making the DCP corpus richer
     than a bare province label. RQ1's distance-decay runs on province centroids anyway, so
     the analytical cost lands on future work and on provenance, not on the current paper.
  B. **Province + อำเภอ (district); discard ตำบล.** One rule across both streams.
     Consequence: matches the rule already written into `008_fieldwork.sql`, and makes
     `ETHICS.md` internally consistent with a two-word edit. ~900 อำเภอ nationally, mean
     population ~70k — not identifying alone. Loses the finest geography the forms carry.
  C. **Province + อำเภอ + ตำบล; discard only the contact block** (name, house number, road,
     postcode, mobile).
     Consequence: fullest provenance, and it is what `ETHICS.md` l.108 already claims the
     project does. Defensible on the grounds that the Department has itself published this.
     But ~7,255 ตำบล nationally, mean population ~9k, and this corpus is *deliberately
     curated for dishes at risk of disappearing* (L15) — a rare dish plus a 9,000-person
     subdistrict is a small haystack, and PDPA covers indirect identification.
  D. **Retain ตำบล in a column flagged non-exportable.** Kept for internal provenance and
     QA, excluded from every release, with HD-20's final read-through as backstop.
     Consequence: keeps the information without publishing it. But it is still "in a table,"
     which is exactly what the rule at the top of that `ETHICS.md` section says never
     happens — so choosing D means rewriting the rule, not just the retained-fields list.

**Recommendation given:** **B**, with the split stated explicitly: อำเภอ on both streams,
ตำบล on neither.

**Consequence of choosing otherwise:** C is the option with the strongest positive argument
— the data is already public — and if sub-provincial resolution turns out to matter for
RQ3's coverage cartography, C is what makes that possible. The reason to still prefer B is
that **the conservative choice is unusually cheap here**: the 231 raw PDFs are retained on
disk, so ตำบล can be recovered by re-parsing at any point. This is not the usual
irreversible discard. Taking the narrow option now costs one re-parse later if the
judgement changes, whereas taking C now and publishing means the disclosure cannot be
withdrawn. A is defensible but discards อำเภอ for no privacy gain that B does not already
secure. D is the honest form of C and should be chosen over C if the answer is "keep it but
never publish it."

**What this gate blocks.** The parser cannot be written until it is decided — the field list
is the parser's output contract, and `redaction_log`'s per-class counts depend on knowing
which classes are stripped. It also fixes the wording of `ETHICS.md` l.102–108, which stays
self-contradictory until then.

**Decision:** **B — province + อำเภอ (district); ตำบล (subdistrict) on neither stream.**
Chosen by the researcher in session, 2026-09-29, in answer to a request that interviews
require subdistrict. The agent flagged that requiring it would decide this gate, and the
researcher chose B. This is the rule already implemented for the DCP stream (the PDPA
parser drops ตำบล) and for interviews (`informants.district` only). `ETHICS.md` l.108,
which says ตำบล is retained, is now wrong and needs its two-word edit.
**Reasoning:**            ← researcher
**Date decided:** 2026-09-29

---

## Note — Figure 4 generated before pre-registration
**Date:** 2026-08-22
**This is not a gate.** It is a record of a rule being knowingly set aside, written so
the history does not have to be reconstructed later.

`docs/hypotheses.md` carries no predictions — all five RQ entries are still empty
checkboxes. The standing rule is pre-registration before analysis. Figure 4 is Bible §21
item 2, which is analysis. It was generated anyway, on the researcher's explicit
instruction in session on 2026-08-22, after the position was put and restated.

**What this costs.** The Figure 4 result cannot be cited as testing a prior prediction,
because none was registered. Any later claim that the regional pattern was expected is
unsupported by the repository, and the git history shows the figure preceding the
hypotheses file. Predictions written after this date describe a result already seen.

**What it does not cost.** Nothing else. The remaining four RQs are unaffected, and
registering predictions for them before their analyses still works normally. The
labelled-recipe fraction (§21 item 1) has not been run, and RQ3's prediction can still
be registered before it.

**Mitigating facts, stated rather than relied on.** This corpus cannot support the
figure's question anyway — the programme shortlists exactly three menus per province, so
per-province prevalence is confined to {0, ⅓, ½, ⅔, 1}, and L15 records that the corpus
is curated for rarity rather than sampled from practice. The figure is a demonstration
that the institutional corpus is the wrong instrument for RQ1-style prevalence work, not
a measurement of Thai cooking. The real Figure 4 needs the web corpus, which does not
exist yet.

**Recommended repair.** Write `docs/hypotheses.md` before the labelled-recipe fraction is
measured, and state in the paper's methods that Figure 4's exploratory version preceded
pre-registration while the confirmatory analyses did not. A stated exception is
defensible; a silent one is not.

---

## Note — the labelled-recipe fraction was measured before pre-registration

**Date:** 2026-08-23

The standing rule is pre-registration before analysis. `docs/hypotheses.md` still carries
no predictions — all five RQ entries are empty checkboxes — and the labelled-recipe
fraction is Bible §21 item 1, which is analysis, and the one the note of 2026-08-22
explicitly said RQ3 could still be registered ahead of. It was measured anyway, on
instruction in session.

**What it costs.** The 1.3% figure cannot be cited as testing a prior prediction about
RQ3, and an RQ3 prediction written after today describes a result already seen. This is
the second such exception; the first was Figure 4, one day earlier. Two is a pattern
rather than an accident, and the pattern is that analysis is running ahead of the file
meant to precede it.

**What it does not cost.** RQ1, RQ2, RQ4 and RQ5 are unaffected and can still be
registered normally. The measurement itself is not weakened — it is a descriptive count
with a hand audit attached, not a hypothesis test, and 1.3% against a 35% threshold is
not a result a prediction would have changed.

**Recommended repair.** Write the four remaining predictions in `docs/hypotheses.md`
before any further analysis runs, and state in the paper's methods that the two §21
blocking items preceded pre-registration while the confirmatory analyses did not.

## Evidence for HD-3 — the consumer-source go/no-go

**Date presented:** 2026-08-23

`docs/labelled_fraction.md` is the measurement HD-3 has been waiting on for
`kapook_cooking`: 2,521 pages with a readable ingredient list, of which **33 (1.3%)** carry
a province label that is a claim about the dish, against a §11 threshold of 35%.
Region-level claims reach 6.2%.

**Options presented:**
  A. **Keep the source, reframed.** Treat kapook as a coverage corpus rather than an
     attribution corpus: it answers RQ3 well and RQ1 not at all.
     (consequence: honest, and RQ3 becomes the project's spine. The province-level
     ambition in RQ1 has to be withdrawn or rebuilt on fieldwork and the DCP corpus.)
  B. **Build a second consumer source first** (`doae`, `tat`, `pantip_food`) and re-measure
     before deciding.
     (consequence: costs weeks. A second source would have to reach roughly 70% labelled
     to pull a combined corpus to 35%, which nothing in the audit suggests is likely.)
  C. **Drop the source.** (consequence: loses the only consumer corpus in hand and the only
     evidence for RQ3's central claim. Not recommended — a 1.3% labelled fraction is a
     finding, and rule 9 says negative results ship.)

**Recommendation given:** A, with the 78-row hand audit in
`docs/kapook_province_hits_audit.csv` confirmed by the researcher first. The `dish` /
`ingredient` boundary is a judgment call and the headline number rests on it.

**Audit confirmed 2026-08-23.** The researcher reviewed the 78 rows and agreed with all 33
`dish` calls. 1.3% is a confirmed figure. The go/no-go on the source itself — option A, B
or C above — is still open.

**Decision:** **A — keep the source, reframed.** kapook is a coverage corpus, not an
attribution corpus. Recorded from the researcher's instruction in session, 2026-08-23; the
choice is theirs, the transcription is the agent's.
**Reasoning:**            ← researcher. Still empty, and it is the field the methods
section will quote. The decision is recorded; the argument for it is not.
**Date decided:** 2026-08-23

**What A commits the project to.** RQ3 becomes the spine and leads the abstract, which §4
already said. RQ1's province-level form is withdrawn — §4's own constraint fires below 35%
— and whether it is rebuilt at region level on this corpus, rebuilt on fieldwork and the
DCP corpus, or dropped is **a separate decision and is not taken here**. The kapook fetch,
parse and storage rules continue unchanged under the 2026-08-22 audit.

**Not affected: HD-3 (dcp_food) above, which stays open.** That gate is about
`food.culture.go.th`'s `ai-train=no` signal and the ClaudeBot blocklist, and nothing has
been fetched from that domain beyond robots.txt. Two sources, two go/no-go decisions.

---

## Figure 2 replacement specification

**Date presented:** 2026-08-23
**Status:** OPEN. §6's Figure 2 row is marked not-buildable and stands until this is settled.

§6 specifies Figure 2 as a distance-decay scatter over ~2,900 province pairs. RQ1 now runs
on four regions, which give six pairs. The draft replacement is
`docs/figure2_spec_draft.md`: separation against geographic distance with permutation-null
intervals, plus a companion panel showing the six nulls, and no fitted line.

**Options presented:**
  A. **Adopt the draft as specified**, both panels, and load GADM so panel A's geographic
     axis exists.
     (consequence: keeps RQ1's geographic question in the frame and can show whether
     separation tracks distance — the answer to which is currently unknown. Costs the GADM
     load, which Figure 1 needs anyway.)
  B. **Adopt the fallback only** — forest plot, no geographic axis.
     (consequence: buildable today, no new dependency. Loses the ability to say anything
     about distance, which is what RQ1 was originally about.)
  C. **RQ1 ships without a figure**, leaning on the table in `docs/rq1_region_level.md`.
     (consequence: honest, and six points may not deserve a figure. Costs RQ1 its place in
     the figure list, and a reader skimming figures would not know the question was asked.)

**Recommendation given:** A. Figure 1 needs the GADM load regardless, so the marginal cost
is small, and whether compositional difference tracks distance is the closest thing to an
answer RQ1 still has. B is the right fallback if the geometry load proves troublesome.

**Decision:** **A — adopt the draft, both panels, with the geographic axis.** Recorded from
the researcher's instruction in session, 2026-08-23.
**Reasoning:**            ← researcher
**Date decided:** 2026-08-23

**Built and adopted the same day.** `scripts/make_figure2.py` + `src/viz/figure2.py`, wired
into `make figures`. The spec is now `docs/figure2_spec.md` and §6's row points at it.

*The GADM dependency was never unmet.* The draft recorded the geometry as absent; it was
read off `provinces.csv`, which ships with its centroid columns empty **by design** because
`load_geometry.py` derives them into the database rather than having 77 coordinate pairs
typed by hand. All 77 provinces already had `geom` and a centroid. Nothing had to be
downloaded. The draft's option B was therefore weighed against a cost that did not exist —
the decision is unaffected, since A was chosen and A is what was buildable, but a cost
estimate that wrong is worth recording rather than quietly correcting.

**The geographic axis earned itself.** The two closest region pairs are the two most
separated, and the farthest pair is not separated at all. Compositional difference does not
track distance at this resolution — a statement the forest-plot fallback could not have
made.

**Consequential edit made under this decision:** §4's RQ1 output — "a number in kilometres:
the width of the boundary zone" — is struck through and replaced. §4 and §6 now agree.

**Numbering decided 2026-08-23: it stays Figure 2.** It answers RQ1 and occupies RQ1's slot,
and the continuity is real — the same question, asked of a corpus that cannot support the
original form of it. The discontinuity is carried in the methods section rather than in the
figure number: Figure 2 was respecified after the labelled fraction came in at 1.3%, and the
distance-decay curve its first specification called for was never run. **This gate is now
fully closed.**

**Two things this decision drags with it, whichever way it goes.** §4's RQ1 output — "a
number in kilometres: the width of the boundary zone" — does not survive and needs
amending, or §4 and §6 will disagree. And a figure this far from its specification may
deserve a fresh number rather than inheriting Figure 2's, so that the paper's figure list
does not imply continuity with a distance-decay analysis that was never run.

**Decision:**
**Reasoning:**
**Date decided:**

---

## Evidence for RQ5 — the checkbox extraction go/no-go
**Date presented:** 2026-08-30
**Status:** OPEN. Bible §23 item 3 and §22's HIGH risk row both resolve here.

Full measurement and method: [`docs/checkbox_extraction.md`](checkbox_extraction.md).
Regenerate with `uv run python -m scripts.measure_dcp_fields`.

**The finding, in two parts.** The extraction works: endangerment is recovered on 157 of
231 documents (68.0%) against a corpus ceiling of 160 (69.3%), so the parser is within 1.3
points of everything that is there to get. The 32% gap is 71 documents where no value
exists to recover — §3 present but unticked (34), §3 absent from the form variant (25),
image-only scans (12) — plus three that were read individually, one a false positive of
the bucket test and two genuinely corrupted.

**And RQ5 still has no data.** §6 compares official endangerment against cooks in Nan and
Surin *on the same dishes*, and the state selected three dishes per province. RQ5's sample
is therefore six documents. Four carry an endangerment level. **All four carry the same
level — `transmitted`.** Figure 5 is specified as a confusion matrix whose off-diagonal
cells are the interesting ones; with one distinct official value there is no matrix, and
no answer the cooks give can produce one.

This is a question-design result, not an extraction failure, and it is not something a
better parser can fix.

**Options presented:**
  A. **Keep RQ5, reframed as an existence claim.** Report the four Nan/Surin dishes the
     state calls `transmitted` and ask whether cooks agree, without an agreement statistic.
     Consequence: honest and cheap, and §6 already uses this framing for RQ3 ("six of six
     cooks in Surin named…"). But it is a much smaller claim than "do cooks agree with the
     state", and Figure 5 does not survive in its specified form.
  B. **Widen the fieldwork provinces** so the official axis has variance. The corpus-wide
     distribution does vary — `near_lost` 105, `transmitted` 42, `lost` 10 — so provinces
     with a `near_lost` or `lost` dish exist and could be selected deliberately.
     Consequence: the strongest version of RQ5, and the only one that yields a real matrix.
     Costs a third trip, or replaces one of the two already planned. §22 already lists
     unbooked trips as the top risk; this raises that risk rather than lowering it.
  C. **Drop RQ5 and promote a replacement.** Consequence: §6 goes to four questions. §7
     already marks RQ5 "Conditional" and §22 says to "have a replacement question ready",
     so this is the pre-registered contingency firing exactly as designed — which is a
     methods-section asset, not a retreat.
  D. **Keep RQ5 against the full corpus**, comparing official endangerment to something
     other than fieldwork. Consequence: 157 documents is a real sample, but there are no
     cooks in it. Whatever it compares against, it is no longer the question §6 asks.

**Recommendation given:** **A now, B only if a third trip is genuinely bookable.** A costs
nothing, keeps the fieldwork honest, and can be written up in a paragraph. B is the better
question and the worse schedule risk, and the decision between them is a calendar
judgment rather than a methods one. C stays available and loses least if the trips slip —
and per §7 it was always the pre-registered fallback.

**Update, 2026-09-28 (machine-written, factual only).** HD-29 replaced Surin with Buri
Ram. The fieldwork sample's official axis is now three levels with **two** distinct
values (`transmitted` ×2, `near_lost` ×1), so a matrix is possible. The Decision field
below is still open.

**Note on scope.** This measurement makes no claim that the four recovered fieldwork values
are *correct*. They are what the extractor reads from a ticked box. Confirming four values
against four PDFs by eye is a ten-minute job and should happen before any of the options
above is acted on.

**Decision:** **B — widen the fieldwork provinces**, in the form HD-29 already enacted:
Buri Ram replaces Surin, not a third trip. The fieldwork sample's official axis now has
two distinct values (`transmitted` ×2, `near_lost` ×1), so Figure 5's matrix can exist.
Recorded from the researcher's instruction in session, 2026-09-29; the choice is theirs,
the transcription is the agent's.
**Reasoning:**            ← researcher
**Date decided:** 2026-09-29

**Still to do before acting on it**, per this gate's own scope note: confirm the three
fieldwork levels by eye against northeast_6_1, northeast_6_3 and north_6_1.

---

## Note — this session could not reach either the DCP corpus or GADM
**Date:** 2026-09-12
**This is not a gate.** It is an infrastructure fact about one execution environment,
not a change to any ethics or research decision above.

A session was asked to continue Tasks 3-5 of the build plan: run the parser against the
real 231-document DCP corpus and `tests/test_pdpa.py` against it, load the official
register into Postgres, and report first corpus statistics (recipes per province,
distinct raw ingredient strings, endangerment and acquisition-mode distributions, top
ingredients).

**Outbound network access to `food.culture.go.th` is denied by this session's own
sandbox egress policy** — confirmed both by a direct connection test and by
`scripts/fetch_dcp_food.py`'s own robots.txt preflight, both returning a policy-level
403 before any request reaches the site. This is unrelated to HD-3's `ai-train=no`
question above, which is about whether the *site* permits the fetch — the site was
never reached to ask. `data/raw/dcp_food/` is gitignored by design (rule 8 — the raw
PDFs carry informant PII and must never enter version control), so the 231 documents
fetched on 2026-08-16 are not present in this clone and could not be re-fetched here.
Outbound access to GADM's host (`geodata.ucdavis.edu`, needed by
`scripts/load_geometry.py` for `provinces.geom` and centroids) is denied the same way.
Per this session's own proxy guidance, a policy denial is reported rather than routed
around — no alternate mirror or workaround was attempted for either host.

**Consequence.** No new document was parsed, no row was written to `recipes` beyond
what a future load will add, and no Task 5 number in this note is a fresh measurement.
The corpus-wide distributions already computed on 2026-08-30 and committed to
`data/processed/dcp_field_recovery.json` — `dish_category`, `occasion`, and
`endangerment` value counts across all 231 documents — still stand and can be quoted
from that file; nothing about them changed today.

**What was done instead — machinery only, verified against an empty database rather
than real data.**

- Migration `015_register.sql` adds `recipes.register` (`official | commercial |
  domestic`, NOT NULL) and carries it through `v_recipes_clean`. CLAUDE.md §3 calls this
  "the single most important column in v4" and says it "must not be retrofitted"; it did
  not exist under any name before this migration, and is added now, before any row
  exists in `recipes` anywhere.
- Migration `016_cook_along_log.sql` adds the `cook_along_log` table Bible §7.4 / RQ4
  needs, seeded empty — no cook-along has run.
- `scripts/parse_dcp.py` now writes `register='official'` on every row it loads from the
  DCP corpus, since that corpus is definitionally the state's own register (Bible v4
  §3) — not a judgment call, a fact about the source.
- `Makefile` gained a `db-dump` target wired to the pre-existing `scripts/dump_db.sh`.
- All 16 migrations verified to apply cleanly to an empty database (`sudo -u postgres
  psql` + local PostgreSQL 16 with `postgresql-16-postgis-3` installed, substituting for
  the Docker Compose stack `docker-compose.yml` specifies — this session's container has
  no Docker daemon available. The schema this produces is identical; only the
  provisioning mechanism differs, and it is not a substitute in any environment that can
  run `docker compose up`).
- Full test suite, `ruff check`, and `mypy` all pass unchanged (102 passed, 19 skipped —
  the 19 are exactly the tests gated on the raw corpus being present, per
  `tests/*::raw corpus not present`, i.e. `pytest -rs`).

**What still needs an environment with the right network access.** Running
`scripts/fetch_dcp_food.py` and `scripts/parse_dcp.py` against the live corpus, and then
the Task 5 queries against a freshly loaded database. `.env`'s
`SCRAPER_CONTACT_EMAIL` was set to the researcher's own address for this run, on
explicit confirmation in session — carried here as a fact about what was configured,
not as a decision this file records.

---

## HD-22 — What is a "recipe" on a kapook page?
**Date presented:** 2026-09-12
**Status:** OPEN — `scripts/parse_kapook.py` does not exist. `make ingest` loads
dcp_food only; `make scrape` fetches both sources.

**What depends on it.** Every kapook-derived row in `recipes` — the entire commercial
register (Bible v4 §3's three-way official/commercial/domestic split) has no loader
until this is settled. RQ1, RQ2, and Figure 6 all read `register='commercial'` rows
that cannot exist before this gate closes.

**The finding.** `src/ingest/kapook_page.py` already declines to answer this — its own
docstring: "Deciding how a page maps to rows in `recipes` is an analytical choice about
the unit of observation, not a parsing detail, and it is left to the caller." A page
yields one or more `IngredientSection`s (heading + ingredient lines), and the corpus
contains at least three distinct shapes that look identical structurally (N sections on
one page) but mean different things:

  1. **One dish, one section.** The common case — `title_th` is the dish name, the
     section is its ingredient list. Unambiguous.
  2. **One dish, several sections.** E.g. ส่วนผสม ตัวแป้ง (batter) + ส่วนผสม น้ำจิ้ม
     (dipping sauce) — one recipe, two ingredient groups. Splitting these into two
     `recipes` rows would double-count one dish as two.
  3. **Several dishes, one page (a roundup).** `view159758` carries 46 ingredient
     sections, one per dish in a listicle. Pooling these into one `recipes` row would
     merge 46 unrelated ingredient lists into one fictitious "recipe".

Nothing in the markup distinguishes (2) from (3): both are "a page with N>1 sections",
and telling them apart requires reading whether the section headings name qualifiers of
one dish or names of different dishes — exactly the kind of judgment `measure_labelled_
fraction.py` sidestepped by measuring at the **page** level and saying so explicitly
("the unit of observation is unresolved for this source").

**Options presented:**
  A. **One row per page, always.** Pool every section's items into one ingredient list;
     `dish_name_th` from `title_th`.
     Consequence: cheapest, and correct for shape (1) and (2). Silently wrong for shape
     (3) — a listicle becomes one "recipe" whose ingredient list is the union of up to
     46 unrelated dishes, which would corrupt every ingredient-profile measure RQ1/RQ2
     run on it. No count in hand for how many of the 2,521 usable pages are listicles,
     so the damage is unquantified.
  B. **One row per section, always.** `dish_name_th` from the section heading (falling
     back to `title_th` when the heading is only the ingredient-keyword itself, e.g.
     bare "ส่วนผสม").
     Consequence: correct for shape (3). Wrong for shape (2) — a single dish's batter
     and sauce become two fabricated "recipes", each missing half its own ingredient
     list, which is arguably a worse corruption than A's for exactly the well-structured
     pages that bothered to separate components.
  C. **Load only unambiguous single-section pages (shape 1) now; hold multi-section
     pages out of `recipes` entirely, counted and reported rather than guessed.**
     Consequence: no fabricated unit of observation in either direction. Costs whatever
     fraction of the 2,521 usable pages have more than one section — unmeasured, but
     the fetched corpus and `src/ingest/kapook_page.py` are both already in hand, so
     that fraction is a five-minute count once this option is chosen, not a blocker to
     choosing it.
  D. **Read a sample of multi-section pages by hand and write a rule** (e.g. a heading
     that repeats a known dish-category word or matches a short list of "part" nouns —
     ตัวแป้ง, น้ำจิ้ม, ไส้ — means "same dish, split section"; anything else means "new
     dish").
     Consequence: recovers most of what B and C each give up, but the rule itself is a
     vocabulary-granularity judgment call in the same class as HD-6/HD-9 — how many
     "part" nouns, how confidently a heading must repeat one — and would need its own
     documented inclusion rules the same way `dish_categories` does.

**Recommendation given:** **C now, D as a follow-up if the held-out fraction turns out
large enough to matter.** C is the only option that cannot silently corrupt an
ingredient-profile measurement, and rule 9 (negative results ship) covers reporting
the held-out count plainly rather than treating it as a defect. A and B each get one of
the two multi-section shapes wrong in a way that would not be visible again until RQ1's
numbers looked strange.

**Decision:** **C — load only unambiguous single-section pages now; hold multi-section
pages out of `recipes`, counted rather than guessed.** Recorded from the researcher's
instruction in session, 2026-09-12; the choice is theirs, the transcription is the
agent's.
**Reasoning:**            ← researcher. Still empty, and it is the field the methods
section will quote. The decision is recorded; the argument for it is not.
**Date decided:** 2026-09-12

**What C commits the project to.** `scripts/parse_kapook.py` loads a `recipes` row only
for a page with exactly one `IngredientSection`. Every other fetched page still gets a
`raw_recipes` row (parsed content and all, nothing lost) but no `recipes` row — held out,
not dropped, and re-visitable once shapes (2) and (3) get a rule of their own (D above,
or a fresh option). Options A, B, and D remain available for that follow-up; this
decision closes only "what loads today," not the rest of HD-22.

---

## HD-23 — Which register does the eligibility threshold apply to?
**Date presented:** 2026-09-28

**The finding.** §7.5 sweeps eligibility over thresholds 5–30, written when every
research question ran on a single web corpus. Under Bible v4 the corpus is three
registers, and two of them can never clear the lowest threshold by construction:
**official** has at most 3 recipes per province (the state selected three dishes;
measured 2026-09-28: 73 provinces, max 3, median 3), and **domestic** will be ~6
interviews in each of Nan and Surin and nothing elsewhere. `sweep_by_register()`
(`src/analyze/eligibility.py`) reports every register separately and never pools them
(§3.2); what it does not settle is which register's count decides whether a province
enters an analysis.

**Options presented:**
  A. **Commercial only.** The threshold applies to the commercial register; official
     and domestic are complete-by-design samples, included wherever they exist.
     (consequence: the sweep measures the one register whose size is a sampling
     accident. RQ1 includes a province when its commercial count clears k; official is
     always present, domestic only for Nan and Surin. With kapook's 1.3% labelled
     fraction, few provinces may clear even k=10 — visible in the sweep output now
     rather than discovered at analysis time.)
  B. **Every compared register must clear k.** (consequence: official never clears 5,
     so every province is excluded from every register comparison — RQ1 is empty by
     construction.)
  C. **Pooled count across registers.** (consequence: violates §3.2 — 3 official plus
     12 commercial recipes is not 15 of anything.)
  D. **Decide per analysis.** (consequence: most flexible, but defers the question to
     each analysis and invites inconsistent eligibility across figures.)

**Recommendation given:** A. Official and domestic are not samples whose size is chosen
by a threshold; B empties RQ1 and C breaks §3.2.

**Decision:** **A — the threshold applies to the commercial register only.** Recorded
from the researcher's instruction in session, 2026-09-28; the choice is theirs, the
transcription is the agent's.
**Reasoning:**            ← researcher
**Date decided:** 2026-09-28

**What A commits the project to.** `scripts/eligibility_sweep.py` sweeps the commercial
register only. Official and domestic rows enter analyses wherever they exist, without a
count threshold. Headline results are still reported at k = 10 / 15 / 25 (§7.5).

---

## HD-24 — `PROVINCE_MIN_N`, the caption helper's default threshold
**Date presented:** 2026-09-28

**The finding.** `PROVINCE_MIN_N = 20` (`src/config.py`) is only the default threshold
for `eligibility.caption()` — not a gate (§7.5). But 20 is not one of the headline
thresholds (10 / 15 / 25), so a caption written with the default describes a threshold
no headline result is reported at.

**Options presented:**
  A. **10** — the lowest headline threshold. (consequence: with a sparse commercial
     register (HD-23), a default caption is least likely to read "n = 0 of 77".)
  B. **15** — the middle headline threshold. (consequence: matches the central
     result; more captions may show very small n.)
  C. **Keep 20.** (consequence: default caption matches no headline result.)
  D. **Remove the default; every caller passes a threshold.** (consequence: no
     implicit threshold anywhere, at the cost of one argument per figure.)

**Recommendation given:** A.

**Decision:** **A — `PROVINCE_MIN_N = 10`.** Recorded from the researcher's instruction
in session, 2026-09-28; the choice is theirs, the transcription is the agent's.
**Reasoning:**            ← researcher
**Date decided:** 2026-09-28

---

## HD-25 — Dish order on the pipeline-fidelity matrix (RQ4)
**Date presented:** 2026-09-28

**The finding.** The RQ4 matrix is 8 dishes × 5 information classes (§6). §5's ordering
trap applies — never alphabetical — but "geographic or by cluster" was written for
province matrices; with 8 dishes the order needs choosing. The five classes keep §6's
order (quantities, order, technique, specificity, completeness).

**Options presented:**
  A. **By information lost** — score lost = 2, degraded = 1, survived = 0; most-damaged
     dish first; ties broken by cook date. (consequence: the matrix analogue of
     cluster ordering — the loss gradient is the first thing the eye reads.)
  B. **Geographic** — by the recipe's province, distance from Bangkok. (consequence:
     consistent with other figures, but 8 dishes may carry no geographic pattern in
     fidelity, and the figure would then read as noise.)
  C. **Classifier-wrong group first**, each group by loss. (consequence: foregrounds a
     contrast §7.4 plans for, at the cost of splitting the gradient.)
  D. **By cook date.** (consequence: no structure; could encode the researcher's own
     learning curve rather than the pipeline's.)

**Recommendation given:** A.

**Decision:** **A — by information lost, ties by cook date.** Recorded from the
researcher's instruction in session, 2026-09-28; the choice is theirs, the
transcription is the agent's.
**Reasoning:**            ← researcher
**Date decided:** 2026-09-28

**Open detail the decision leaves:** a cell that was not recorded (NULL) scores 0 for
ordering — it is drawn as "not recorded", never as survived.

---

## HD-26 — What the RQ4 cooking sheet shows
**Date presented:** 2026-09-28

**The finding.** RQ4 cooks 8 dishes "from the cleaned dataset's ingredient list, not the
original source page" (§7.4). What the sheet prints *is* the treatment: every field it
shows is information the pipeline is credited with preserving. `recipe_ingredients`
carries no position column and keys on `(recipe_id, canonical_id)`, so ingredient order
is not stored and the sheet cannot restore it; it lists ingredients by category, then
Thai name — an order carrying no information from the source.

**Options presented:**
  A. **Cleaned table, no raw text** — canonical Thai name, English gloss, `quantity_g`
     where convertible (else "no quantity" / "quantity not converted"), acquisition
     mode. (consequence: tests the cleaned dataset as stored; the quantities class
     is a real measurement, survived or degraded.)
  B. **Release view only** — Thai name and English gloss, as `recipes.parquet` ships
     (§12). (consequence: tests the public artifact strictly; quantities is "lost"
     for every dish by construction.)
  C. **Also include `raw_text`.** (consequence: the source line leaks back in — RQ4
     would no longer test the pipeline.)

**Recommendation given:** A.

**Decision:** **A — cleaned table, no raw text.** Recorded from the researcher's
instruction in session, 2026-09-28; the choice is theirs, the transcription is the
agent's.
**Reasoning:**            ← researcher
**Date decided:** 2026-09-28

---

## HD-27 — Ingredient category taxonomy for the lexicon
**Date presented:** 2026-09-28
**Relation to other gates:** part of HD-6/HD-10 (the lexicon). Distinct from HD-9, which
is the *dish*-category taxonomy RQ5 uses; this one categorises *ingredients* and feeds
Figure 6.

**The taxonomy (15 categories):**
`aromatic`, `chilli`, `herb`, `spice`, `vegetable`, `fruit`, `protein_meat`,
`protein_fish`, `protein_other`, `coconut`, `acid`, `fat`, `starch`, `sweetener`, `other`.

**Assignment rule.** One category per canonical ingredient, assigned by **culinary role,
not botany**. Kaffir lime leaf (ใบมะกรูด) is `aromatic`, not `fruit`.

**Fermentation is an axis, not a category.** A separate boolean `is_fermented` on each
entry, required, with no default. ปลาร้า is `protein_fish` + fermented; ผักดอง is
`vegetable` + fermented; น้ำปลา is `protein_fish` + fermented.

**The `other` ceiling.** `other` stays under 5% of the lexicon. Past that, the taxonomy
needs revisiting, and that goes in `docs/limitations.md`.

**Alternatives rejected:**
  A. **`fermented` as a category.** Rejected: it would force a choice between the base
     ingredient and the process. ปลาร้า filed as `fermented` disappears from
     `protein_fish`, and fish-as-protein and fermentation stop being measurable
     separately. A boolean keeps both axes.
  B. **Coconut under `fat`.** Rejected: coconut cream is a primary North/Isaan vs.
     Central/South divider, and it would be invisible inside a category shared with
     vegetable oil and lard.
  C. **A generic `seasoning` bin.** Rejected: it absorbs everything ambiguous and tells
     Figure 6 nothing. `acid` is split out instead, because sour is a primary Thai
     flavour axis and tamarind vs. lime vs. som khaek separates regions.

**Decision:** **The 15-category taxonomy above, the culinary-role assignment rule,
`is_fermented` as a separate required boolean, and the 5% ceiling on `other`.**
Specified by the researcher in session, 2026-09-28; the taxonomy, rule and reasons are
theirs, the transcription is the agent's.
**Reasoning:** (researcher's, transcribed.) Fermentation as a boolean keeps the base
ingredient and the fermentation axis independently measurable. Coconut is its own
category because coconut cream is a primary North/Isaan vs. Central/South divider and
would be invisible inside a category shared with vegetable oil and lard. There is
deliberately no generic `seasoning` category: it absorbs everything ambiguous and tells
you nothing in Figure 6. `acid` is separate because sour is a primary Thai flavour axis
and tamarind vs. lime vs. som khaek separates regions.
**Date decided:** 2026-09-28

**How it is enforced.** Migration 023 adds `is_fermented BOOLEAN NOT NULL` (no default)
and a CHECK constraint on `category` listing exactly these 15 values.
`src/clean/lexicon.py` refuses an unlisted category, a missing or non-boolean
`is_fermented`, and a lexicon where `other` exceeds 5% of entries, which stops the load
and points at `docs/limitations.md`. Changing the list means a new migration and an
amendment here, never an edit to 023.

### HD-27 amendment — `seasoning` added (2026-11-06)
**Context:** the first 200 candidate entries put about 35 (≈17%) in `other`, over the 5%
ceiling. Most were sauces, salt, MSG and seasoning powders. The agent suggested merging
state variants into aliases, excluding non-ingredients, and a seasoning category.

**Decision:** **Add a sixteenth category, `seasoning`.** Instructed by the researcher in
session, 2026-11-06 ("add … the new category seasoning to the loader"). This reverses
rejected option C above; the original reasoning against a generic bin is kept on record.
**Reasoning (researcher's, edited from a Claude draft):** About 17% of the first 200
entries fell into `other`, over the 5% ceiling, mostly sauces, salt, MSG and powders whose
culinary role is seasoning. A named category is more informative than an overflowing
`other`.
**Inclusion rule — DECIDED 2026-11-06** (the researcher adopted Claude's suggested
wording): "`seasoning` = condiments and seasoning agents added mainly to adjust
saltiness, umami, sweetness or sourness at the table or during cooking, not as a base or
bulk ingredient of the dish."

**Entries to review against the rule (listed 2026-11-06; nothing moved).** A reading of
the rule's wording against `data/reference/lexicon/canonical_ingredients.csv` as it stands
(38 `seasoning` entries). Which entries move, and where, is the researcher's call.
- **`seasoning` entries that may break it:**
  - *A base or bulk ingredient, not an adjuster:* `ING_0193 กิมจิ` (kimchi; HD-27's own
    example put ผักดอง under `vegetable`), `ING_0431 มิโสะ` (the base of miso soup),
    `ING_0416 ผงดาชิ` and `ING_0296 ซุปก้อน` (stock bases; `น้ำซุป` and `น้ำซุปไก่` are
    `other`), `ING_0373 โคชูจัง` (a paste base), `ING_0295 ซอสเทอริยากิ` (a glaze base),
    `ING_0409 น้ำสลัด` (a dressing that is the salad's sauce).
  - *Adjusts something outside the four tastes:* `ING_0398 มัสตาร์ด` (pungency);
    `ING_0155 เหล้าจีน`, `ING_0380 ไวน์ขาว`, `ING_0456 เหล้ารัม`, `ING_0457 สาเก`
    (aroma; `ING_0317 มิริน` adds sweetness and fits).
  - *Borderline:* `ING_0246 ตั้งฉ่าย` (a preserved vegetable used to salt soups).
  - *Record mismatch:* the batch decisions above say `ING_0002 น้ำปลา` "is still
    `protein_fish`", but the file has it as `seasoning`. One of the two is out of date.
    *Resolved 2026-11-06: the file is correct; see the correction note in HD-6's batch
    decisions.*
- **Non-`seasoning` entries that may fit it:**
  - *`sweetener`, sugars added to adjust sweetness:* `ING_0003 น้ำตาลทราย`,
    `ING_0015 น้ำตาลปี๊บ`, `ING_0055 น้ำตาลทรายแดง`, `ING_0069 น้ำตาลมะพร้าว`,
    `ING_0094 น้ำตาล`, `ING_0098 น้ำเชื่อม`, `ING_0146 น้ำตาลทรายขาว`,
    `ING_0225 น้ำตาลกรวด`, `ING_0226 น้ำตาลโตนด`, `ING_0346 น้ำตาลแว่น`,
    `ING_0472 น้ำอ้อยก้อน`, `ING_0045 น้ำผึ้ง`. (In desserts sugar is bulk, so "mainly"
    differs by dish.)
  - *`acid`, added to adjust sourness:* `ING_0013 น้ำมะนาว`, `ING_0031 มะนาว`,
    `ING_0070 น้ำมะขามเปียก`, `ING_0097 น้ำส้มสายชู`, `ING_0217 น้ำเลมอน`,
    `ING_0256 ส้มแขก`, `ING_0341 ซอสเปรี้ยว`, `ING_0348 น้ำส้มพริกดอง` (a table
    condiment), `ING_0407 น้ำมะกรูด`, `ING_0410 น้ำส้มสายชูบัลซามิก`, `ING_0426 มะปี๊ด`;
    and `ING_0125 มะขามเปียก`, filed as `spice`.
  - *Salty or umami agents filed elsewhere:* `ING_0041 กะปิ`, `ING_0095 น้ำปลาร้า`,
    `ING_0406 น้ำปู` (`protein_fish`), `ING_0191 เต้าเจี้ยว` (`protein_other`).
    `ING_0228 ปลาร้า` and `ING_0413 ปลาเค็ม` are adjusters in some dishes and bulk in
    others.
  - *Table condiments filed as `spice`:* `ING_0135 ซอสพริก`.
- **The overlap this shows.** Read literally, the rule covers most of `sweetener` and
  `acid`. HD-27 kept `acid` separate because sour separates regions (rejected option C).
  Whether the rule yields to `acid` and `sweetener`, or absorbs them, is open.

**Seasoning review — DECIDED 2026-11-06** (researcher adopted the recommendation of Claude,
the claude.ai chat assistant, not the Claude Code agent). The list above is kept as
presented.
1. **The rule gives way to `acid` and `sweetener`.** Both stay their own categories. The
   amended rule text, which supersedes the one above: "`seasoning` = condiments and
   seasoning agents added mainly to adjust saltiness, umami, sweetness or sourness at the
   table or during cooking, not as a base or bulk ingredient of the dish, **excluding acids
   and sweeteners, which have their own categories (HD-27).**"
2. **Fermented pastes stay where they are, with `is_fermented` = true:** กะปิ, น้ำปลาร้า,
   ปลาร้า, ปลาเค็ม and น้ำปู stay `protein_fish`; เต้าเจี้ยว stays `protein_other`.
   *Reason (researcher's):* they are base ingredients in many regional dishes, not just
   adjusters.
   **Treated differently on purpose:** น้ำปลา (ING_0002) is `seasoning`; กะปิ (ING_0041) is
   `protein_fish`.
   *Change applied:* ปลาเค็ม (ING_0413) was `is_fermented` = false and is now true, per
   the instruction. The other five were already true.
   **Correction, 2026-11-06 (researcher):** the instruction was wrong for ปลาเค็ม. Salted
   fish is salted and dried, not fermented, so ING_0413 is reverted to `is_fermented` =
   false. It stays `protein_fish`. The other five keep `is_fermented` = true.
3. **Section A:**
   - กิมจิ → `vegetable` (+fermented), like ผักดอง.
   - มิโสะ → `protein_other` (+fermented).
   - โคชูจัง → `chilli`, with the curry pastes.
   - มัสตาร์ด → `spice`.
   - เหล้าจีน, ไวน์ขาว, เหล้ารัม, สาเก → `other` (`is_fermented` unchanged, true).
   - Kept `seasoning`: ผงดาชิ, ซุปก้อน, ซอสเทอริยากิ, น้ำสลัด, ตั้งฉ่าย, มิริน.
4. **Mis-files:** มะขามเปียก (ING_0125) `spice` → `acid`; ซอสพริก (ING_0135) `spice` →
   `seasoning`.

**Reasoning:** as given in 2 above; for 1, 3 and 4, [not stated beyond the decision itself;
to be added by the researcher if wanted].
**Applied [CC], 2026-11-06:**
- 11 rows of `canonical_ingredients.csv` changed: 10 categories and 1 `is_fermented`.
- Loaded with `make lexicon`; the database matches.
- Categories now: seasoning 31, other 15 of 492 (3.0%, under the 5% ceiling), acid 17,
  spice 29, chilli 19, vegetable 75, protein_other 43.
- `tests/test_lexicon.py` checks the ceiling and every placement above on the committed
  file.
- Mention coverage is unchanged (81.4%); categories do not affect mapping.
- Figure 6 regenerated; it plots ingredients, not categories, so it is unchanged in
  content.

**How it is enforced.** Migration 029 replaces 023's CHECK with the same list plus
`seasoning`; `src/clean/lexicon.py` `CATEGORIES` matches it (a test keeps them in step).

**Also built with it (tooling, not a category decision): `ingredient_exclusions.csv`.**
`alias, reason`. Strings the researcher lists as not flavour ingredients (water, ice,
equipment) map to nothing, may not also be aliases or splits, load into
`ingredient_exclusions` (migration 029), and are counted apart in `make lexicon`'s
coverage report: the mapped share is `mapped / (mentions − excluded)`, and both counts
are written so the unadjusted share can be recomputed. The worksheet accepts `exclude`
as a decision (`make lexicon-apply`). Which strings to exclude is the researcher's call.

---

## HD-28 — Progress visibility: `make status` and committed status snapshots
**Date presented:** 2026-09-28

**What was specified (researcher).** A single plain-text `make status` that reports
corpus counts, per-register province coverage, lexicon health, pipeline health, decision
dates and RQ1–5 input readiness. It must be read-only, fast, and survive an empty
database. Plus `make status-snapshot`, writing the same report to
`data/coverage/status_YYYY-MM-DD.md`, **committed**, so progress is visible in git
history and does not live only in a database on one laptop. Fieldwork-dependent inputs
(RQ3, RQ5, the domestic side of RQ1) report as `blocked-on-fieldwork`, not as failures.

**Rejected by the researcher's specification:**
  A. **A web UI / dashboard.** ("No web UI.") A terminal command is enough and costs
     nothing to keep running.
  B. **New dependencies.** ("No new dependencies.") Built on psycopg and the standard
     library only.
  C. **A snapshot that stays gitignored, or status that lives only in the database.**
     ("Committed, not gitignored.") Progress kept only on one laptop is invisible and
     lost with the laptop (the single point of failure already noted 2026-09-19).

**The conflict this raised, and how it was resolved.** `.gitignore` keeps all of
`data/coverage/` out of git, because coverage tables are DCP-derived and HD-3 holds that
source to reference-only, excluded from public release pending the permission reply. A
snapshot naming the provinces with zero official recipes is exactly such a table.

**Options presented:**
  1. **Commit, aggregates only.** The committed snapshot carries counts ("official: 73 of
     77") and omits per-province name lists; the terminal `make status` still names
     them. (consequence: progress in git history; no DCP-derived table published.)
  2. **Commit everything,** province names included. (consequence: amends the HD-3
     gitignore rule by judgment that aggregate coverage is not a protected table.)
  3. **Keep the snapshot local** until HD-3 closes. (consequence: defeats the purpose;
     progress stays on one laptop.)

**Recommendation given:** 1.

**Decision:** **Option 1 — commit aggregate-only snapshots.** Recorded from the
researcher's instruction in session, 2026-09-28; the specification and the choice are
theirs, the transcription is the agent's. `.gitignore` gains one exception,
`!data/coverage/status_*.md`; every other file in `data/coverage/` stays ignored.
**Reasoning:** (researcher's, from the specification.) Progress should be visible in git
history over time rather than living only in a database on one laptop. Aggregate-only
keeps that without publishing a DCP-derived coverage table while HD-3 is open.
**Date decided:** 2026-09-28

**How it is enforced.** `src/status.py` opens its connection with
`default_transaction_read_only=on`, so Postgres rejects any write. It never prints
exception text, and `render(public=True)`, the snapshot form, omits the name lists.
`tests/test_status.py` asserts each of these, and asserts that no personal data and no
connection string or password can reach the output.

---

## HD-29 — Second fieldwork province: Buri Ram replaces Surin
**Date presented:** 2026-09-28
**Supersedes:** Bible v4 §10 ("Nan and Surin … If only one trip happens, do Surin") and
every place CLAUDE.md repeated it. The Bible is the researcher's document; its §10 needs
the same amendment, which this entry does not make.

**The finding that prompted it.** RQ5 compares the official endangerment level against
what cooks say about the same dishes, and the state selected three dishes per province.
With Nan + Surin the official axis had **one** distinct value (four levels, all
`transmitted`), so Figure 5's agreement matrix could not exist. That is the open RQ5 gate
above. Measured 2026-09-28 from `recipes.endangerment` (extractor readings, see caveat):

| Paired with Nan | Official levels in sample | Distinct values |
|---|---|---|
| Surin | 4: transmitted ×4 | 1 |
| **Buri Ram** | 3: transmitted ×2 (incl. Nan), near_lost ×1 | **2** |
| Si Sa Ket | 4: transmitted ×1 (Nan), near_lost ×3 | 2 |

Buri Ram's three dishes: จรั๊วะโดง (น้ำพริกกะทิ) `transmitted` (northeast_6_1.pdf),
ต้มไก่ดำยอดใบหม่อน no level (northeast_6_2.pdf), ยำลูกผึ้ง `near_lost` (northeast_6_3.pdf).
Nan's: แกงส้มเมืองปลาคังใส่ตูน `transmitted` (north_6_1.pdf), two with no level.

**Options presented:**
  A. **Keep Surin.** (consequence: RQ5 stays blocked on one official value.)
  B. **Buri Ram.** (consequence: two distinct values, three levels. Buri Ram's own dishes
     carry both values, so a single trip still yields a two-row matrix. Lower Isaan,
     peripheral, Cambodian border, so the Bible's reason for the pairing ("one Northern,
     one lower-Isaan; both peripheral") still holds geographically.)
  C. **Si Sa Ket.** (consequence: two distinct values, four levels, but all three of its
     own dishes are `near_lost`, so the second value depends on the Nan trip happening.)

**Corrections made in session before the decision.** The agent first presented only
Surin and Buri Ram, omitting Si Sa Ket although it had queried it. It also said that
HD-1 places Buri Ram and Surin in the same dialect group; HD-1 is open, its column holds
an unreviewed proposal that must not be cited, and it names "Surin / Si Sa Ket / Buri Ram"
among the most contested calls. Both were corrected and the researcher re-confirmed.

**Recommendation given:** none between B and C. Both fix RQ5's official axis. B is
robust to losing the Nan trip, and C has one more official level.

**Decision:** **B — Buri Ram replaces Surin as the second fieldwork province.** If only
one trip happens, it is Buri Ram. Decided by the researcher in session, 2026-09-28, and
re-confirmed after the corrections above; the transcription is the agent's.
**Reasoning:**            ← researcher
**Date decided:** 2026-09-28

**What this does and does not settle.**
- **The RQ5 gate above stays open.** This decision is that gate's option B in its
  "replaces one of the two already planned" form, but the gate's Decision field is the
  researcher's to fill, not inferred from this one.
- **The levels are unverified.** As the RQ5 gate's own scope note says, these are what the
  extractor read from ticked boxes. Checking northeast_6_1, northeast_6_3 and north_6_1
  by eye against the PDFs is a ten-minute job, and should happen before booking.
- **HD-1 (dialect groups) is unaffected and still open.** Buri Ram's Northern Khmer/Kui
  presence is one of the calls it has to make.
- **Informant IDs.** Migration 008's comment example `INT_SRN_001` assumed Surin. Applied
  migrations are append-only, so the comment stays. The Buri Ram ID prefix is settled
  when the fieldwork loader is built.

---

## HD-30 — How fieldwork interviews enter the database
**Date presented:** 2026-09-29

**The finding.** The fieldwork tables (migration 008) predate Bible v4. v4 asks two things
of an interview that 008 has no columns for: RQ5 needs the cook's own view of whether
each official dish is disappearing, and RQ3 and RQ5 both compare cooks against the
official dishes "on the same dishes", which needs a link from a cook's dish to an
official one. The archived v2 loader spec
(`docs/archive/FlavorMap_Prompts_Phase2-5_Full.md`, P2.3) already fixes the rest: one
file per interview, and each dish becomes a `domestic` recipe attributed at tier 1 to
the interview's province.

**1. Linking a cook's dish to an official dish.**
  A. **The researcher enters it by hand:** an optional `official_recipe_id` per dish,
     blank meaning "no official counterpart". The loader never guesses.
  B. **Automatic Thai-name matching.** (consequence: a matching rule becomes part of
     RQ3's dish-level overlap result without being decided.)
  **Decision: A.**

**2. The cook's view of endangerment (RQ5).**
  A. **Verbatim plus a coded level:** the cook's answer word for word, and a level on the
     state's own scale (`lost` / `near_lost` / `transmitted`). The level stays empty until
     the researcher codes it under HD-11; the loader never infers one from the words.
  B. **Coded level only.** (consequence: the words are lost, and the coding cannot be
     checked by a reviewer.)
  C. **Verbatim only.** (consequence: Figure 5 needs a separate coding step later.)
  **Decision: A.**

**3. Where interview files live.**
  A. **Gitignored, local only** (`data/interviews/`; only the blank template is tracked).
     Province + district + age bracket + role can identify someone in a small village,
     and HD-20 says nothing identifying goes public before the final release review.
  B. **Committed.** (consequence: published immediately, before any release review; not
     reversible.)
  **Decision: A.** Accepted cost: like the database, the files live only on this laptop,
  which the 2026-09-19 backup note says to revisit before fieldwork data arrives.

**Recommendation given:** A for all three.

**Decision:** **1A, 2A, 3A.** Decided by the researcher in session, 2026-09-29; the
transcription is the agent's.
**Reasoning:**            ← researcher
**Date decided:** 2026-09-29

**Machinery defaults taken without a gate** (mechanical, and consistent with the ethics
rules already in force):
- **Consent is enforced.** An interview with `consent_form` not explicitly true, or a
  consent date after the interview, is refused.
- **Informant IDs** follow the archived pattern `INT_{PROVINCE}_{NNN}`: `INT_NAN_…` and
  `INT_BRM_…`, one per HD-29 fieldwork province. An ID whose prefix disagrees with its
  province is refused.
- **Ingredients are stored as recorded**, in `raw_recipes.parsed_json`, as the other
  sources do. They reach `recipe_ingredients` through the same canonicalisation
  (HD-6), never through a separate path.
- **No personal data, refused, not redacted.** This uses the same check as the lexicon and
  the cook-along logs, plus refusal of name- and contact-shaped keys and of free text over
  500 characters (the archived spec's limits).
- **Photos are out of scope.** Vision is out of scope (CLAUDE.md §14), and no question
  needs them.

---

## HD-31 — Off-laptop backup of interview files and the database
**Date presented:** 2026-09-29
**Revisits:** the 2026-09-19 note ("Backups stay on this Mac only … Revisit before
fieldwork data arrives"). Interview files (HD-30) are gitignored, and once loaded the
database holds them too, so neither has any copy off this laptop.

**Found in session:** no off-laptop destination exists yet (no external drive mounted,
no iCloud Drive or Google Drive folder). `gpg` is installed via Homebrew.

**1. Destination.**
  A. **A path given each run** (`make backup TO=…`), refused if it is on the same disk
     as the repo. (consequence: works with any drive or synced folder; a "backup" can
     never silently sit on the laptop it protects.)
  B. **A fixed drive** configured once. (consequence: simpler; fails whenever that drive
     is absent.)
  **Decision: A.**

**2. Encryption.**
  A. **gpg symmetric AES-256**, passphrase typed by the researcher at the prompt, never
     passed through the agent or stored in a file. (consequence: a lost drive exposes
     nothing; a lost passphrase makes the backup unrecoverable.)
  B. **None.** (consequence: anyone finding the drive reads the interview notes, which the
     consent form is unlikely to cover.)
  **Decision: A.**

**3. Scope.**
  A. **Interview files plus the newest database dump**, in one archive.
  B. **Interview files only.** (consequence: the database stays on this laptop only.)
  **Decision: A.**

**Recommendation given:** A for all three.

**Decision:** **1A, 2A, 3A.** Decided by the researcher in session, 2026-09-29; the
transcription is the agent's.
**Reasoning:**            ← researcher
**Date decided:** 2026-09-29


**Amendment, 2026-09-29 (researcher's decision, in session).** As first built, the
same-disk refusal also refused cloud-sync folders, which live on this disk. That
contradicted option 1A, which the agent had described as working with "any drive or
synced folder". The agent flagged the mismatch after telling the researcher a synced
folder would work. Options: (a) accept recognised cloud-sync folders; (b) external
drives only, correcting this entry. **Decision: (a).** Recognised locations are iCloud
Drive (`~/Library/Mobile Documents/com~apple~CloudDocs`) and folders inside
`~/Library/CloudStorage/<provider>/` (current Google Drive, OneDrive, Dropbox). Paths
are resolved first, so a symlink cannot disguise a local folder, and every other
same-disk folder is still refused (`src/backup_paths.py`). A backup written to a synced
folder reminds the researcher that it is off the laptop only once uploaded.
---

## HD-32 — Fieldwork provinces: Nakhon Ratchasima and Buri Ram
**Date decided:** 2026-09-29
**Supersedes:** Bible v4 §10 (Nan + Surin) and HD-29 (Nan + Buri Ram, 2026-09-28). Buri
Ram stays; Nakhon Ratchasima replaces Nan. The Bible's §10 needs the researcher's own
amendment.

**Decision:** **Nakhon Ratchasima and Buri Ram.** Specified by the researcher, 2026-09-29.
**Reasoning (researcher's):** centre versus periphery within one region, across a dialect
boundary (Khorat Thai in Nakhon Ratchasima, Northern Khmer in Buri Ram), plus access.
**Alternative rejected (researcher's):** Nan + Surin, the Bible's pairing, which gave a
North/Isaan contrast but far worse access. (HD-29's Nan + Buri Ram, the plan in force on
2026-09-28, is superseded by this entry.)

**Citation note (agent, agreed in session).** The request cited "migration 013" for the
dialect boundary. Migration 013 only defines the six dialect labels and names neither
Khorat Thai nor Northern Khmer. The only per-province labels are HD-1's unreviewed
proposal (Nakhon Ratchasima `Transitional`, Buri Ram `Isaan_Lao`), which HD-1 says must
not be cited until decided. The rationale is therefore recorded in the researcher's words,
with no citation, to be tied to HD-1 once HD-1 is decided.

**Consequences, measured 2026-09-29** (`scripts/verify_checkboxes.py`, extractor
readings, **not yet checked by eye**):
- **RQ5's official sample** is six documents, but only five are in the corpus.
  `northeast_5_3.pdf` (ตำส่มโคราช, Nakhon Ratchasima) parsed with an empty province
  field, so the loader skipped it. Its district reads เมืองนครราชสีมา.
- Nakhon Ratchasima `northeast_5_1` and `northeast_5_2`: every box glyph is empty
  (U+F0A8), so the endangerment level is unknown from the text layer.
- `northeast_5_3` draws its boxes with a different glyph (U+F052), and **two mutually
  exclusive endangerment options** (`near_lost` and `transmitted`) both read as ticked.
  The parser returned the first, `near_lost`.
- Buri Ram: `northeast_6_1` `transmitted`, `northeast_6_3` `near_lost` (U+F0FE glyphs),
  `northeast_6_2` none. `northeast_6_2`'s stored occasion `อื่นๆ` comes from a ticked
  box in the §3 endangerment list (page 3), not from the occasion question on page 1.
- So the official axis still has two distinct values, **both from Buri Ram**. The RQ5
  gate's option B still holds on these readings; none has been confirmed by eye.
- **The domestic register is now two adjacent Isaan provinces:** limitation L19.
- **Informant IDs:** `INT_NMA_nnn` for Nakhon Ratchasima (NMA is the province's common
  abbreviation) and `INT_BRM_nnn` for Buri Ram.
- **HD-1 remains open**, and both provinces are among its contested calls.

---

## HD-33 — Which raw ingredient strings the worklist shows side by side
**Date decided:** 2026-09-29
**Scope.** Display only. The lexicon worklist lists, for each unmapped raw string, other
raw strings similar enough that obvious variants of one ingredient are seen together.
This never maps, merges or suggests anything. Under the researcher's hard boundary of
2026-09-29, no canonical form, gloss or category is ever generated.

**Options presented:**
  A. **difflib ratio ≥ 0.8, adjustable** with `--threshold`. The metric already in
     `src/clean/dedupe.py`, at the 0.8 figure §7.2 already names.
  B. **Ratio ≥ 0.7, adjustable.** (consequence: more neighbours per string, more noise.)
  C. **Substring containment.** (consequence: simple; misses spelling variants.)

**Recommendation given:** A.
**Decision:** **A.** Chosen by the researcher in session, 2026-09-29.
**Reasoning:**            ← researcher
**Date decided:** 2026-09-29

**Known effect, measured 2026-09-29.** Commercial (kapook) lines carry quantities and
preparation words ("หอมแดง 3 หัว", "กุ้งสด ปอกเปลือก…"); official (DCP) strings are bare
names. The ratio of a bare name to its longer line often falls below 0.8
("หอมแดง" vs "หอมแดง 3 หัว" is 0.67), so those pairs will not be shown together at the
chosen setting. Stripping quantities and preparation verbs is the §7.2 cleaning step,
which is not built and involves its own judgement calls.

---

## HD-34 — May the §1.3 address province stand in for a blank §1.1 province?
**Date presented:** 2026-10-06 · **Status:** OPEN
**Arises from:** T0.3 (docs/timeline.md). 11 DCP documents have no province in §1.1, the
dish's own field. Their only written province is §1.3, the **submitter's address**.
Listed in `docs/source_audit.md` ("Pending a decision").

**Correction recorded.** On 2026-10-06 the agent first described these 11 as having
"the right province written in the text", fixable by "reading what's actually written,
no inference". That was wrong: what is written is the submitter's address, so using it
is an attribution choice (rule 2, HD-7), not a parsing fix.

**Evidence (measured 2026-10-06):**
- Across the 201 documents loaded through §1.1, the §1.3 address province **agrees with
  §1.1 in 192 of 192** cases where both exist (9 have no address province).
- **But Suphan Buri's three forms** (`central_15_1..3`), whose §1.1 is blank, carry a
  **Chiang Rai** address. Where §1.1 is missing, the address is not guaranteed to be the
  dish's province.
- `north_10_3` has no province anywhere (its address จังหวัด is blank too).
- The source's URL index is ruled out: `scripts/fetch_dcp_food.py` documents it as "a
  discovery convenience and nothing more".

**What depends on it:** Nakhon Phanom (its whole group: `northeast_4_1..3`), Nakhon
Ratchasima's third dish (`northeast_5_3`, a fieldwork province), and 6 more provinces'
third dishes. Accepting it would take official coverage from 74 to 75 provinces and
recipes from 203 to 213 (`north_10_3` stays out either way).

**Options:**
  A. **Accept the address, at reduced confidence.** Tier 4 or a new method_note
     "§1.3 submitter address", confidence `medium`. They enter `v_recipes_clean` (high and
     medium) but stay distinguishable and are dropped in a sensitivity run.
  B. **Accept the address at full confidence**, on the 192/192 agreement. (consequence:
     indistinguishable from §1.1-attributed rows; the Suphan Buri counterexample argues
     against it.)
  C. **Do not use it.** The 11 stay out, listed in `docs/source_audit.md`. (consequence:
     Nakhon Phanom stays uncovered; the Korat fieldwork dish stays out of RQ5's sample.)
  D. **Accept only where the address is corroborated** by the dish's own text, e.g. the
     form's description naming the same province. (consequence: more defensible than A
     and narrower; the agent would measure how many of the 10 qualify.)

**Recommendation:** none. This is an attribution rule, and it will appear in the paper.
**Decision:**
**Reasoning:**
**Date decided:**

---

## HD-35 — Nakhon Nayok's image-scan forms: hand transcription, flagged `manual`
**Date presented:** 2026-10-06 · **Status:** OPEN (researcher's choice recorded, to be marked DECIDED)
**Arises from:** T0.3. `east_5_1..3.pdf` (Nakhon Nayok, the whole province) have no text
layer.

**Options considered:**
  A. **OCR.** (consequence: a new tool and dependency, and a new error source on Thai
     forms, which would need its own evaluation.)
  B. **Hand transcription by the researcher**, flagged as manual.
  C. **Exclude**, listed in `docs/source_audit.md`. (consequence: Nakhon Nayok stays
     uncovered.)

**Choice (researcher, in session, 2026-10-06):** **B. No OCR.** The researcher
transcribes the forms by hand. The template carries the parser's fields (dish name,
district, category, endangerment, occasion, ingredients with quantities and ที่มา) and
**no fields for informant name, address or phone**. An `extraction_method` column
(`parsed` / `manual`) flags manual records, with a loader and tests.

**As built (2026-10-06), for confirmation:**
- Migration 025: `recipes.extraction_method` (`parsed` | `manual`), NOT NULL, no default.
  All existing rows were backfilled `parsed` (all are from dcp_food or kapook_cooking).
- `data/dcp_manual/_template.toml`, `src/ingest/dcp_manual.py`,
  `scripts/load_dcp_manual.py`, `make dcp-manual`, `tests/test_dcp_manual.py` (46 tests).
- `data/dcp_manual/` is **gitignored** apart from the template: transcriptions are DCP
  content, which HD-3 keeps out of the public repo.
- `province_th` is §1.1 as written. A blank §1.1 means the form does not load: the
  address is never used, pending HD-34.
- `acquisition_mode` is **not** derived from ที่มา for manual records (HD-15 is open);
  ที่มา is kept verbatim.
- **To confirm:** interview-derived recipes are also written `extraction_method='manual'`,
  since they are hand-entered. If "manual" should mean only hand-transcribed DCP forms,
  interviews need a third value (a new migration).

**Decision:**
**Reasoning:**
**Date decided:**

---

## HD-36 — Merge the DCP §4 table fix `b55d02b` (T0.1)
**Date presented:** 2026-10-06 · **Status:** OPEN (researcher's choice recorded, to be marked DECIDED)
**Arises from:** T0.1, and the October audit's finding that live data came from unmerged code.

**Evidence presented:** one commit, 2 files (+96 / −6). The last ingredient row of 13
documents had absorbed the checkbox options below the §4 table (section bleed 10 → 0
strings); all 1,132 ingredient rows survive. It merges with no conflicts. The full suite
on the merged tree: 418 passed, 1 skipped, 1 xfailed; ruff and mypy clean.

**Options:** A. merge; B. reject, and re-ingest from `main` so the database stops
reflecting it.

**Choice (researcher, in session, 2026-10-06):** **A, merge.** Done as `597512c`; the worktree
and branch were deleted, the DCP corpus was re-ingested from `main` (bleed 0), and a
dump was taken (`flavormap_20261006_203939`).

**Decision:**
**Reasoning:**
**Date decided:**

---

## HD-register-EN — Are English-language recipe sites part of the commercial register?
**Date presented:** 2026-10-06 · **Status:** OPEN
**Arises from:** the researcher's request to audit `hotthaikitchen`, `shesimmers` and
`thaifoodmaster`, with the instruction not to assign a register. No row from these
sources reaches `recipes` until this is decided (`docs/scraping_rules.md` rule 6).

**Why it matters.** The register is RQ1's analytical axis (official / commercial /
domestic), and `recipes.register` has a CHECK allowing exactly those three values
(migration 015). These three sites are English-language, written largely for readers
outside Thailand, by authors (two of them chefs with Thai cookbooks) addressing a
different audience from Thai-language sites such as kapook.

**Evidence from the stage-A audits (2026-10-06,** `data/coverage/<source>_audit.md`**,
local):**
- `hotthaikitchen`: robots.txt allows the root. No terms page located; the footer has
  only a copyright line. Sitemap probe: 42 category pages, including
  `/category/all-recipes/northern-thai/`, so one regional category exists.
- `shesimmers`: robots.txt allows the root. No terms page located; the site states that
  no part of the content, recipes included, may be reproduced without written
  permission. Part of the site is now premium newsletter content. Region-like
  categories: Bangkok only.
- `thaifoodmaster`: robots.txt allows the root, but **every other request returned
  HTTP 403** to our identified User-Agent (terms, copyright policy, sitemaps). Parts of
  the site are behind a login. Under rule 1, a block is not worked around.

**Options:**
  A. **Part of the commercial register.** (consequence: no schema change. Mixes
     Thai-language and English-language publishing in one register; any figure would
     need a language indicator, as §3.2 already requires for source type.)
  B. **A separate `international` register.** (consequence: a new migration widens the
     CHECK; RQ1 becomes a four-register comparison, or English sites are reported
     alongside it. Keeps "who publishes for whom" visible as its own axis.)
  C. **Commercial, with a language/audience indicator carried everywhere** (a
     `source_language` or `audience` field, never pooled without it). (consequence:
     the three-register design stays; the distinction is analysable when wanted.)
  D. **Out of scope:** English-language sources are not collected. (consequence: no
     schema work and no English-to-lexicon mapping; the commercial register stays
     Thai-language only.)

**What any option except D costs.** English ingredient lines ("2 tbsp fish sauce") have
to map onto a Thai-headword lexicon. That means English variants for every canonical
entry, part of HD-6's authoring load, and the English glosses already required for
release.

**Recommendation:** none. The register definition is a methods decision the paper defends.
**Decision:**
**Reasoning:**
**Date decided:**

---

## HD-register-MC — Are the provincial culture offices part of the official register?
**Date presented:** 2026-10-07 · **Status:** DECIDED via HD-39 (2026-11-06): option B
**Arises from:** the retroactive stage-A audit of `m_culture` (commit `7eb9687`). Data
from the 76 provincial culture-office sites (`<province>.m-culture.go.th`) was collected
in a separate session outside `docs/scraping_rules.md` and now sits, unloaded, in
`data/raw/m_culture/` (local, gitignored). No row from it reaches `recipes` until this is
decided (rule 6), and none is collected or loaded at all until the `m_culture` row in
`ETHICS.md` says `go`. **That ethics decision comes first**: a `no-go` makes this entry
moot.

**Why it matters.** The official register today is the DCP corpus (`dcp_food`): 203
recipes across 74 provinces, from the Department of Cultural Promotion's selection of
**3 dishes per province**. RQ3 is defined against exactly that ("the state selected 3
dishes per province"), and RQ1's official vertex is built from it. The provincial culture
offices are also the state (the Office of the Permanent Secretary, Ministry of Culture,
the same ministry as DCP), but they publish **far more per province**, chosen by each
office rather than by one national selection. Admitting them changes what "the official
record" means.

**What the collection contains.** These figures come from the collecting session's own
`provincial_culture_sites.csv` and `dishes.csv`, and have **not** been verified here:
- 74 offices with food pages found; 2 with no food pages; Bangkok has no office.
- 2,584 dish rows, 2,318 marked usable, 240 flagged as duplicates, 30 flagged as non-food.
- Per office: minimum 2, median 27, maximum 215 (Si Sa Ket). The spread is set by how
  much each office chose to publish.
- Content: 1,590 rows have page text, but only **528 have ingredient lines**. 644 are
  image-only, and 50 are title-only.
- 830 rows name a district.
- **Personal data is present**: contributor names in dish names, and contact details in
  ingredient lines and PDF text. Any loader must redact at parse time, behind a passing
  PDPA test.

**Options:**
  A. **Official register, pooled with DCP.** (consequence: no schema change; the official
     vertex grows from about 3 dishes per province to dozens. RQ3's "the state selected 3"
     framing no longer describes the register, and per-province weight follows each
     office's publishing volume.)
  B. **Official register, carried with a source indicator and never pooled without it**
     (`source_id` distinguishes the national DCP selection from office listings, as §3.2
     already requires for source type). (consequence: the three-register design stays;
     RQ1 and RQ3 can be run on DCP alone, on offices alone, or both, and the difference is
     itself reportable.)
  C. **A separate register** (e.g. `official_local`), with a migration widening the
     `recipes.register` CHECK. (consequence: RQ1 becomes a four-way comparison, or the
     offices are reported alongside the triangle. Keeps "national selection versus local
     office" as its own axis.)
  D. **Not a register: evidence only.** Used as a coverage corpus or as RQ3 evidence (what
     the wider state record holds beyond the national three), like kapook under HD-3
     option A. (consequence: RQ1's official vertex stays DCP-only; no rows enter
     `recipes` under a register.)
  E. **Out of scope.** Not used. (consequence: no parser, no PDPA work on this collection.)

**What any option except E costs.** A parser for three content types (page text, PDF
text, image-only), with redaction at parse time and its own PDPA test. Only about a fifth
of rows have ingredient lines, so dish-level use (RQ3, RQ5) is far cheaper than
ingredient-level use (RQ1, RQ2).

**Recommendation:** none. What counts as "the official record" is a methods decision the
paper defends.
**Decision:**
**Reasoning:**
**Date decided:**

---

## HD-37 (HD-Kapook) — What unit, if any, can the commercial register be labelled at?
**Date presented:** 2026-10-12 · **Status:** DECIDED 2026-11-06
**Arises from:** TIMELINE T1.14, written up as T1.19 (preliminary RQ1) needs it. No
commercial recipe has a province or region label today (`province_attribution` holds the
203 official rows only), so the commercial side of RQ1 has nothing to compare.
`src/analyze/rq1_registers.py` takes the unit as a required input and has no default.

**Evidence** (T1.13, `docs/labelled_fraction.md`, "Label yield on the loaded commercial
register"). On title and category, across the 1,360 loaded kapook recipes:
- **Province names:** 3 genuine claims (0.2%) in 2 provinces under the strict rule. The
  looser rule adds only homographs; the marker-only rule finds none.
- **Official dish-name match:** 9 substring hits, none a genuine province claim (7 come
  from one dish name that is also slang for "to eat"). No exact matches.
- **Region claims:** 22 recipes with compound terms only (อีสาน, ภาคใต้ and so on), 24 if
  bare เหนือ/ใต้ count. North 5, Northeast 9, South 8–10, **Central 0**.
- **Body text** (the August measurement): 1.3% of pages with a province claim confirmed by
  hand, and 6.2% with a region term. Admitting body text is a larger pool, at the cost of
  reading claims that are often incidental.

**Options:**
  A. **Province labels**, from the strict rule on title and category. (consequence: about
     3 commercial recipes, so RQ1 has a commercial vertex in 2 provinces at most.)
  B. **Region labels** from compound region terms, with official recipes rolled up to
     `region4`. (consequence: RQ1 becomes a region-level comparison with about 22
     commercial recipes, and Central has none.)
  C. **Both**, each at its own confidence, with the analysis run at region level and
     province rows shown where they exist.
  D. **Admit body text** to A, B or C. (consequence: a larger pool, about 1.3% for
     provinces and 6.2% for regions, but each claim needs reading, as the August hand
     audit did.)
  E. **No labels.** The commercial register stays a coverage corpus, and RQ1's commercial
     vertex rests on another source. (consequence: depends on HD-sources and the
     pending source audits.)

**Evidence added 2026-11-06: how many units reach n ≥ 5 commercial recipes under each
option.** Counts only. The official register is complete by design (HD-23) and is not
counted here. Sources: Kapook from `data/coverage/kapook_label_yield.csv`
(`scripts/measure_kapook_labels.py`, 1,360 loaded recipes); Kapook body text from the
August hand audit `docs/kapook_province_hits_audit.csv` and `docs/labelled_fraction.md`
(2,521 **pages**, not loaded recipes); MThai from `make parse-mthai` (200 posts, not
loaded, so it counts only if HD-40 admits it).

| Option | Unit | Kapook only | Kapook + MThai |
|---|---|---|---|
| A. Province, strict rule on title/category | province | **0** of 77 (Nakhon Ratchasima 2, TH-73 1) | **1** (Chai Nat 15, all from the MThai tag `อาหารจังหวัดชัยนาท`) |
| B. Region, compound terms | region | **3** of 4 (Northeast 9, South 8, North 5; Central 0) | **3** of 4 (Northeast 14, South 11, North 9; Central 1) |
| B, with bare เหนือ/ใต้ | region | 3 of 4 (South 10) | 3 of 4 |
| C. Both | region / province | 3 of 4 regions; 0 provinces | 3 of 4 regions; 1 province |
| D. Body text, provinces, hand-audited `dish` verdicts | province | **2** (Nakhon Ratchasima 9, Sukhothai 5; next Chiang Mai, Phuket, Chiang Rai 3 each) | adds MThai's Chai Nat → 3 |
| D. Body text, regions, unaudited compound terms | region | **4** of 4 (Northeast 74, South 53, North 38, Central 15 pages) | 4 of 4 |
| D. Body-text `dish` verdicts rolled up to region | region | **4** of 4 (North 11, Northeast 10, Central 7, South 5) | 4 of 4 |
| E. No labels | — | 0 | 0 |

Notes:
- Kapook + MThai under B adds MThai's single-region claims in title or tags (Kapook's
  `b_compound` rule): Northeast 5, North 4, South 3, Central 1. MThai's 15 Chai Nat posts
  are Central under `region4` but use no region term, so they count under A, not B.
- Row D counts pages. A page can hold several recipes (HD-22), so the recipe counts may
  differ. 137 of the 157 region-term pages have not been read by hand.
- Under C, region-level analysis has the same counts as B.

**Also open under T1.14:** HD-sources, whether the commercial register stays
single-source this cycle. It is not written up here.

**Recommendation:** none. What counts as a province claim is an attribution rule the
paper defends.
**Decision:** **C + D.** Both units, each at its own confidence: analysis at region
level, with province rows shown where they exist. **Body text is admitted** (D), and every
body-text claim is read by hand before it counts, as the August audit did. Rejected: A
(province only), B (region only without province rows) and E (no labels).
**Reasoning (researcher's, edited from a Claude draft):** Province labels give almost no units, so the analysis runs at region level, but province labels are kept for future sources. Body text adds Central; it is marked medium confidence so it can be dropped in a robustness check.
**Date decided:** 2026-11-06, by the researcher in session

**Confidence per rule (researcher, in session, 2026-11-06):** province named in a title,
category or tag (strict rule) → tier 1, **high**; compound region term in a title,
category or tag → tier 2, **high**; province or region claim in body text confirmed by
hand → **medium**. Unread body-text claims are never written. Rejected: all high; body
text low; region terms medium.
**Reasoning (researcher's, edited from a Claude draft):** Titles and categories are deliberate claims by the site; body
mentions are often incidental, so they rank lower.

**Before body-text labels can be written:** (1) [decided above]; (2) the 137 body-text region pages not yet read must be read by hand; (3) the
August audit counted pages, so its confirmed claims must be mapped to loaded recipe units
(HD-22) [CC]. `province_attribution` already holds `region` at tier 2; no migration is
needed.

**Reading sheet for (2), built 2026-11-06 [CC]:** `data/interim/hd37d_body_text_reading.csv`
(gitignored: it quotes Kapook text).
- **Contents:** the 137 Kapook pages whose article body carries exactly one region term
  (Northeast 64, South 42, North 27, Central 4). Columns: page id, title, region, the term,
  the line it appears in, other occurrences, the loaded recipe ids, and
  `genuine_dish_claim` for the researcher.
- **Pages without loaded recipes:** 88 of the 137 have none (only 1,360 of 2,521 pages are
  loaded). A claim confirmed on such a page labels nothing until its recipes are loaded.

**Read 2026-11-06 (bulk confirmation; see HD-6's provenance notes):** all 137 pages
recorded as genuine dish claims.
- **Labels written** by `scripts/apply_body_text_labels.py` (`make labels-body`) as
  HD-37 rule 3: tier 2, `medium`, region only, `method_note` "HD-37 body …".
- **Counts:** the 137 pages hold 49 loaded recipes. 16 already had a title/category label,
  which wins, so **33** new labels were written: Northeast 17, South 8, North 5,
  Central 3.
- **Still open:** item (3), mapping the August province audit's confirmed claims to loaded
  recipes.

---

### HD-37 amendment — minimum commercial n per cell (2026-11-06)
**Decision (researcher, instructed in session, 2026-11-06):** apply n ≥ 5 commercial
recipes as the minimum per RQ1 cell. A cell below it is **marked "below minimum n", not
deleted**.
**Note on the record:** HD-37's entry used n ≥ 5 only as the threshold for its evidence
counts. It decided no minimum, and RQ_PLAYBOOK's step 1 ("below which a unit is dropped")
was never decided either. This instruction is the first decision on it, and it flags
rather than drops.
**Reasoning (researcher's, edited from a Claude draft):** "Below 5 recipes a region's
ingredient profile is driven by individual recipes, so those cells are kept for
transparency but not interpreted."
**Built [CC]:**
- `rq1_registers.COMMERCIAL_MIN_N = 5`.
- `run_rq1` writes `below_min_n`, prints "below minimum n", and records the rule in its
  `.json`.
- Flagged cells stay inside their Holm family. Whether they should leave it was not
  asked.
- Cells below the minimum at commit 8e4d49e: Kapook-only Central (4), MThai-only North
  (4), MThai-only South (3), under both weightings. No pooled cell.

**Where each region's commercial recipes come from** (the 83 in `v_recipes_clean`, from
`province_attribution` ⋈ `v_recipes_clean`, 2026-11-06):

| Region | Source | Label rule | Confidence | Province | n |
|---|---|---|---|---|---|
| Central | mthai_food | rule 1 (province in title/category/tag) | high | Chai Nat | 13 |
| Central | mthai_food | rule 2 (region term) | high | — | 1 |
| Central | kapook_cooking | rule 1 | high | Nakhon Pathom | 1 |
| Central | kapook_cooking | body text, read by hand | medium | — | 3 |
| North | kapook_cooking | rule 2 | high | — | 5 |
| North | kapook_cooking | body text | medium | — | 3 |
| North | mthai_food | rule 2 | high | — | 4 |
| Northeast | kapook_cooking | body text | medium | — | 17 |
| Northeast | kapook_cooking | rule 2 | high | — | 9 |
| Northeast | kapook_cooking | rule 1 | high | Nakhon Ratchasima | 2 |
| Northeast | mthai_food | rule 2 | high | — | 5 |
| Northeast | mthai_food | rule 1 | high | Nakhon Ratchasima | 2 |
| South | kapook_cooking | rule 2 | high | — | 8 |
| South | kapook_cooking | body text | medium | — | 7 |
| South | mthai_food | rule 2 | high | — | 3 |

- **Central: 13 of its 18 commercial recipes are the MThai Chai Nat posts.** All 13
  matched the tag `อาหารจังหวัดชัยนาท`. None has ชัยนาท in its title.
- The same 13 are 13 of MThai-only Central's 14.

**Sensitivity run, evidence only (researcher's request, 2026-11-06): the Chai Nat tag
excluded.**
- **What was excluded:** the 13 MThai recipes whose tags contain `อาหารจังหวัดชัยนาท`,
  listed in `data/interim/chainat_tag.txt` (gitignored). The file was built by the query
  written at its head.
- **The run:** `uv run python -m scripts.run_rq1 --exclude-recipes
  data/interim/chainat_tag.txt` → `rq1_registers_20261106_excl_chainat_tag.csv`, at
  d768723, 9,999/9,999, seed 42, TF-IDF.
- **Why other regions move too:** removing recipes changes the TF-IDF idf, the region
  shuffle and the random streams, so every row shifts slightly, not only Central's.

| Scope | Region | Run | n off / com | Distance | 95% CI (BC) | B p Holm | A p Holm | Flags |
|---|---|---|---|---|---|---|---|---|
| pooled | Central | original | 49 / 18 | 0.5678 | [0.4529, 0.5918] | 0.0021 | 0.4276 | |
| pooled | Central | excl. tag | 49 / 5 | 0.6537 | [0.4964, 0.7508] | 0.1930 | 1.0000 | |
| pooled | North | original | 33 / 12 | 0.6494 | [0.5406, 0.6490] | 0.0198 | 0.4276 | obs outside CI |
| pooled | North | excl. tag | 33 / 12 | 0.6464 | [0.5139, 0.6470] | 0.0412 | 0.4112 | |
| pooled | Northeast | original | 34 / 35 | 0.4298 | [0.2861, 0.4854] | 0.0004 | 1.0000 | |
| pooled | Northeast | excl. tag | 34 / 35 | 0.4286 | [0.3017, 0.4841] | 0.0004 | 1.0000 | |
| pooled | South | original | 28 / 18 | 0.4943 | [0.3925, 0.4832] | 0.0108 | 1.0000 | obs outside CI |
| pooled | South | excl. tag | 28 / 18 | 0.4974 | [0.4033, 0.4908] | 0.0096 | 1.0000 | obs outside CI |
| MThai | Central | original | 49 / 14 | 0.6005 | [0.4645, 0.6465] | 0.0068 | 0.4185 | |
| MThai | Central | excl. tag | 49 / 1 | 0.6840 | [0.6006, 0.7507] | 1.0000 | 1.0000 | below min n |
| MThai | North | original | 33 / 4 | 0.8134 | [0.6926, 0.8448] | 0.3465 | 0.4096 | below min n |
| MThai | North | excl. tag | 33 / 4 | 0.8133 | [0.7158, 0.8407] | 0.4336 | 0.0912 | below min n |
| MThai | Northeast | original | 34 / 7 | 0.5257 | [0.3466, 0.5680] | 0.4650 | 1.0000 | |
| MThai | Northeast | excl. tag | 34 / 7 | 0.5171 | [0.3857, 0.5569] | 0.6954 | 1.0000 | |
| MThai | South | original | 28 / 3 | 0.6430 | [0.4930, 0.6926] | 0.5478 | 1.0000 | below min n |
| MThai | South | excl. tag | 28 / 3 | 0.6395 | [0.4941, 0.6870] | 1.0000 | 1.0000 | below min n |

Kapook-only rows are in the CSV. The run is not reported in the paper unless the
researcher decides so; limitations L21 records the concentration.

## HD-38 — How a register's recipes become one ingredient vector (RQ1)
**Date presented:** 2026-10-12 · **Status:** DECIDED 2026-11-06
**Arises from:** T1.19. Bible v4 §6 specifies "cosine distance on normalised ingredient
vectors" but not how a set of recipes becomes one vector. The choice changes the
distances, so `src/analyze/rq1_registers.py` takes it as a required input with no default.

**Evidence added 2026-11-06:** the weighting does not change how many recipes a unit
has, so the n ≥ 5 counts in HD-37's table are the same under A, B and C here. The choice
changes the distances only, and no distances have been computed.

**Options:**
  A. **Prevalence**: the share of the unit's recipes that contain each ingredient.
     (consequence: every ingredient counts by how often it appears. Common ingredients,
     such as fish sauce and salt, dominate, so registers may look closer than they are.
     Under cosine this equals summing binary presence, since cosine ignores scale.)
  B. **TF-IDF**: prevalence times a smoothed inverse document frequency over all
     (register, unit) vectors together. (consequence: ingredients common everywhere are
     down-weighted, so distances reflect what is distinctive. It is the weighting
     CLAUDE.md §6 already uses for Figure 6, the heatmap. The result depends on which
     units are in the comparison.)
  C. **Raw counts**: the number of times each ingredient appears. (consequence: under
     cosine this differs from A only when a recipe lists an ingredient twice. Not
     implemented.)

Both A and B are implemented; whichever is chosen is passed in. A short sensitivity
note (running both) is cheap if wanted.

**Recommendation:** none. The weighting is a measurement decision the paper defends.
**Decision:** **A and B both, B (TF-IDF) primary.** TF-IDF distances are the headline
result (table and Figure 1); prevalence distances are reported beside them as the
sensitivity check. Rejected: C (raw counts), and either weighting alone.
**Reasoning (researcher's, edited from a Claude draft):** TF-IDF keeps RQ1 consistent with Figure 6 and stops staples like fish sauce from hiding differences; prevalence is reported as the sensitivity check.
**Date decided:** 2026-11-06, by the researcher in session
**Implemented:** `src/analyze/rq1_registers.py` `PRIMARY_WEIGHTING = "tfidf"`,
`SENSITIVITY_WEIGHTING = "prevalence"` (and `ANALYSIS_UNIT = "region"` from HD-37 C);
`notebooks/01_rq1_prelim.ipynb` reads them.

---

## HD-39 (HD-register) — What are the TAT and Ministry of Culture collections?
**Date presented:** 2026-10-12 · **Status:** DECIDED 2026-11-06
**Arises from:** TIMELINE v3 T1.13c. Due 22 Oct. Neither source is loaded until this and
its `ETHICS.md` row are decided. This entry adds TAT and the T1.13a evidence to
**HD-register-MC**, which asked the same question for m-culture alone; deciding here
settles both.

**Evidence** (T1.13a, `data/coverage/sources_20261012.md`; T1.13b, `docs/source_audit.md`):
- **`tat_food`:** 718 rows, each a dish × venue × article, from 74 TAT articles dated
  2019-10-08 to 2026-08-14. 471 rows (66%) carry some ingredient text; the rest name a dish
  and a venue. The province is the one the article is about, assigned by the collecting
  session. TAT has no per-province "must-eat" list (the collector's README). No
  robots.txt on any TAT host. The terms read address operators only.
- **`m_culture`:** 2,584 dish pages from 76 provincial culture offices. **565 (22%) carry
  ingredient text**; the rest are a dish name, an image or a PDF. 240 rows were flagged as
  duplicates by the collector. The province is the publishing office's. Personal data
  appears in the export and heavily in the raw page and PDF text. The site policy was not
  located.
- **The official register today:** 203 DCP recipes, the national selection of 3 dishes per
  province. RQ3 is defined against that selection.

**Options** (TIMELINE v3 §6.3 and HD-register-MC):
  A. **Merge into official.** (consequence: breaks the balanced 3 × 77 design; the
     official vertex is weighted by how much each office or article published.)
  B. **A separate state-promotional register**, kept apart from DCP. (consequence: a
     migration widens the `register` CHECK. It supports an RQ3 question: which dishes
     appear on other state lists?)
  C. **Reference only:** dish-name matching and province hints, never recipes.
     (consequence: no rows in `recipes`. TIMELINE §13 names this the response if these
     turn out to be dish lists, which T1.13a found for 34% of TAT rows and 78% of
     m-culture rows.)
  D. **Different answers per source** (e.g. TAT C, m-culture B).

**Recommendation:** none.
**Decision:** **B, a separate state-promotional register** for both `tat_food` and
`m_culture`, kept apart from the DCP official register. **Rows:** only rows with
ingredient text load as recipes (about 471 TAT, 565 m-culture, before dedup). Name-only
dishes go to a separate dish-name list (no `recipes` rows) for RQ3 and RQ5 matching.
Rejected: A (merge into official), C (reference only), D (different per source); for
rows, "ingredient rows only" and "all rows with empty lists".
**Reasoning (researcher's, edited from a Claude draft):** TAT and m-culture are a separate state-promotional register so the balanced 3 x 77 DCP design stays intact; only rows with ingredients become recipes, and name-only dishes are kept in a separate list for RQ3/RQ5 matching.
**Date decided:** 2026-11-06, by the researcher in session. This also settles
**HD-register-MC**.
**To build [CC]:** migration 028 widens the `register` CHECK (026 went to HD-43, 027 to the MThai source row); parsers for both sources with parse-time PDPA stripping and fixtures; the
dish-name list; `sources` rows. m-culture's 240 collector-flagged duplicates follow HD-41.

**Loader questions, asked and decided 2026-11-06** (researcher, in session; evidence from
`make parse-state` and the split measurement below):
1. **m-culture line splitting: skip m-culture's ingredient rows for now.** The 565 pages
   hold free text, not one ingredient per line. The options measured (same 565 recipes,
   212 PDPA redactions, 0 leaks under each, because redaction runs before splitting):
   - newline only: 7,250 lines, 5,713 distinct, 1.8% already in the lexicon;
   - also `,` `;`: 7,500 lines, 5,860 distinct, 3.0%;
   - also spaces: 23,747 lines, 8,210 distinct, 16.6%, median 27 lines per recipe.
   Rejected for now: all three splits. `MC_SPLIT` stays None, so no m-culture recipe
   loads; its name-only rows do.
   **Reasoning (researcher adopted the recommendation of Claude, the claude.ai chat
   assistant):** not needed for DH; defer the split rule until after 20 Nov rather than
   decide it under time pressure.
2. **TAT province attribution: high except restaurant guides.** Tier 1 for the province
   the article lists: `high` for campaign, signature-dish and dessert-guide rows (233),
   `medium` for restaurant-guide rows (238), so a robustness check can drop them.
   Rejected: all high, all medium, no attribution yet.
   **Reasoning (researcher adopted the recommendation of Claude, the claude.ai chat
   assistant):** campaign and signature-dish pages claim a province's dish (origin, like
   DCP); restaurant-guide pages only say where a dish is sold, so they are medium and can
   be dropped in a robustness check.

**Built and loaded [CC], 2026-11-06:**
- **Migration 032:**
  - `register` CHECK widened to `state_promotional`;
  - `sources` rows for `tat_food` and `m_culture` (`institutional`, audited 2026-10-12);
  - table `state_dish_names`.
- **Code:** `src/ingest/state_promotional.py` (parsers) and `scripts/parse_state_promo.py`
  (`make parse-state`, `make load-state`, `make dedup-state`).
- **Fields kept:**
  - TAT: dish names, ingredients, list kind, campaign, province, date and URL. Never
    read: venue and note.
  - m-culture: dish name, province, date, URL, ingredient text and the duplicate flag.
    Never read: page and PDF text, districts, office.
  - Every kept text is redacted. m-culture ingredient text is redacted whole, before
    any split; splitting first had hidden 67 of 212 hits.
- **URLs:** `redact` would blank every URL. A URL instead loses only the substrings
  `find_leaks` flags: one TAT slug names a road (ถนนสิโรรส), in 12 rows. The first load
  stored those 12 URLs unredacted, and the database PDPA scan failed. That load, never
  committed or dumped, was deleted in one transaction (471 raw/recipe/attribution rows,
  2,266 names) and reloaded; the scan now passes.
- **Loaded:**
  - **471 TAT recipes** (`state_promotional`), with 471 attributions (233 high, 238
    medium); 74 enter `v_recipes_clean` (3–25 mapped ingredients).
  - **2,266 dish names:** 247 TAT and 2,019 m-culture (46 m-culture name redactions).
  - 565 m-culture ingredient rows not loaded.
- **Kept out of RQ1 and Figure 6:** `rq1_registers.RQ1_REGISTERS`. A re-run of
  `make rq1` gives byte-identical distances, CIs and p-values.
- **Lexicon coverage:** state-promotional lines are 619 of 1,054 mapped (58.7%). The
  all-register figure moves from 81.4% to **79.8%**; official (78.6%) and commercial
  (81.6%) are unchanged.
- **HD-41 B:** `make dedup-state` writes `data/coverage/dedup_state_20261106.csv`
  (gitignored) with 35 candidate pairs, all within TAT (Jaccard > 0.85 and title
  > 0.8), for the researcher's review. Nothing is dropped.
- **m-culture's 240 collector-flagged duplicates:** all their name-only rows are in
  `state_dish_names` with `duplicate_of` kept; none is among recipes yet.
- **PDPA check of the bad window (researcher's request, 2026-11-06):**
  - Every dump in `data/exports/` (20 files, 2026-09-19 to 2026-11-06 22:57) was
    decompressed and searched for `ถนนสิโรรส`: 0 hits in each. No dump was taken while
    the 12 URLs were in the database (dumps 22:39 before, 22:57 after the clean reload).
  - `make backup` copies only those files, so no backup can hold them.
  - The Parquet export written in that window carries no URLs and had 0 hits; it was
    regenerated anyway.
  - Nothing to delete; no ETHICS.md entry needed.

---

## HD-40 (HD-sources) — Which sources make up the commercial register this cycle?
**Date presented:** 2026-10-12 · **Status:** DECIDED 2026-11-06
**Arises from:** TIMELINE v3 T1.13d. Due 22 Oct. The Bible asks for at least four web
sources.

**Evidence:**
- **Kapook:** 1,360 recipes loaded, `ETHICS.md` `go`.
- **Sanook:** 80 recipes collected; **EXCLUDED** by T1.13b (its terms forbid scraping
  without written permission). It is usable only with Sanook's written permission.
- **MThai:** 200 recipe posts (2021-11 to 2025-05; the section stopped posting recipes in
  2023, per the collector's audit). A terms clause bars app *members* from collecting or
  reproducing content; whether it binds this collection is open (`docs/source_audit.md`).
  The raw export carries author names and method prose, which a loader must drop.
- **Not collected:** Wongnai (audited 2026-10-06, pending), Cookpad and Krua (frozen until
  after 13 Dec), and three English-language sites (HD-register-EN, open).

**Evidence added 2026-11-06: MThai dry run** (`make parse-mthai`, i.e.
`scripts/parse_mthai.py` with `src/ingest/mthai_food.py`; nothing written to the database).
The parser reads only the id, URL, title, date, tags and ingredient lines; author, intro,
method and credited source are never read.
- **200 posts, 200 distinct**, published 2021-11-26 to 2025-05-30. Title, date and
  ingredient lines are filled for all 200; tags for 199. All 200 have ≥3 ingredient lines
  (2,060 lines, median 10 per post).
- **PDPA:** 0 redactions in the kept fields.
- **Province names inside a tag or the title:** 16 posts, of which 15 name **Chai Nat**
  (all via the tag `อาหารจังหวัดชัยนาท`) and 1 names ตาก. That one is unverified and may be
  the word "to dry" rather than Tak province.
- **Overlap with Kapook:** none above Jaccard 0.5 (see HD-41).

**Options:**
  A. **Kapook + MThai** this cycle; the shortfall against the Bible's four is a
     limitation. (consequence: two sources, and MThai depends on its `ETHICS.md` go.)
  B. **Kapook only** this cycle. (consequence: single-source; RQ1's per-source
     robustness check, T1.19, has nothing to compare.)
  C. **A, plus Sanook if written permission is sought and granted.** (consequence: a
     permission request like HD-3's; nothing loads before a written yes.)
  D. **Add a new source after the 13 Dec freeze** (Wongnai or Cookpad), for the full
     paper only.

**Recommendation:** none.
**Decision:** **C + D.** The commercial register is **Kapook + MThai** now (for DH,
ICWSM and JCSSE); MThai loads with ingredient lists only. **Sanook:** the permission letter
(`docs/sanook_permission_request.md`) is sent, and Sanook loads only after a written yes
(`ETHICS.md` stays no-go until then). **After the 13 Dec freeze:** a new source (Wongnai or
Cookpad, not yet chosen) is added for the full paper. The shortfall against the Bible's four
sources until then is a limitation. Rejected: A alone, B (Kapook only).
**Reasoning (researcher's, edited from a Claude draft):** Kapook + MThai now, Sanook only with written permission, one more source after the 13 Dec freeze for the full paper. MThai follows Kapook's HD-22 rule so sources are comparable.
**Date decided:** 2026-11-06, by the researcher in session
**Unit of observation for MThai (researcher, in session, 2026-11-06):** HD-22's Kapook
rule applies: the 193 single-section posts load as one recipe each, and the 7 posts with
more than one ingredient section are held out of `recipes`, counted (their
`raw_recipes` rows are kept). Rejected: load all 200 (sections concatenated); load 199
(holding out only the post flagged as a possible multi-dish).

---

## HD-41 (HD-dedup) — Cross-source duplicate rule
**Date presented:** 2026-10-12 · **Status:** DECIDED 2026-11-06
**Arises from:** TIMELINE v3 T1.13d. Due 22 Oct, to be confirmed once T1.13e reports
numbers. Portals syndicate content, so one recipe can appear in two sources.

**Evidence:** none measured yet. Duplicates are measured after a load (T1.13e). Note that
an **ingredient-set** Jaccard needs canonical ingredients, and the lexicon has 0 entries,
so before HD-6 any comparison runs on raw strings, where formatting differences hide real
duplicates. The two thresholds CLAUDE.md §7.2 states are recorded in the Note below.

**Evidence added 2026-11-06: MThai vs Kapook** (`make parse-mthai`). For each of the 200
MThai posts, the best Jaccard against any of the 1,360 loaded Kapook recipes:

| Best Jaccard | Strings as keyed today | Quantity stripping on (HD-6 Q6 prototype) |
|---|---|---|
| [0.00, 0.10) | 95 | 5 |
| [0.10, 0.30) | 100 | 162 |
| [0.30, 0.50) | 5 | 33 |
| [0.50, 0.70) | 0 | 0 |
| [0.70, 0.85) | 0 | 0 |
| [0.85, 0.90) | 0 | 0 |
| [0.90, 1.00] | 0 | 0 |

Option A (> 0.9) flags **0** pairs either way; option B (> 0.85 and title ratio > 0.8)
flags **0**. Neither is a canonical-ingredient Jaccard (the lexicon is empty), so the
numbers can change after HD-6. Sanook (80 recipes, excluded) was not compared.

**Options:**
  A. **The Bible's rule:** ingredient-set Jaccard > 0.9 marks a duplicate.
  B. **CLAUDE.md §7.2's two-signal rule:** Jaccard > 0.85 **and** title ratio > 0.8,
     flagged for review rather than dropped.
  C. **Set the threshold after seeing T1.13e's distribution.**
  Under any option, pre- and post-dedup counts are both reported (TIMELINE §13).

**Recommendation:** none.
**Decision:** **B.** A pair is a candidate duplicate when ingredient-set Jaccard > 0.85
**and** fuzzy title ratio (`title_similarity`) > 0.8. Candidates are **flagged for the
researcher's review, never dropped automatically**. Pre- and post-dedup counts are both
reported. This settles the CLAUDE.md §7.2 threshold note below (0.85 + title, not 0.9). It
applies across all sources, including TAT vs m-culture and m-culture's 240
collector-flagged rows. Rejected: A (Jaccard > 0.9 alone), C (wait for HD-6).
**Reasoning (researcher's, edited from a Claude draft):** Jaccard + title with my review avoids silently dropping recipes on an untested threshold.
**Date decided:** 2026-11-06, by the researcher in session

---

## HD-42 (HD-balance) — Keep every commercial recipe, or cap per source?
**Date presented:** 2026-10-12 · **Status:** DECIDED 2026-11-06
**Arises from:** TIMELINE v3 T1.13d. Due 22 Oct.

**Evidence:** Kapook has 1,360 loaded recipes; MThai has 200 collected. If HD-40 admits
both, Kapook is about 87% of the commercial register. Sanook's 80 are excluded. The
commercial register already exceeds the Bible's ~550 web target, so volume is not the
constraint.

**Evidence added 2026-11-06** (`make parse-mthai`): MThai has 200 parseable posts, all
with ≥3 ingredient lines. Kapook + MThai would be 1,360 + 200 = 1,560 commercial recipes,
with Kapook at 87.2%. No cross-source duplicates were found at either HD-41 threshold, so
deduplication does not change these counts today.

**Options:**
  A. **Keep all**; report per-source results beside pooled ones (T1.19's robustness
     check). (consequence: pooled results lean towards Kapook's house style.)
  B. **Cap or sample per source** to a common n. (consequence: discards data; the cap is
     itself a choice to defend.)
  C. **Weight by source** in analyses rather than cap. (consequence: no data discarded;
     the weighting is a methods choice.)

**Recommendation:** none.
**Decision:** **A, keep all** commercial recipes (Kapook 1,360 + MThai 200 under HD-40).
Per-source results are reported beside pooled ones (T1.19's robustness split, already
built in `src/analyze/rq1_registers.py` `per_source_distances`). Rejected: B (cap or
sample), C (weight by source).
**Reasoning (researcher's, edited from a Claude draft):** Pooled figures reflect what the web actually publishes; per-source results show whether Kapook drives them.
**Date decided:** 2026-11-06, by the researcher in session

---

## HD-43 (HD-Q10) — Where do Q10 answers about the state's dishes go?
**Date presented:** 2026-11-06 · **Status:** DECIDED 2026-11-06
**Arises from:** TIMELINE v4 T1.4 (due 19 Oct; it blocks interviews). No entry existed
before this one.

**Evidence:**
- Q10 is asked about **the three dishes the state listed for the province**, whether or not
  the cook makes them (CLAUDE.md §7.3; TIMELINE T2.1).
- `scripts/load_interviews.py` (line 125) writes one `recipes` row with
  `register='domestic'` for **every** dish in an interview file. The template
  (`data/interviews/_template.toml`) has only one place for a Q10-type answer:
  `cook_status_verbatim` on a dish the cook describes. So if a Q10 answer about a dish the
  cook does not make is entered as a dish, it becomes a domestic recipe, probably with no
  ingredients. That would inflate the domestic register and RQ3's counts.
- Under TIMELINE v4, RQ5 is now web presence of endangered dishes (T4.4). Q10 answers are
  its qualitative check for Buri Ram, not its main axis.
- `make status` on 2026-11-06: 0 informants and 0 interview dishes loaded. Interviews
  were scheduled from 31 Oct (T2.1).

**Part 1: storage.**
  A. **A separate table** (TIMELINE's sketch), e.g. `dish_status_reports(informant_id,
     official_recipe_id, …)`, filled from its own section of the interview file. Never
     creates a `recipes` row. (consequence: migration 026, loader and tests; a Q10 answer
     is always tied to an official dish by ID, entered by the researcher as HD-30 (1)
     already requires.)
  B. **Keep it in `interview_dishes`** with a new flag saying whether the cook makes the
     dish; the loader skips the `recipes` row when they do not. (consequence: one table,
     but every RQ3 and RQ1 query has to filter on the flag, and `interview_dishes` then
     holds rows that are not dishes the cook described.)
  C. **No change.** Q10 is recorded only for dishes the cook makes
     (`cook_status_verbatim`); answers about other state dishes go into
     `validation_notes` as free text. (consequence: no migration; Q10 for the state's
     three dishes is not stored in a form an analysis can read, and the 500-character
     limit applies.)

**Part 2: what is stored per answer** (applies to A and B).
  A. **Verbatim only**, the three sub-questions (still made? who? do young people know?)
     in the cook's words; any coding happens later under HD-11.
  B. **Verbatim plus coded fields** at write-up (e.g. still made yes/no/unsure).
     (consequence: coding at write-up time, the same day as the interview, rather than in
     one pass under HD-11.)

Under every option, "who makes it" is answered by role only (ยาย, แม่ค้า): the loader's
personal-data check refuses names.

**Drafts ready, 2026-11-06 (none applied).** Each option is a small step once chosen; all
in `db/drafts/hd43/`. Each was tested on a throwaway database built from migrations
001–025 plus the draft, which was dropped afterwards; the project database was not touched.
- **A:** `026_A_dish_status_reports.sql` and `A_loader.patch`, which adds a `[[q10]]`
  block to the interview file, a `Q10Answer` in `src/ingest/interview.py`, the loader
  write, the template text and tests. On the scratch database: 110 interview tests pass,
  including "a Q10 answer writes no recipe" (T1.4's done-when) and "a Q10 answer about a
  non-official recipe aborts the load".
- **B:** `026_B_interview_dishes_flag.sql` (adds `cooked_by_informant` and a CHECK that a
  Q10-only dish has no recipe and names an official dish) and `B_loader.patch`. On the
  scratch database: 108 interview tests pass, including the T1.4 done-when test.
- **C:** `C_template.patch`, a template comment only. No migration and no loader change.
- Part 2 B's coded columns are written as commented lines in the A and B SQL drafts.

To adopt A or B: copy the SQL to `db/migrations/026_….sql`, run `git apply` on the
patch, then `make migrate` and `make test`. Both patches currently apply cleanly to `main`.

**Recommendation:** none.
**Decision:** **Part 1: A**, a separate `dish_status_reports` table, one `[[q10]]` block per
state dish asked about, never creating a recipe. **Part 2: A**, verbatim only; any coding
happens later under HD-11. Rejected: B (flag on `interview_dishes`), C (no change), and
coded fields at write-up.
**Reasoning (researcher's, edited from a Claude draft):** A separate table makes it impossible for a Q10 answer to become a fake recipe; verbatim now, coded later in one pass so all interviews are coded the same way.
**Date decided:** 2026-11-06, by the researcher in session
**Implemented:** migration `026_dish_status_reports.sql` (from draft A; the coded-column
comment removed), draft `A_loader.patch` applied. Drafts B and C deleted; they remain in
git history at `e4ce540`.

---

## HD-15 — ที่มา → acquisition-mode mapping
**Date presented:** 2026-11-06 · **Status:** DECIDED 2026-11-06
**Arises from:** TIMELINE v4 T1.12 (due 26 Oct; blocks Figure 7). CLAUDE.md §9 reserved
this number for this gate; no entry existed before this one.

**What the code does today.** `src/ingest/dcp_form.py` (line 130) holds
`ACQUISITION_HINTS`, 13 substring → mode pairs, applied first-match-wins. Nobody decided
it, which TIMELINE §0 rule 2 names as the thing not to do. The modes it writes sit only in
`raw_recipes.parsed_json`; `recipe_ingredients` is empty, so no analysis reads them yet.

**Evidence** (official ingredient rows of the 203 loaded DCP recipes; query on
`raw_recipes.parsed_json->'ingredients'`, run 2026-11-06):
- 1,064 ingredient rows; **805 carry ที่มา text**; the hints assign a mode to **251**
  (market 147, grown 83, foraged 21, packaged 0). 554 rows with text get no mode.
  (TIMELINE quotes 264 of 1,132 from an earlier load.)
- **461 distinct strings.** The top 79 cover 50% of the 805 rows; the top 300 cover 80%;
  362 strings occur once.
- **Several modes in one string:** 65 rows in 14 strings match hints for two or more
  modes, e.g. `ปลูกเองรอบบ้าน/ขอจาก เพื่อนบ้าน/จัดซื้อในชุมชน` (18 rows, plus 13 under the
  misspelling `เพื่อบ้าน`), which the hints
  call `grown` because that hint is listed first.
- **Place, not mode:** `ท้องถิ่น` (17), `ชุมชน` (13), `วัตถุดิบในท้องถิ่น` (10),
  `ในท้องถิ่น` (8), `สวนหลังบ้าน` (6) and similar get no mode.
- **Not a source at all:** units (`กรัม` 9, `ช้อนโต๊ะ` 4), a citation
  (`กรมอนามัย กระทรวงสาธารณสุข` 16) and `[REDACTED]` (9). Units are column bleed from
  §4 of the form.
- The schema allows only `grown | foraged | market | packaged` (migration 005); a new
  value would need a migration.

**Options:**
  A. **Accept the 13 hints as they are.** (consequence: no work; 31% of rows with text get
     a mode, and multi-mode strings take whichever hint is listed first.)
  B. **Edit the keyword table**, row by row, plus written rules for multi-mode, place-only
     and non-source strings. (consequence: an hour or two; coverage stays partial and
     rule-dependent.)
  C. **Hand-code the strings** into `data/reference/acquisition_map.csv`: every one of
     the 461, or the top N (79 → 50% of rows, 300 → 80%), and the rest stay NULL.
     (consequence: exact and auditable; several hours.)
  D. **Drop acquisition mode** this cycle; Figure 7 is cut or becomes descriptive.

**Sub-question for A–C, multi-mode strings:** (i) NULL; (ii) a new `mixed` value
(migration); (iii) store every mode the text names (migration); (iv) the first-named mode.
**And place-only strings** (`ท้องถิ่น`, `ชุมชน`): NULL, or a value of their own.

Whatever is decided, the code will read the decided table and write NULL for anything not
in it (T1.12).

**Recommendation:** none.
**Decision:** **C, hand-code the strings.** The researcher codes ที่มา strings in a mapping
file, ranked by frequency; how many is the researcher's choice, and **uncoded strings stay
NULL**. **Multi-mode strings: (iii), store every mode the text names.** **Place-only
strings: their own value, `local`.** Non-source text (units, citations, `[REDACTED]`) is
NULL. Rejected: A (the 13 hints), B (edited keywords), D (drop acquisition mode); for
multi-mode, NULL, `mixed` and first-named; for place-only, NULL.
**Reasoning (researcher's, edited from a Claude draft):** Hand-coding is exact and auditable; every mode is stored so mixed sourcing stays visible; place-only text gets "local" so the information the form gives is not lost.
**Date decided:** 2026-11-06, by the researcher in session
**Build [CC] (T1.12):** remove `ACQUISITION_HINTS`, so the parser infers no mode; a
multi-valued column allowing `grown | foraged | market | packaged | local` (migration);
a ranked coding file the researcher fills, kept gitignored because the strings are
DCP-derived and some carry district or subdistrict detail (HD-3, HD-21); a loader that
reads only that file; a coverage report.
**Built [CC], 2026-11-06 (T1.12 machinery; no code filled):**
- **Parser:** `ACQUISITION_HINTS` and `_acquisition_mode` are removed from
  `src/ingest/dcp_form.py`; the parser keeps ที่มา verbatim. The DCP corpus was **not**
  re-parsed: older `parsed_json` still holds the hint modes, which nothing reads (a test
  checks the loader query).
- **Migration 031:** `recipe_ingredients.acquisition_modes TEXT[]`, restricted to the
  five values and non-empty, plus the `acquisition_map` table. The single
  `acquisition_mode` column is retired by a CHECK that it stays NULL.
- **`scripts/acquisition.py`:**
  - `make acquisition-sheet` writes the ranked coding file
    `data/reference/acquisition_map.csv` (gitignored, merge-safe: codes and notes kept on
    regeneration). Columns: `rank, acquisition_raw, n_rows, n_recipes, modes, note`.
    `modes` = `grown|foraged|market|packaged|local` separated by `|`, or `none`; empty =
    uncoded.
  - `make acquisition` (also run by `make lexicon`, after `canonicalise`) loads the file
    and sets each row's modes to the union over the lines that map to it, using the
    same lexicon lookup as `canonicalise`.
- **Coverage now** (0 coded): 1,139 official ingredient lines; 805 carry ที่มา text, in
  **460** distinct strings (461 before whitespace collapsing). 50% of those rows are
  covered by the top 79 strings, 80% by the top 299, 90% by the top 380. 361 strings
  occur once.
- **PDPA:** 5 strings carry an address-shaped pattern. All are already redacted at parse
  time (`ตำบล [REDACTED]`; district kept under HD-21 B); `find_leaks` finds nothing.
- **Exports:** the Parquet export carries `acquisition_modes`; `cooking_sheet` shows
  them joined with " + ".

---

## HD-6 (rules) — Lexicon granularity rules
**Date presented:** 2026-11-06 · **Status:** DECIDED 2026-11-06 (questions 1–6)
**Arises from:** TIMELINE v4 T1.16 (rules due 20 Oct; Gate G3 on Sun 8 Nov asks for ≥150
entries covering ≥80% of mentions). CLAUDE.md §9 calls HD-6 the most important gate in
the project. This entry covers only the **rules**; the entries themselves stay the
researcher's, and `scripts/lexicon_worklist.py` never proposes one (boundary set
2026-09-29).

**Evidence** (`scripts/lexicon_worklist.py` and `data/coverage/lexicon_20261012.csv`):
- The lexicon has **0 entries**. The corpus holds **13,206 ingredient mentions in 8,162
  distinct strings**: official 1,063 mentions (604 strings), commercial 12,143 (7,692).
- **On raw strings, 80% of mentions needs the top 5,521 strings, and 90% needs 6,842.**
  The reason is that kapook strings are whole lines with quantities and preparation
  words still attached; the §7.2 step that strips them has not been built. A rough regex
  screen run in this session (digits, Thai digits, and common unit words such as ช้อน,
  ถ้วย, กรัม, เม็ด; it over-matches, e.g. หัว inside หัวหอม) flags about 63% of commercial
  mentions and 7.5% of official mentions.
- Granularity questions the corpus already raises (strings and official / commercial
  recipe counts from the worklist):
  - **Variety or freshness:** `พริกขี้หนู` (4 / 13), `พริกขี้หนูสวน` (2 / 3),
    `พริกขี้หนูสด` (1 / 0), `พริกขี้หนูแดงจินดา` (1 / 0).
  - **Processed form:** `กะทิ` (21 / 6) and `กะทิสด` (2 / 2); `มะขามเปียก` (6 / 6) and
    `น้ำมะขามเปียก` (6 / 8); `เกลือ` (21 / 51) and `เกลือป่น` (7 / 34).
  - **Plant part:** `มะพร้าว` (8 / 0) beside `กะทิ` and `น้ำตาลมะพร้าว` (8 / 3).
  - **Sugars by source:** `น้ำตาลทราย` (8 / 124), `น้ำตาลปี๊บ` (5 / 19),
    `น้ำตาลมะพร้าว` (8 / 3), `น้ำตาลโตนด` (5 / 0).
  - **Several ingredients or alternatives in one string:** `ข่า ตะไคร้ หอมแดง`,
    `ปลาร้าหรือปลาเค็ม`, `กะทิ+เครื่องแกง+สับปะรด`.
  - **Text that is not an ingredient:** a health claim attached to กะทิ, from the form.

**Rule questions:**
  1. **Variety / cultivar** (พริกขี้หนู vs พริกขี้หนูสวน): one entry, or separate
     entries?
  2. **State** (สด, แห้ง, ป่น): part of the entry, or dropped as a modifier?
  3. **Processed or derived forms** (กะทิ from มะพร้าว, น้ำมะขามเปียก from มะขามเปียก):
     their own entries, or mapped to the source ingredient?
  4. **Plant parts** (ใบมะกรูด / ผิวมะกรูด / มะกรูด): separate entries, or one?
  5. **Multi-ingredient and "A หรือ B" strings:** split into several mentions, map to the
     first, or leave unmapped?
  6. **What the lexicon maps:** (a) raw strings as they stand, so coverage is measured on
     whole lines; or (b) build the §7.2 quantity-and-unit stripping step first [CC], so
     the lexicon maps bare names. (consequence of (a): G3's 80% target means thousands of
     mappings. Consequence of (b): a cleaning step must exist before authoring starts,
     and which words count as preparation words rather than part of the name, e.g.
     whether สด is stripped, is the same judgment as question 2.)

**Evidence for question 6, added 2026-11-06: the stripping step prototyped.**
`src.clean.lexicon.strip_quantity()`, applied by `key()` only when
`src/config.py` `STRIP_QUANTITIES` is on (it is **off**). It removes number-anchored amounts
(digits, Thai digits, fractions, ranges, an optional unit after the number, จำนวน/ประมาณ
before it), five amount words (ตามชอบ, ตามต้องการ, เล็กน้อย, นิดหน่อย, พอประมาณ) and
leading bullets. It leaves preparation and state words (หั่น, สับ, สด) and parentheses
alone, because those are question 2. Unit words are removed only after a number, so
ใบมะกรูด and หัวกะทิ are untouched. Tests are in `tests/test_lexicon_worklist.py`.

Coverage, from `uv run python -m scripts.lexicon_worklist --no-strip-quantities` and
`--strip-quantities` (distinct strings needed to reach 80% / 90% of (recipe, string)
pairs; each source ranked on its own strings):

| Scope | Stripping | Pairs | Distinct strings | 80% | 90% |
|---|---|---|---|---|---|
| All | off | 13,206 | 8,162 | 5,521 | 6,842 |
| All | on | 13,178 | 5,310 | 2,675 | 3,993 |
| `dcp_food` (official) | off | 1,063 | 604 | 392 | 498 |
| `dcp_food` (official) | on | 1,063 | 595 | 383 | 489 |
| `kapook_cooking` (commercial) | off | 12,143 | 7,692 | 5,264 | 6,478 |
| `kapook_cooking` (commercial) | on | 12,115 | 4,888 | 2,465 | 3,677 |

With stripping on, the top 100 strings cover 41.9% of pairs (21.3% off). Pairs fall
slightly because two lines in one recipe that differ only in amount become one string.
- **Known false positive:** a number that is part of a name is removed, e.g.
  `ข้าวเหนียวพันธุ์ กข. 6` (RD6 rice) → `ข้าวเหนียวพันธุ์ กข.`.
- **What stripping does not reach:** even with it on, 80% needs about 2,700 strings. Most of
  the remainder carries preparation or state words (`กระเทียมสับ`, `ต้นหอมซอย`,
  `พริกไทยป่น`), so question 2's answer decides how much further coverage moves.
- The official register barely changes (604 → 595 strings): DCP rows are already bare
  names.

**Recommendation:** none. These rules are the lexicon's methods section.
**Evidence for questions 1–5 as presented in session, 2026-11-06** (worklist re-run with
MThai loaded: 1,736 recipes, 9,289 distinct strings, 15,153 (recipe, string) pairs; 80%
needs rank 6,259; counts are official / commercial recipes):
- Q1: 114 strings start with `พริกขี้หนู` (153 pairs); `พริกขี้หนู` 4 / 13,
  `พริกขี้หนูสวน` 2 / 3, `พริกขี้หนูแดงจินดา` 1 / 0.
- Q2: strings containing `สด` 441 (567 pairs), `แห้ง` 157 (193), `ป่น` 232 (532);
  `พริกสด` 4 / 31, `พริกแห้ง` 12 / 11, `กุ้งสด` 3 / 15, `กุ้งแห้ง` 4 / 4, `พริกไทยป่น` 0 / 41.
  The question stated an assumption that preparation words (สับ, ซอย, ฉีก) are dropped
  under any option; the researcher did not object (see Decision).
- Q4: 103 strings contain `มะกรูด` (193 pairs); `ใบมะกรูด` 17 / 25, `ผิวมะกรูด` 4 / 1.
- Q5: 592 strings contain `หรือ` (602 pairs); by a rough regex, 60 are "optional" notes
  (`(ใส่หรือไม่ใส่ก็ได้)`), 8 alternative amounts, about 524 real alternatives; 13 lists
  joined by `+`. Together about 4% of pairs.

**Recommendation:** none. These rules are the lexicon's methods section.
**Decision:**
- **Question 1 (variety / cultivar): one entry.** Cultivars map to the species entry
  (`พริกขี้หนูสวน` → `พริกขี้หนู`).
- **Question 2 (state words สด, แห้ง, ป่น): always dropped.** State never makes a separate
  entry (`กุ้งแห้ง` → `กุ้ง`, `เกลือป่น` → `เกลือ`). Preparation words (สับ, ซอย, ฉีก) are
  also dropped; this was stated as an assumption in the question, not offered as an option.
- **Question 3 (processed or derived forms): own entries.** `กะทิ`, `น้ำมะขามเปียก`,
  `น้ำตาลมะพร้าว`, `น้ำตาลโตนด`, `น้ำตาลปี๊บ` are entries distinct from their source plant.
- **Question 4 (plant parts): separate entries.** `ใบมะกรูด` ≠ `ผิวมะกรูด` ≠ `มะกรูด`.
- **Question 5 (lists and alternatives): split all.** "A and B" and "A หรือ B" both become
  one mention per named ingredient. "Optional" notes map to the one ingredient.
- **Question 6: (a), map raw strings as they stand.** `STRIP_QUANTITIES` stays off; the
  stripping prototype is kept, unused, so the evidence above can be reproduced.

Rejected: Q1 separate entries, separate with a parent link; Q2 always kept, kept if it
changes the item; Q3 map to source, own with trivial forms merged; Q4 one per plant,
separate if the role differs; Q5 split lists with first-named or NULL for หรือ, leave both
unmapped; Q6 (b).
**Reasoning:**
- Q1 (researcher's, edited from a Claude draft): At ~3 official recipes per province, splitting cultivars would spread the same
  ingredient across entries too thin to compare; recipe writers also name cultivars
  inconsistently.
- Q2 (researcher's, edited from a Claude draft): Fresh vs dried vs ground changes form, not identity. RQ1 compares which
  ingredients a register uses; preparation detail is what RQ4 measures separately.
- Q3 (researcher's, edited from a Claude draft): Coconut cream, tamarind water and palm sugars are bought and used as distinct
  ingredients and carry regional signal that would vanish if merged into the source plant.
- Q4 (researcher's, edited from a Claude draft): Leaf, zest and fruit of the same plant do different jobs in a dish; merging them
  would make a lime-leaf curry look like a lime dressing.
- Q5 (researcher's, edited from a Claude draft): Every named ingredient is evidence of what that register finds acceptable in the
  dish; picking one of "A or B" would be an arbitrary choice.
- Q6 (researcher's, edited from a Claude draft): Mapping strings as written keeps every mapping traceable to the exact source
  text and avoids a stripping step whose own errors would sit silently under the lexicon.
  I accept the larger workload (5,521 vs 2,675 strings for 80%).
**Date decided:** 2026-11-06 (all six questions), by the researcher in session
**Build [CC], 2026-11-06:** Q5 splits live in `data/reference/lexicon/ingredient_splits.csv`
→ table `ingredient_alias_splits` (migration 028), one row per entry a string names.
`scripts/canonicalise.py` fills `recipe_ingredients` from entry names, aliases and splits
(`make lexicon`). Q2 with Q6 means each raw line variant is its own alias, so
`scripts/lexicon_groups.py` writes a grouped worksheet (suggestions only, at the
researcher's request) and `scripts/lexicon_apply.py` copies the researcher's filled
decisions into the alias and split files.

**Provenance of the first mapping batch (2026-11-06). Needed for the methods section.**
- **Entries (186):** names, glosses, categories and `is_fermented` are the researcher's.
  The agent suggested categories in chat at the researcher's request, and the researcher
  entered and changed them by hand.
- **Exclusions (16 entry-level strings):** marked `exclude` by the researcher.
- **Worksheet decisions:** at the researcher's request ("fill out group_decision and
  decision as much as you can for me"), the agent pre-filled `lexicon_groups.csv`.
  The researcher approved applying them ("Yes, apply it"). They were not reviewed row by
  row before applying. Rules the agent used:
  - **202 groups:** group key exactly equal to an entry name, alias or excluded string.
  - **118 multi groups:** splits where every part is an entry. 7 of these collapsed to one
    entry after excluded or duplicate parts were dropped.
  - **106 rows** map a dried or ground form to its base entry under Q2 (`พริกแห้ง`,
    `พริกป่น` → `พริก`; `กุ้งแห้ง` → `กุ้ง`). This is a Q2/Q3 boundary for the
    researcher to confirm.
  - **81 rows naming an alternative ingredient** were set to `skip`.
- **Result:** 3,666 aliases, 136 splits and 361 exclusions appended (0 refused).
  Coverage went from 15.0% to 63.0% of non-excluded mentions.
- **Record:** the `filled_by` column of `data/interim/lexicon_groups_batch1.csv`
  (gitignored, HD-3; renamed from `lexicon_groups.csv`) marks every pre-filled row
  (`claude`, `claude-check`, `claude-skip`, and the Q5 rows below).

**Researcher decisions on the batch, 2026-11-06** (chosen from options the agent
presented, with the recommended option chosen each time):
- **Dried chilli is `spice`:** new entry `ING_0203 พริกแห้ง`. **Ground chilli** is its own
  `spice` entry, `ING_0204 พริกป่น` (Q3: processed forms are their own entries). All 43
  chilli aliases containing แห้ง/ป่น were moved off the fresh-chilli entries.
- **Dried shrimp is `protein_fish`,** consistent with กะปิ and ปลาร้า: new entry
  `ING_0205 กุ้งแห้ง`, with 17 aliases moved from กุ้ง.
- **Coconut:** มะพร้าว, หางกะทิ and กะทิสำเร็จรูป moved to `coconut`. Coconut water was
  added as a new `coconut` entry, `ING_0206 น้ำมะพร้าว`, with 9 aliases.
- **`น้ำปลาดี` is `seasoning`,** fermented. `น้ำปลา` (ING_0002) is still `protein_fish`,
  as in HD-27's original example. Whether the two should agree is open.
  - **Correction, 2026-11-06 (researcher):** the line above is out of date. `น้ำปลา`
    (ING_0002) is `seasoning` in `canonical_ingredients.csv`, and that is correct. The
    two entries agree; the question is closed. The original text is left as written.
- **Kimchi (กิมจิ) is `seasoning`,** fermented. (HD-27's original example put ผักดอง
  under `vegetable` + fermented.)
- **The 81 skipped "or" rows were resolved by Q5 split-all:**
  - 34 split, where the alternative is an entry.
  - 44 mapped to one entry, where the alternative is not an entry yet or the text is a
    preparation note, e.g. "แยกไข่แดงและไข่ขาว".
  - 3 excluded, where the main part is excluded and nothing else is an entry.
- **Five database split rows** still pointing at the old fresh-chilli and shrimp entries
  were deleted, because the loader never deletes. That brings the database in line with
  the remapped files.
- **Coverage:** 63.6% of non-excluded mentions; `recipe_ingredients` holds 9,273 rows.

**Batch 2 — entries drafted by the agent (2026-11-06). Needed for the methods section.**
- **Researcher's instruction:** "suggest new entries and work for me", to get from 63.6% to
  the 80% target (T1.16).
- **What this departs from:** the 29 Sep boundary and rule 4 (the researcher authors every
  entry and mapping) are **not** what happened for this batch. The agent drafted the
  entries and decisions, and they were applied without row-by-row review. **Every entry
  added in this batch is the agent's draft until the researcher confirms it.**
- **Fish sauce:** `น้ำปลา` (ING_0002) moved to `seasoning` (researcher).
- **265 new entries** (ING_0207–ING_0471): Thai name, English gloss, HD-27 category and
  `is_fermented`, all drafted by the agent. Listed for review in
  `data/interim/new_entries_drafted_by_claude.csv`.
- **About 690 top unmapped groups decided by the agent:**
  - Each group was mapped to an existing entry, made a new entry, split, excluded, or left
    alone when ambiguous (e.g. `น้ำส้ม`, `หอม`, `แป้ง`, `เนื้อสัตว์`).
  - The researcher's rules were applied throughout: HD-6 Q1–Q5, dried/ground chilli →
    ING_0203/ING_0204, and the categories chosen earlier in the session.
- **Pattern rules applied across all remaining strings:**
  - **Excluded:** section headers (`## ส่วนผสม…`), photo credits (`ภาพจาก …`) and
    health-claim text from DCP PDFs (`ช่วย…`, `…สรรพคุณ…`), as not ingredients.
  - **Mapped:** bulleted variants (`◇ ต้นหอม`), and OCR-damaged DCP strings (`น้ ามะนาว`,
    `ปลำร้ำ`), but only where the repaired text exactly matches an existing entry or alias.
- **Result:**
  - 455 entries, 5,770 aliases, 206 splits, 746 exclusions; `other` 2.4%.
  - Coverage 80.8% of non-excluded mentions: commercial 81.6% (Kapook 81.1%, MThai 84.9%),
    official (DCP) 70.5%.
  - `recipe_ingredients` holds 11,408 rows in 1,686 recipes.
- **Record:** `data/interim/mapping_batch2_3_record.tsv` lists every string and the decision
  applied to it (gitignored, HD-3).
- **Still the researcher's to do:**
  - Confirm or correct the 265 drafted entries, especially categories and `is_fermented`.
    Cheeses were kept non-fermented to match the researcher's earlier choice.
  - Decide the ambiguous groups.
  - Decide the remaining DCP tail, mostly regional fish and plants (กระทือ, ปลาคัง, บูดู).

**Batch 3 — DCP worksheet (2026-11-06), also drafted by the agent.**
- **Why this batch:** RQ1 admits a recipe only with 3–25 mapped ingredients. The agent
  built `data/interim/dcp_worksheet.csv` from the 106 unmapped strings in the 57 official
  recipes below that bar.
- **How it was decided:** at the researcher's request ("fill out … as much as possible")
  the agent filled every row, and the researcher approved applying it ("Yes, apply it").
  - 42 rows map to an existing entry, 20 are splits, 35 add new entries, 7 are excluded
    (charcoal, health text, lye water, generic lists) and 2 are skipped.
- **Regional readings the agent relied on (to confirm):**
  - เคย and เคยฉลู → กะปิ.
  - กุ้งนาง → กุ้ง.
  - Rice varieties (เจ๊กเชย, เล็บนก, กข. 6) → rice or glutinous rice, under Q1.
  - มะกูด → มะกรูด.
- **37 new entries** (ING_0472–ING_0508), appended to
  `data/interim/new_entries_drafted_by_claude.csv`.
- **Result:**
  - Official (DCP) coverage went from 70.5% to 80.5%; overall coverage is 81.5%.
  - Official recipes in `v_recipes_clean` went from 111 to 139; commercial is 53, limited
    by region labels rather than the lexicon.
  - 22 official recipes have no ingredient lines at all. That is a DCP extraction gap,
    not a lexicon one.

**Provenance columns (researcher, 2026-11-06).** `canonical_ingredients.csv` gains
`drafted_by` (`bo` / `claude`) and `reviewed_by_bo` (date or empty), with migration 030.
- The 302 entries in `data/interim/new_entries_drafted_by_claude.csv` are `claude`; the
  other 190 are `bo`. None is reviewed yet.

**Batch 2 error-rate sample (2026-11-06).** For the methods section's error rate:
- **Population:** the 652 string groups the agent decided in Batch 2 where the decision was
  applied to at least one string. Listed in `data/interim/batch2_decided_groups.csv`.
- **Sample:** 50 groups drawn with `random.Random(42)` (`src.config.RANDOM_SEED`), in
  `data/interim/batch2_error_sample.csv`. 27 map to an existing entry, 17 create a new
  entry and 6 are exclusions.
- The researcher marks each group `correct` (yes/no), with `should_be` for any that are
  wrong.

**Researcher review, 2026-11-06 (bulk confirmation).** The researcher reported that they
had reviewed all three sheets and found them correct. On disk the review columns were
still empty, so the agent asked whether every row should be recorded as confirmed, and
the researcher answered "Yes, record all as ok". Recorded as such:
- **Entries:** `reviewed_by_bo = 2026-11-06` for all 302 agent-drafted entries, so all 492
  are trusted. `verdict` in `REVIEW_drafted_entries.csv` reads "ok (bulk confirmation
  2026-11-06)".
- **Error-rate sample:** all 50 groups `correct = yes`, i.e. **0 of 50 wrong**. Exact 95%
  interval (Clopper–Pearson): 0% to 7.1% for the Batch 2 decision error rate.
- **For the methods section:** these are bulk confirmations, not row-by-row verdicts, and
  should be described that way.
- An entry is *trusted* if `bo` drafted it or it carries a review date.
- Alias- and split-level provenance is not stored per row; the batch records in
  `data/interim/` keep it.

**Fix, same day:** `scripts/canonicalise.py` had been rolling back its writes. It read
first, so its transaction was only a savepoint, discarded at close. It now commits before
writing; `recipe_ingredients` holds 9,141 rows in 1,631 recipes.


**Coverage scope for the paper — DECIDED 2026-11-06** (researcher adopted the
recommendation of Claude, the claude.ai chat assistant). The DH paper reports lexicon
coverage over **the registers RQ1 uses, official + commercial**. TAT and the other
state-promotional sources are reported separately, in their own row.
- **Why it came up:** loading TAT (HD-39) moved the all-register share from 81.4% to
  79.8%. Official and commercial were unchanged.
- **Built [CC]:** `scripts/lexicon_coverage.py` writes a scope `rq1_registers`
  (`rq1_registers.RQ1_REGISTERS`). Today: **11,462 of 14,084 = 81.4%**, both ways (all
  entries and reviewed only). `register:state_promotional` is 619 of 1,054 = 58.7%.
**Reasoning:** as stated: coverage describes the lexicon behind RQ1's numbers, so it is
measured on RQ1's registers; other registers are reported beside it, not pooled in.

**Lexicon frozen for DH2027 — DECIDED 2026-11-13** (researcher). No merges, gloss or
category changes before 20 Nov 2026. The merge of ING_0022 into ING_0012 is on hold, and
the retire feature is not built.
- **Evidence:** read-only checks on 13 Nov. Simulated merges on scratch copies of the
  data: ING_0022 → ING_0012 changes every RQ1 row and Kapook-only South loses
  significance (Holm p 0.0468 → 0.0618); ING_0085 → ING_0067 changes no conclusion and
  leaves Figure 6 byte-identical. Neither merge was applied.
- **Reasoning** (researcher's, chosen from options worded by Claude Code): too close to
  the 20 Nov deadline to change a result, and I want interview data before setting a
  chilli rule.
- **Figure labels — DECIDED 2026-11-22** (researcher's words): "HD-6 (b): figure-only
  English label overrides for DH2027; lexicon name_en to be corrected after submission,
  before the January 2027 release." Implemented in `scripts/make_figure6.py`
  (`LABEL_OVERRIDE`, `display_gloss`): ING_0029 → "Coriander (cilantro)", ING_0050 →
  "Culantro (sawtooth coriander)", every "chili" spelt "chilli", first letter
  capitalised. Options presented: (a) edit name_en in the lexicon, (b) figure-only
  override, (c) no change.

**Status: OPEN (chilli entries).** Chilli entries reviewed 13 Nov: HD-6 cultivar rule
applied inconsistently (ING_0091 vs ING_0022; ING_0312, ING_0313 kept separate), chilli
entries in 6 categories, duplicate red curry paste (ING_0111/ING_0151), พริกกะเหรี่ยง
absent and พริกเหลือง in 1 line. Revisit after DH using interview data.
---

## HD-44 — Which permutation null does RQ1 report?
**Date presented:** 2026-11-06 · **Status:** DECIDED 2026-11-06, **REVISED 2026-11-06** (the revision below supersedes the first decision)
**Arises from:** DH2027 outline v0.2, Section 4 ("shuffle province labels 9,999 times and
report where the real distance falls"), now that RQ1's unit is the region (HD-37 C).
`src/analyze/rq1_inference.py` computes both nulls below for every distance and
`scripts/run_rq1.py` writes both, as `p_unit_shuffle` and `p_register_shuffle`; neither
is reported in the paper until this is decided. Evidence so far is fixtures only: no
real distance has been computed (the lexicon has 0 entries).

**Options:**
- **A. Unit-label shuffle** (the outline's wording, at region level). Within each register,
  region labels are permuted across that register's recipes. The null is the distance
  between same-sized random official and commercial recipe sets, so a small p says this
  region's official↔commercial gap is larger than the registers' gap in general. It does
  not test whether the registers differ at all.
- **B. Register-label shuffle.** Within each region, official / commercial labels are
  permuted across that region's pooled recipes. A small p says the two registers differ
  in this region by more than chance allocation of its recipes would produce.
- **C. Both,** one named primary.
**Also open within this gate:** (i) whether p-values are adjusted for the number of
regions (and sources) compared, and how (code applies none); (ii) the bootstrap count
(default 9,999, the outline names none) and interval type (percentile, 95%).
**Consequence common to all:** with 3 official recipes per province, a region's official
side is about 3 × its provinces, and the commercial side is
HD-37's labelled count, so intervals will be wide; the counts are printed beside each.

**Evidence added 2026-11-06 (real data; trial runs, 99 resamples, so indicative only).**
- **All entries:** A gives p = 0.19–0.97 across the four regions; B gives p = 0.01–0.06.
  Reviewed-only gives the same pattern.
- **The bootstrap percentile interval sits at or above the observed distance** in several
  regions (e.g. North 0.572, interval [0.574, 0.827]). Resampling small groups inflates a
  cosine distance, so a plain percentile interval is biased upward. This bears on (ii).

**Asked 2026-11-06.** A first answer of "no preference" to question 1 was a mis-click; the
researcher corrected it in session and the question was asked again.

**Recommendation:** none.
**Decision (first, 2026-11-06) — SUPERSEDED by the revised decision below; kept on record:**
- **Null: A, the region-label shuffle** (the outline's wording, at region level).
  `p_unit_shuffle` is the reported p-value; B (`p_register_shuffle`) is not reported.
- **Adjustment: Holm–Bonferroni across the 4 regions, within each scope.** Pooled
  commercial, Kapook-only and MThai-only are each a separate family.
- **Bootstrap: 9,999 resamples, bias-corrected percentile interval, 95%.**

Rejected:
- Null: B alone, and both (with A or B primary).
- Adjustment: Bonferroni, Benjamini–Hochberg, none.
- Bootstrap: BCa, plain percentile at 9,999, and 1,999 percentile.

**Reasoning:** [not stated in session; to be added by the researcher]
**Date decided:** 2026-11-06, by the researcher in session
**Built 2026-11-06 [CC]:**
- **Code:** `rq1_inference.holm` and `rq1_inference.bias_corrected_interval`; `run_rq1`
  writes `p_unit_holm` (the reported p, one family per scope), the bias-corrected 95%
  interval, and the settings in its `.json`.
- **Trial on real data** (999 resamples, all entries; not a reportable run):
  - The Holm-adjusted p is ≥ 0.37 in every region, so no region's gap stands out.
  - The correction recentres each interval near 2·obs − mean(boot). Where the bias
    exceeds about 1.96 SE, the observed value can fall just outside the corrected
    interval too (South 0.535, interval [0.434, 0.532]). That is a stated limit of
    bias correction, for the limitations section.

**Revised decision, 2026-11-06 (supersedes the first decision above).** Instructed by the
researcher in session.
- **Null: B, the register-label shuffle, primary.** `p_register_holm` is the reported
  p-value.
- **A, the region-label shuffle, is reported as secondary** (`p_unit_holm`). Reporting A
  as secondary, rather than dropping it, was Claude's recommendation, which the
  researcher adopted.
- **Unchanged:**
  - Holm–Bonferroni across the 4 regions within each scope, applied to B and to A, each
    as its own family.
  - 9,999 bootstrap resamples, bias-corrected percentile interval, 95%.

**When the switch was made, and what had been seen (recorded as a deviation).** The change
from A to B was made **after trial results had been seen**:
- **The 99-resample trial,** shown when question 1 was first asked: A gave p = 0.19–0.97,
  B gave p = 0.01–0.06.
- **The 999-resample trial,** run after the first decision: A's Holm-adjusted p was ≥ 0.37
  in every region.

The reported test was therefore chosen knowing which null gives the smaller p-values. The
paper must say so; it cannot present B as pre-specified. A is still reported, as
secondary, so the reader sees both.

**Reasoning (revised decision; researcher's, edited from a Claude draft):** "RQ1 asks
whether the state and web records differ by more than chance. The register-label shuffle
tests exactly that; the region-label shuffle in my outline tests a different question
(whether one region's gap exceeds the usual gap). I switched on 6 Nov after 99-resample
trial runs were already visible; the switch is for question fit, so the originally planned
test is still reported as secondary and the switch is disclosed in Methods."
**Date revised:** 2026-11-06, by the researcher in session

**Not changed here:**
- `docs/hypotheses.md`: Claude Code does not write in it (its rule 1). Any dated amendment
  `docs/research_questions.md` asks for is the researcher's.
- The RQ1 wording itself (research_questions.md RQ1 row, Bible §6 Full (EN) and the
  outline's RQ table), which still says "randomly shuffling province labels". Changing it
  needs the dated `hypotheses.md` amendment above, so it is the researcher's.
**Updated to the revision, 2026-11-06:** `rq1_inference` / `run_rq1` (column order,
printed table, `.json` `p_value`), `tests/test_rq1_inference.py`, OUTLINE §4 and §5,
RQ_PLAYBOOK RQ1 step 4–5, research_questions.md implementation note, Bible §6 RQ1 Method
and §14.1, CLAUDE.md §4 RQ1, TIMELINE T1.19, `paper/dh2027/numbers.md`.


### HD-44 amendment — the observed distance lies outside its interval in 3 cells
**Date presented:** 2026-11-06 · **Status:** DECIDED 2026-11-06
**Arises from:** the 9,999/9,999 run at 8e4d49e (T1.19). In 3 primary (TF-IDF) cells the
observed distance lies above its bias-corrected 95% interval:
- pooled North: 0.6494 vs [0.5406, 0.6490];
- pooled South: 0.4943 vs [0.3925, 0.4832];
- Kapook-only South: 0.5217 vs [0.4193, 0.5138].

The first HD-44 trial recorded this as a limit of bias correction.

**Evidence** (`uv run python -m scripts.run_rq1 --interval-evidence` →
`data/coverage/rq1_intervals_20261106.csv`). It uses the same 9,999 bootstrap draws and
seed as the reported run, so its BC column equals the reported interval (a test checks
this). TF-IDF, all 12 cells:
- **Bias.** mean(bootstrap) − observed is +0.060 to +0.130 in every cell; resampling
  inflates the distance everywhere. As a multiple of the bootstrap SE: pooled North 2.03,
  pooled South 2.11, Kapook-only South 2.06; every other cell 0.89–1.78. The 3 cells
  are exactly those where bias > 1.96 SE. There, fewer than 2.5% of bootstrap distances
  fall below the observed one (share 0.016–0.025), so the BC interval's upper quantile
  falls under the observed value.
- **No interval type tried contains the observed value in those 3 cells:**

| Cell | n (off / com) | Observed | Percentile | Bias-corrected (reported) | BCa | Basic | BC point (2·obs − mean) |
|---|---|---|---|---|---|---|---|
| pooled North | 33 / 12 | 0.649 | [0.650, 0.862] | [0.541, 0.649] | [0.541, 0.649] | [0.437, 0.649] | 0.539 |
| pooled South | 28 / 18 | 0.494 | [0.505, 0.746] | [0.393, 0.483] | [0.393, 0.483] | [0.243, 0.484] | 0.365 |
| Kapook South | 28 / 15 | 0.522 | [0.530, 0.776] | [0.419, 0.514] | [0.419, 0.514] | [0.267, 0.513] | 0.392 |

  Percentile lies wholly *above* the observed value; BC, BCa and basic end just *below*
  it. In all 9 other cells, every type contains the observed value.
- **BCa ≈ BC** in every cell (bounds differ by ≤ 0.01): the jackknife acceleration is near
  0, so BCa does not change the picture.
- **The BC point estimate** lies *below* the BC interval in the same 3 cells (e.g. North
  0.539 < 0.541). Pairing it with that interval does not put the point inside.

**Options:**
- **A. Keep:** report the observed distance with the BC interval, and add a footnote and
  limitations line saying that where the bootstrap bias exceeds about 1.96 SE (3 of 12
  cells), the observed value falls just outside the interval.
  *Consequence:* no change to any number. A reader sees a point outside its own interval
  in 3 cells and needs the note.
- **B. Report the bias-corrected point estimate** (2·obs − mean(boot)) with the BC
  interval, in place of the observed distance.
  *Consequence:* every headline distance drops by 0.06–0.13. The point still lies outside
  the interval in the same 3 cells. The p-values are computed on the observed distance,
  so the point and the test would refer to different quantities.
- **C. Switch interval type:**
  - (i) Plain percentile: the observed value lies below the interval in the same 3 cells.
  - (ii) BCa: the same as BC here.
  - (iii) Basic: the observed value lies above the interval in the same 3 cells.
  *Consequence:* none of these removes the 3 cells; (i) re-reverses the HD-44 choice.
- **D. A normal interval around the bias-corrected point** (BC point ± 1.96 × bootstrap SE).
  *Consequence:* the interval contains its own point by construction. It shows the
  observed value outside it in the same 3 cells, and it is shifted down 0.06–0.13 like B.
  It assumes a symmetric sampling distribution.
- **E. Reduce the bias at the estimator** (e.g. a jackknife bias-corrected distance as the
  reported statistic), with intervals and permutation tests re-run on it.
  *Consequence:* changes the headline statistic, the p-values and the code. Not built.
  Another methods change after results were seen, which the paper would disclose.

**Recommendation:** none.
**Decision:** **A. Keep, and explain.** Report the observed distance with the
bias-corrected 95% interval, plus a footnote and a limitations line for the cells where
the bootstrap bias exceeds about 1.96 SE (3 of 12 TF-IDF cells at 8e4d49e). Chosen by the
researcher from the four options asked (A–D; E offered via "Other").
Rejected: B (BC point estimate), C (switch interval type), D (normal interval around the
BC point), E (bias-reduced estimator).
**Reasoning (researcher's, 2026-11-06):** "None of B–D removes the 3 cells except D,
which does so only by construction under a symmetry assumption; switching method again
after seeing results would be a second post-hoc change. The observed distances are
reported with a footnote: small-group cosine distances are biased upward under
resampling, so the bias-corrected interval can sit below the observed value. Listed in
limitations.md."
**Provenance note (corrected 2026-11-06 at the researcher's instruction):** Researcher
adopted the recommendation of Claude (claude.ai chat assistant), not the Claude Code
agent. The Claude Code agent gave no recommendation; the entry above says
"Recommendation: none" for that reason.
**Date decided:** 2026-11-06, by the researcher in session
**Built [CC], 2026-11-06:** `docs/limitations.md` L20 (statement from the researcher's
reasoning; severity left for the researcher).
**Built [CC], 2026-11-06:** `run_rq1` writes `obs_outside_ci` and prints "observed
outside CI", so the footnote's cells come from the script. At d768723 it marks the same 3
cells.

---

## DH2027 paper — matched-dish comparison and Figure 1 size (2026-11-23)

**Matched-dish comparison deferred — DECIDED 2026-11-23** (researcher's words):
"Matched-dish comparison deferred: exact-name overlap is 0 because of web taglines and PDF
extraction errors; fuzzy matching rules to be decided for the full paper."
- **Evidence:** exact match of `recipes.name_th` (NFC, all whitespace removed) between the
  144 official and 83 commercial recipes in RQ1's analysed sets: 0 within each of the four
  regions, 0 across regions (read-only check on `data/processed/*.parquet`, 2026-11-23).
- **Options presented:** (a) accept 0 and reword §7, (b) match after stripping taglines,
  (c) keep the §7 sentence as a plan. Chosen: (a). §7 now reads "separating the two is a
  task for the full paper."

**Figure 1 shows the top 25 ingredients — DECIDED 2026-11-23** (researcher). Same
variance-based selection, top 25 instead of 60; caption updated to "the 25 most variable
ingredients".
- **Options presented:** top 20 or top 25 (both subsets of the 60; all seven ingredients
  named in §5's Northeast sentence appear in both). Chosen: 25, which keeps fermented
  fish sauce and MSG.
- **Built [CC]:** `scripts/make_figure6.py` `REGION_TOP_N = 25` (region default; the
  province figure keeps `TOP_N` = 60). `render_paired` now places the region names a fixed
  19.6 pt above the axes instead of 2.6 rows, which put them off the page at 25 rows.

---

## Note — CLAUDE.md §7.2 states two different dedup Jaccard thresholds
**Date:** 2026-09-12
**This is not a gate.** It is a documentation discrepancy found while building
`src/clean/dedupe.py`'s similarity primitives, not a judgment call this session made.

§7.2's own summary sentence: "deduplicate on ingredient-set Jaccard > **0.9**." Three
lines later, the paragraph headed "Dedupe detail worth keeping from the v2 prompts":
"exact `content_hash` first, then Jaccard > **0.85** on canonical ingredient sets **and**
fuzzy title ratio > 0.8 -> flagged for review." Both read as the same check — an
ingredient-set Jaccard threshold for flagging duplicate recipes — with two different
numbers three lines apart in the same section.

**Not resolved here.** `src/clean/dedupe.py` implements `jaccard_similarity()` and
`title_similarity()` as pure functions with no threshold baked in; callers supply
whichever number they intend. Picking 0.85 or 0.9 as "the" project threshold is the
researcher's call — this note exists so it is made deliberately rather than by whichever
number a future reader (or agent) happens to copy first.
- 2026-09-19: Moved dev environment to Dad's Mac
- 2026-09-19: Migration 015 (register) was first applied after 201 dcp_food recipes were already loaded. Backfilled all 201 as 'official', derived from source (dcp_food = food.culture.go.th), not guessed. NOT NULL enforced after backfill so any non-dcp_food row fails loudly. Migrations 016–021 applied the same day.
- 2026-09-19: Backups stay on this Mac only for now (data/exports/, gitignored), per the Makefile rule that the parsed corpus never leaves the machine. Accepted risk: the laptop is a single point of failure (Bible §13). Revisit before fieldwork data arrives. dump_db.sh/restore_db.sh now run pg_dump/psql inside the db container (version-matched, no host install, no password printed). Restore verified: 201 official recipes.
