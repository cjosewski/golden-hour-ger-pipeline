# Golden Hour — GER Casualty-Archetype Pipeline

My submission for **Assignment #6 (Generator → Evaluator → Refiner with a
Circuit Breaker)** in ELVTR's *Multi-Agent AI for Game Development* course. It
generates **casualty archetype rows** for my capstone game, **Golden Hour**, and
enforces one rule taken from that game's own design documents —
[`triage-system.md`](knowledge_base/triage-system.md) § Formulas →
Ground-Truth Category Derivation: *a row's declared SALT triage category must
equal the category derived from that row's own authored vitals.*

**Golden Hour** is a single-player VR serious game (Unreal Engine 5.8, PC
VR/OpenXR, Quest 3 via wireless streaming) training EMS/paramedic trainees to
triage, treat and extract casualties from a mass-casualty incident. Every
casualty is backed by the open-source **Pulse Physiology Engine**, so a
casualty's face, breathing and behaviour are a *live clinical readout* rather
than scripted animation.

## Rubric map

| Criterion | Where it is satisfied |
|---|---|
| **Working Pipeline** | [`orchestrate.py`](pipeline/orchestrate.py) runs the full loop with the circuit breaker and writes every artifact. `--offline`: 7 requests, 6 accepted, 1 escalated, 13 drafts, breaker tripped on the designed unfixable item. `--selftest`: 98/98, including two runs driven into a temp directory that prove an escalated row never reaches the CSV and that the run-level breaker actually stops a run, and two more that drive the per-call usage ledger through the same real loop. **Live against `claude-sonnet-4-5`**: 7 requested, 5 accepted, 2 escalated, 16 drafts, 16 role calls, breaker tripped on the no-progress policy — same code path, no fixtures ([`output-live/`](output-live)). |
| **Evaluator Quality** | [`salt.py`](pipeline/salt.py) + [`evaluator.py`](pipeline/evaluator.py) are pure Python, zero LLM — the rule is a decision tree written down in a GDD, so it is decidable, and asking a model would trade a guaranteed answer for a probabilistic one. Four rule families, each with a real catch quoted under *What the pipeline caught*, plus an escalation — and each with a second, independent catch against live model output under *What the live run caught*, including a row-key collision with the shipped table that no clinical review would have flagged. Every rule names its authority: a `knowledge_base/` file and section where a document publishes it, and an explicit "physiological invariant" or engine-behaviour label where none does — never blurred. The exception is `GEN_INVALID_JSON`, not a content rule but the synthetic violation a malformed role reply becomes so the loop can retry it; it cites `pipeline/schema.py`. |
| **Game Connection** | The content type is the real `DT_CasualtyArchetypes`, whose header the generated CSV reproduces byte-for-byte (self-test 15a derives both sides from the same source rather than comparing two typed-out numbers), shipped with the sibling notes file the project's own data rule requires. The gap is evidenced, the rule is quoted from `triage-system.md`, the field semantics and vitals gate come from the project's schema decision record, the schema itself tracks the live struct's 2026-08-17 growth (see [Schema growth](#schema-growth-the-verb-12-stabilization-gate)), and the single escalation lands on the game's live `[To be designed]` open question. |
| **ReadMe** | This file: the game, zero-credential commands up front, the verbatim declaration with its provenance caveat, the three bugs this found in my own evaluator, the evidenced gap, the rule with file and section, the diagram, real quoted findings, and an explicit verified-vs-not section. |

## How to run

Prerequisites: [uv](https://docs.astral.sh/uv/), and an Anthropic API key for
the live run only. The repo commits `.python-version`, so `uv sync`
deterministically selects Python 3.13 — downloading it if needed, since the
system default here is 3.14.

Windows PowerShell:

```powershell
git clone <this-repo-url>
cd golden-hour-ger-pipeline
uv sync

# Offline — no API key needed, nothing leaves the machine. Grade these two:
uv run python -m pipeline --selftest     # 98 assertions: SALT truth table, rules, breaker, prompts, CSV contract, usage ledger
uv run python -m pipeline --offline      # full GER loop with deterministic fixtures

# Live run — EXECUTED 2026-08-18 against `claude-sonnet-4-5`; see "What the live run
# caught". --out keeps it clear of the committed offline artifacts, which the
# sections below quote by count and line. Grade --offline if you have no key.
$env:ANTHROPIC_API_KEY = "sk-ant-your-key"
uv run python -m pipeline --out output-live
```

`--max-attempts N` overrides the breaker's per-item refine budget; `--out DIR`
overrides the output directory. The API key is read from the process
environment only, never committed — `.env` is gitignored and `.env.example`
documents the two variables.

**Offline mode is a deterministic harness for CI and graders, not a second
pipeline.** Only the two LLM roles are substituted; the SALT derivation, the
evaluator and the circuit breaker are the same production code in both modes.
The offline drafts are hand-designed to break specific rules so the loop can be
observed working with no credentials. Nothing in an offline run is evidence
about how a model behaves.

## Pre-Build Declaration

Committed verbatim as
[`PRE_BUILD_DECLARATION.txt`](PRE_BUILD_DECLARATION.txt). I wrote it before any
pipeline code — though this repo's history begins with a single import commit
containing the declaration and the pipeline together, so nothing here *proves*
that ordering. It is my word, and it reads as a prediction the run below either
did or did not confirm:

> Game: Golden Hour — VR mass-casualty triage trainer (Unreal 5.8).
>
> 1. Content type: casualty archetype rows for DT_CasualtyArchetypes — the
> 23-field rows defining each casualty's injury, Pulse patient file, starting
> vitals, and assessment thresholds. The POC needs 5–15 (casualty-model.md);
> one is hand-authored today.
>
> 2. GDD rule: triage-system.md, derive_salt_category — ground-truth SALT
> category is derived from breathing, command response, peripheral pulse,
> respiratory distress (RR>30) and hemorrhage control, never author-placed.
> A row's declared category must equal the category its own vitals derive.
>
> 3. Failure: a row with RR 34, SBP 68, unresponsive, uncontrolled bleed,
> labeled Delayed/Yellow. Valid CSV, imports clean, looks plausible. In play
> the trainee correctly calls Red; scoring-and-debrief.md grades that call
> against Yellow ground truth and tells a competent trainee they
> over-triaged. The bug is invisible until debrief blames the student.

One clarification on point 3, now that
[`scoring-and-debrief.md`](knowledge_base/scoring-and-debrief.md) is shipped
here and can be checked. It establishes the consequence — it logs "triage
accuracy vs. ground truth", scores "under-triage (<5%) and over-triage (<50%)
rates", and names `triage-system.md`'s ground-truth data as its input. What it
does **not** contain is the arithmetic: its Formulas section is
`[To be designed]`. The mechanism by which a wrong ground truth reaches the
trainee is specified; the exact penalty is not designed yet.

A clarification on point 1, similarly left in place rather than edited into
the quote above. "23-field rows" was accurate the day this was written — the
game repo's `F_CasualtyArchetypeRow` struct as VERB-01/VERB-02 built it. On
2026-08-17, VERB-12 (the stabilization gate) added five more fields on top of
that, unrelated to the graded SALT rule: `pipeline/schema.py`'s
`ArchetypeRow` and this repo's exemplar CSV now carry 28 authored fields, not
23 — see `knowledge_base/casualty-archetype-schema.md` § Addendum 2026-08-17
for the field list, and [Schema growth: the VERB-12 stabilization
gate](#schema-growth-the-verb-12-stabilization-gate) below for what changed
in this pipeline to track it. The declaration's own text is left untouched as
the historical prediction it is; this paragraph is the update.

## Did it catch something I would have missed? Yes — three times, in my own evaluator

A false positive that would have corrupted the game's data, a hole in the graded
rule itself, and two derivations no test could see.

**1. A false positive on a dead casualty's blood pressure.** The first offline
run escalated `blast_apnea_black` on `R2_BP_ORDER`. That was a bug in my rule,
not a bad row: it required `InitialDiastolicBP < InitialSystolicBP`, and a
casualty in cardiac arrest correctly has a blood pressure of 0/0. Left in, it
would have pushed authors into inventing a blood pressure for a dead casualty —
the pipeline producing the kind of wrong data it exists to prevent. The rule now
applies only where a pulse pressure exists, while still rejecting the genuinely
impossible case (a diastolic with no systolic). Self-test cases 6b–6d guard both
directions.

**2. A hole in the graded rule itself.** The derivation read the five `Initial*`
vitals without checking `bApplyInitialVitalsOverride` — the gate deciding
whether those vitals apply at all, whose documented default is `false`. A row
with the gate off had its ground truth derived from numbers it declared inert,
and passed every rule. The generator prompt embeds that schema table verbatim,
so a live model is steered straight at the broken combination.
`R1_VITALS_GATE_OFF` now catches it (self-test section 11).

**3. Two derivations no test could see.** A mutation battery against
[`salt.py`](pipeline/salt.py) found that inverting the peripheral-pulse
comparison, and tightening the consciousness comparison off its boundary, both
survived the entire suite: no case existed where either derivation was the only
thing deciding the answer. Self-test section 12 adds those cases; both mutations
now fail.

Recorded rather than quietly fixed, because "the evaluator was wrong" is a
finding worth keeping.

## The content gap this fills

`DT_CasualtyArchetypes` defines every casualty in the scenario — which Pulse
patient file it initialises from, its starting vitals, its bleeding insult, and
the per-casualty threshold bands the assessment verbs read. It is the spine of
the scenario's content, and **it has exactly one row today**, copied here as
[`DT_CasualtyArchetypes.exemplar.csv`](knowledge_base/DT_CasualtyArchetypes.exemplar.csv).
[`casualty-model.md`](knowledge_base/casualty-model.md) states the target twice
("a hand-managed pool of ~5–15 full-fidelity casualty archetypes"; "Casualty
pool size (POC) | 5–15 archetypes"). So the gap is measured, not asserted: **one
row exists, five to fifteen are needed.** The offline run adds **6 rows
alongside** that one — not replacing it — for a pool of 7, and as of
2026-08-23 that is no longer only an offline-run count: a live run's 6
accepted rows are in the game's live table alongside the hand-authored one,
for a real pool of 7 — see
[Assignment #10 — recorded live run](#assignment-10--recorded-live-run).

Unreal keys DataTable rows by `Name`, so a generated row reusing an existing key
silently overwrites it on import. The run therefore seeds the evaluator's
duplicate check from the live table, and the regeneration control ships as
`Casualty_IED_LegHemorrhage_T1_Gen`.

## The rule the evaluator enforces

Golden Hour never stores a triage category as data.
[`triage-system.md`](knowledge_base/triage-system.md) § Summary: "Every casualty
carries a **ground-truth triage category** derived live from their Pulse
physiology state — not a static, author-placed tag". The derivation is in
§ Detailed Design → Core Rules → rule 2, and again in § Formulas:

> 2. **Breathing check after airway opened**: if the casualty is not breathing
>    even after airway repositioning, category = **Dead (Black)**. Stop.
> 3. If breathing, the trainee (via examine verbs) checks four things:
>    (a) obeys commands or shows purposeful movement, (b) peripheral pulse
>    present, (c) not in respiratory distress, (d) major hemorrhage controlled.
> 4. **All four true** → check for minor-injuries-only: if yes, category =
>    **Minimal (Green)**; if no (injured but stable), category = **Delayed
>    (Yellow)**.
> 5. **Any of the four false** → apply the resource-availability check ...
>    likely to survive given currently available resources? If yes, category =
>    **Immediate (Red)**; if no, category = **Expectant (Gray)**.

Note question **(c)**. The GDD's variable table flags `respiratory_distress` as
"SALT question (c) — inverted in the formula (question asks 'NOT in distress')".
That inversion is the most dangerous transcription error available here —
dropping it grades a tachypneic casualty as Yellow. Self-test case 3 guards it.

Because the row has no category column, an author's belief about what a casualty
"is" lives only in their head — until it silently disagrees with the vitals they
typed. [`salt.py`](pipeline/salt.py) transcribes the decision tree with every
branch citing its GDD line; [`evaluator.py`](pipeline/evaluator.py) derives the
seven SALT inputs from each row's own numbers and compares.

Consciousness is not a column either, and that one is worth stating outright
because it is the *sole* input to question (a).
[`casualty-archetype-schema.md`](knowledge_base/casualty-archetype-schema.md)
§ Group 1 leaves it off the row on purpose — consciousness is a physiology
**output** of the Pulse pipeline, and "carrying them here would misrepresent
them as authored config when they are computed state". So it travels as
authoring intent beside the declared category, never as shipped data, and the
generated notes file lists it as one of the five deliberate non-columns the file
enumerates — each with its own documented reason — rather than leaving a reader
to assume any of them was forgotten. That count is derived from the model rather
than typed into the prose, and self-test cases 22e/22f fail if the file's stated
number stops matching the fields it describes.

One gate sits in front of all of it.
[`casualty-archetype-schema.md`](knowledge_base/casualty-archetype-schema.md)
§ Group 1 makes `bApplyInitialVitalsOverride` the switch over the five
`Initial*` fields — "when true, the five `Initial*` fields below are applied
over the patient file's own baseline at spawn; when false, the patient file's
built-in baseline stands untouched" — and defaults it to `false`. A row with the
gate off declares its own vitals inert, so `R1_VITALS_GATE_OFF` fires and the
derivation is not run.

## Architecture

Committed standalone as [`architecture.mmd`](architecture.mmd); self-test case
15b asserts this embedded copy is identical to it.

```mermaid
flowchart TD
    KB[("knowledge_base/ — copied in, self-contained<br/><b>Read at runtime:</b> casualty-archetype-schema.md<br/>(Group 1-7 field spec) + the real one-row<br/>DT_CasualtyArchetypes CSV<br/><b>Shipped as cited authority:</b> 7 further GDD<br/>and data-rule documents")]
    REQ["requests.py<br/>(7 archetype requests<br/>spanning the SALT space)"]

    subgraph GEN["Generate (generator.py)"]
        G["Generator role<br/>(anthropic SDK / offline fixture)<br/>exemplar row + field-group semantics<br/>+ clinical brief<br/><b>NO SALT rule in this prompt</b>"]
    end

    subgraph EVAL["Evaluate — pure Python, ZERO LLM"]
        DERIVE["derive_inputs_from_row<br/>(row vitals + thresholds<br/>-> 7 SALT booleans)<br/>gated on bApplyInitialVitalsOverride"]
        SALT["salt.py<br/>derive_salt_category<br/>(triage-system.md Core Rule 2)"]
        RULES["evaluator.py<br/>R1 SALT coherence<br/>R2 tuning-knob bands<br/>R3 placeholder label<br/>R4 schema integrity<br/><i>names each authority as a literal;<br/>opens no knowledge_base file</i>"]
        DERIVE --> SALT
        SALT --> RULES
    end

    subgraph REF["Refine (refiner.py)"]
        R["Refiner role<br/>(anthropic SDK / offline fixture)<br/>failing item + violations only<br/><b>derived category redacted</b><br/><b>request brief withheld</b>"]
    end

    subgraph CB["Circuit Breaker (breaker.py)"]
        ITEM["should_trip<br/>1. attempts >= MAX_REFINE_ATTEMPTS<br/>2. no progress (same codes twice)<br/>3. regression (violations grew)"]
        RUN["RunBreaker.should_abort_run<br/>escalation ratio > 50%<br/>after 2+ completed items"]
    end

    KB -->|"exemplar row + field-group excerpt"| G
    REQ --> G
    G -->|"draft item"| DERIVE
    G -.->|"unparseable reply -><br/>synthetic GEN_INVALID_JSON,<br/>retry the same role"| ITEM
    R -.->|"unparseable reply -><br/>synthetic GEN_INVALID_JSON,<br/>retry the same role"| ITEM

    RULES -->|"passed"| ACCEPT{{"Accept"}}
    RULES -->|"violations"| ITEM
    ITEM -->|"no trip"| R
    R -->|"revised item"| DERIVE
    ITEM -->|"TRIP"| ESC{{"Escalate<br/>(never written to the CSV)"}}

    ACCEPT --> RUN
    ESC --> RUN
    RUN -->|"abort"| STOP["Stop the run loudly —<br/>a prompt/model/rule problem<br/>for a human"]

    ACCEPT --> WRITE
    ESC --> WRITE
    STOP --> WRITE
    WRITE[["write_outputs — runs in a finally,<br/>so a run that dies mid-way still<br/>ships everything completed"]]

    WRITE --> CSV[("output/DT_CasualtyArchetypes.generated.csv<br/>accepted rows only, header identical to the exemplar")]
    WRITE --> NOTES[("output/DT_CasualtyArchetypes.generated.notes.md<br/>the CSV's sibling notes file — placeholder<br/>labelling and per-row provenance the<br/>columns cannot carry")]
    WRITE --> JSON[("output/archetypes.json<br/>rows + triage_intent")]
    WRITE -->|"every draft, every finding"| LOG[("output/ger_log.md")]
    WRITE --> ESCFILE[("output/escalations/&lt;key&gt;.md<br/>trip reason + attempt history<br/>+ the decision a human must make")]
    WRITE --> SUMMARY[("output/run_summary.json")]

    CSV --> GAME["Golden Hour (UE 5.8)<br/>DT_CasualtyArchetypes<br/>casualty archetype rows"]
    NOTES -.->|"provenance travels with the file"| GAME
```

### The one design choice that makes this pipeline produce evidence

**The generator is never shown the SALT rule** — not the decision tree, not the
derivation table, not the R1 rule text. Assignment #4 of this course taught me
this the hard way: I gave both roles the consistency rules, the generator
self-censored, every item passed, and the graded evidence came back as an empty
log. A second reason sits on top of that one: the generator stands in for a
human content author, who pictures the injury, types plausible vitals and
declares the category their intuition suggests rather than running a decision
tree field by field — and the bug this pipeline catches *is generated by that
intuitive process*.

The refiner is constrained the other way: it gets the violations but **not** the
derived category, which the evaluator's own detail does name for the human
reading the log. Told the answer, the loop would prove only that the pipeline
can copy a string, no item would ever be genuinely unfixable, and the breaker
would be unreachable. The refiner also never receives the request brief — the
boundary that makes the escalation below unresolvable.

Both constraints are written down as rationale in
[`prompts.py`](pipeline/prompts.py), and both are now *enforced* rather than
merely explained. Self-test **24** builds the generator prompt for all seven
requests and fails if any of them carries a fingerprint of the decision tree,
the derivation table or the R1 rule; self-test **4d** builds the refiner prompt
from a real failing item and fails if the derived category survives into it.
Before 24 existed, the claim in bold above was a comment and my word: one added
citation in the schema excerpt the prompt slices, or one helpful edit to a
brief, would have quietly reproduced the Assignment #4 outcome — and it would
have announced itself as every item passing first time, which reads like
success.

## What it produces

| File | Contents |
|---|---|
| [`DT_CasualtyArchetypes.generated.csv`](output/DT_CasualtyArchetypes.generated.csv) | Accepted rows only, header byte-identical to the exemplar (self-test 15a derives both sides from the same source rather than comparing two typed-out numbers), directly importable. Its columns are the row struct's authored fields plus the `Name` key column Unreal supplies for every DataTable |
| [`DT_CasualtyArchetypes.generated.notes.md`](output/DT_CasualtyArchetypes.generated.notes.md) | The CSV's sibling notes file: per-row placeholder labelling, declared vs derived category, and what the run refused to ship. Required by [`data-files.md`](knowledge_base/data-files.md) § Carve-out — Unreal's CSV importer has no comment syntax, so provenance goes in a sibling `<Name>.notes.md`, never inline |
| [`archetypes.json`](output/archetypes.json) | Full accepted records, including the `triage_intent` the CSV cannot carry |
| [`ger_log.md`](output/ger_log.md) | Per item, per attempt: the draft, every violation with its authority, **what each refine actually changed**, the verdict |
| [`escalations/<key>.md`](output/escalations/severe_tbi_expectant.md) | Per tripped item: the trip reason, the attempt history, the decision a human has to make |
| [`run_summary.json`](output/run_summary.json) | Counts: requested, accepted, escalated, attempts, role calls, mode, model, plus the actual API usage totals below |
| `usage.json` | The per-call ledger `run_summary.json`'s usage totals are derived from — see [Usage ledger and actual run cost](#usage-ledger-and-actual-run-cost) |

The same seven artifacts are written for every run. [`output/`](output) holds
the deterministic offline run a grader can reproduce with no API key;
[`output-live/`](output-live) holds the live run against a real model. Both are
committed, and neither overwrites the other. `usage.json` and the four
usage/cost fields on `run_summary.json` are new; the `output/` and
`output-live/` snapshots committed here predate that addition; re-running
either mode regenerates them with it.

All are written from a `finally`, so a run that dies part-way still ships
everything that completed. An escalated row is **never** written to the CSV: a
row the pipeline knows is incoherent is worse than a missing row, because it
imports cleanly, looks plausible, and silently supplies the wrong ground truth
to scoring. Self-test section 22 drives that end to end and reads the CSV back
to prove it.

## Usage ledger and actual run cost

Every live Generator/Refiner call records its own `usage.input_tokens` and
`usage.output_tokens` straight off the Anthropic response — plus which role
made the call, which archetype request it was for, and which attempt number —
onto a per-run ledger ([`pipeline/usage.py`](pipeline/usage.py)). The ledger
is written to `usage.json` next to `run_summary.json`, and the same four
totals (`total_input_tokens`, `total_output_tokens`, `api_call_count`,
`estimated_cost_usd`) are folded into `run_summary.json` itself, so either
file carries the same numbers — self-test 26f drives a real run and checks
the two files agree.

`estimated_cost_usd` is priced from a `PRICING` table keyed by model id. For
`claude-sonnet-4-5` that is $3.00 per 1M input tokens and $15.00 per 1M
output tokens — the standard (non-batch) tier published at
[docs.claude.com/en/docs/about-claude/pricing](https://docs.claude.com/en/docs/about-claude/pricing).
A model with no `PRICING` entry never crashes the run: `estimated_cost_usd`
comes back `null`, a `cost_warnings` line names the unpriced model, and every
other field in both files is still written normally.

`--offline` and `--selftest` make no API calls, so their ledger is always
empty, `api_call_count` is `0`, both token totals are `0`, and
`estimated_cost_usd` is `0.0` rather than `null` — a run that made zero calls
has an actual cost of exactly zero dollars, which is different from a run
whose cost is unknown. This is the "actual run cost" ELVTR Assignment #10
asks for: read off the real usage this specific run recorded, not a
hypothesis applied after the fact.

## Schema growth: the VERB-12 stabilization gate

The game repo's `F_CasualtyArchetypeRow` struct grew on 2026-08-17, after
this repo's Pre-Build Declaration was written. VERB-12 — a stabilization
gate that auto-ends the scenario once a treated casualty's vitals hold
steady for a while — added five fields on top of the 23 the declaration
names: `StabilizedHeartRateMinBpm`, `StabilizedHeartRateMaxBpm`,
`StabilizedRespirationRateMinBpm`, `StabilizedRespirationRateMaxBpm` (all
four float, same type family as every other Bpm field on the row) and
`StabilizedHoldSimSteps` (integer — a simulation-step count, not a
physiological reading). They are appended after `CasualtyCharacterAssetPath`,
not inserted earlier in the row — verified against the game repo's own
build-spec pin-index evidence, not assumed; see
[`knowledge_base/casualty-archetype-schema.md`](knowledge_base/casualty-archetype-schema.md)
§ Addendum 2026-08-17 for the full field list, the field-order evidence, and
a same-day type-correction defect (one field briefly landed as Boolean
instead of Float) this addendum also records.

`pipeline/schema.py`'s `ArchetypeRow`, the exemplar CSV, the offline
fixtures and the live generator prompt all carry the five new fields now.
The evaluator adds three deterministic rules under the R2 family —
`R2_STABILIZED_HR_BAND`, `R2_STABILIZED_RR_BAND` (each: Min strictly below
Max, both bounds inside a documented safe range) and
`R2_STABILIZED_HOLD_STEPS_RANGE` (a positive integer inside its own safe
range) — self-test section 27. No `knowledge_base/` document yet publishes a
*safe range* for these three quantities the way `triage-system.md` and
`treatment-interventions.md` do for the pre-existing tuning knobs; the ranges
these rules check are this pipeline's own guard-rail bounds, recorded as
such in the same addendum rather than attributed to a GDD that has not
spoken on them.

**Two things this repo's own committed evidence does not yet reflect.**
[`output/`](output) and [`output-live/`](output-live) predate this schema
growth — both still show the pre-VERB-12, 24-column shape, because neither
is touched by this change (the same rule that protects `usage.json`'s
addition in the section above). Re-running either mode regenerates them at
the current 29-column shape. Second: the addendum documenting this growth
currently exists only in this repo's `knowledge_base/` copy of the schema
decision record, not yet in the game repo's own
`production/decisions/2026-07-24-casualty-archetype-schema.md` — this
repo's own "copied verbatim from the game repo" claim (see
[Repo layout](#repo-layout)) is accurate for everything written before
2026-08-17 and not yet accurate for this addendum; mirroring it back to the
game repo is unfinished follow-up, not silently skipped.

## What the pipeline caught

`uv run python -m pipeline --offline` → **7 requested, 6 accepted, 1 escalated,
13 drafts evaluated, 13 role calls** ([`run_summary.json`](output/run_summary.json)).
Quotes below are copied from [`ger_log.md`](output/ger_log.md) as generated.

**The headline is in the data:** the seven requests span all five SALT
categories; one generates cleanly and five are repaired on a single refine; the
one that escalates is the Gray/Expectant casualty — precisely the category
`triage-system.md` § Formulas still flags `[To be designed]`, with no resource
model behind it. **The pipeline's only failure is the game's own open
question.**

> **That sentence is true of the fixtures and is not a claim about any model.**
> The live run below escalated two different rows and *accepted* this one — see
> [What the live run caught](#what-the-live-run-caught).

**1. The Pre-Build Declaration's own failure, caught (`abdominal_evisceration`).**
`R1_SALT_MISMATCH` on the first evaluation. The draft declared **Yellow** with
RR 34 (distress threshold 30), BP 68/44 (pulse-absent below 70), consciousness
0.15 (altered below 0.5), hemorrhage insult 0.45. The evaluator derived **Red**:

> Found: DeclaredCategory is Yellow. The category derived from this row's own
> vitals is Red, which disagrees with the declaration. Evidence: these SALT
> questions resolved false: (a) obeys commands or shows purposeful movement;
> (b) peripheral pulse present; (c) not in respiratory distress; (d) major
> hemorrhage controlled.

Exactly the row the declaration predicted: valid CSV, imports clean, looks
plausible, and would have told a trainee who correctly called Red that they
over-triaged. The refiner corrected the **vitals** rather than the declaration —
right here, because the brief describes a casualty "awake and tracking you",
whose "pulse is present at the wrist", carrying a wound that "is not actively
pouring blood right now". The log records what changed
(`InitialRespirationRateBpm 34 → 18; InitialSystolicBP 68 → 106;
HemorrhageInsultMagnitude01 0.45 → 0; InitialConsciousness01 0.15 → 0.8`, among
others). Accepted after one refine.

**2. Unlabelled invented clinical values (`ambulatory_lac_forearm`).**
`R3_MISSING_PLACEHOLDER_LABEL`. Every vital on a generated row is invented, and
`casualty-archetype-schema.md` requires the "clinically plausible placeholder —
SME validation pending" label wherever such a value is surfaced; without it a
reader mistakes generated numbers for validated clinical data.

**3. A tuning knob outside its published safe range (`tension_pneumo_chest`).**
`R2_TOURNIQUET_WINDOW_BAND` — "TourniquetPassWindowSeconds is 240, outside the
documented safe range 60–180", per
[`treatment-interventions.md`](knowledge_base/treatment-interventions.md)
§ Tuning Knobs. The log shows the repair as `240 → 120`.

**4. An asset path that resolves in the editor and fails in the shipped build
(`flash_burn_forearms`).** `R4_BAD_ASSET_PATH`: written as
`Content/GoldenHour/...`, where the file sits on disk, rather than
`/Game/GoldenHour/...`, which is how Unreal addresses it. Same asset, and only
the second one loads. Per `casualty-archetype-schema.md` this field is "a plain
string nothing type-checks, breaking silently and surfacing only in a packaged
build" — the worst possible time to find out.

**5. An incoherent Dead declaration (`blast_apnea_black`).**
`R1_BLACK_CONTRADICTION`: declared Black while authoring
`bSurvivableWithResources = True`. The Black branch stops before that flag is
consulted, so a true value contradicts the declaration.

Findings 2 to 5 were each fixed on the first refine.

**6. The circuit breaker tripped and escalated (`severe_tbi_expectant`).** The
one item the refiner could not resolve — and escalation is the correct outcome,
not a failure. The draft declared **Gray** while authoring
`bSurvivableWithResources = True`, which derives **Red**. The refiner returned a
semantically-equivalent draft (the log's change line shows the only difference:
the authoring note gained a sentence), so the breaker fired on no-progress.

Not because the answer is unknowable. It is in the request brief — this casualty
"cannot be saved with the resources actually available", so setting
`bSurvivableWithResources` to false derives the intended Gray and passes. The
refiner never sees that sentence: it gets the failing row and the violations,
nothing else, so the fact deciding this Immediate-versus-Expectant split is
outside its information set by construction. Behind that boundary is a second
wall, which is why this is the right item to escalate rather than a contrived
one: a refiner reasoning from the knowledge base alone would find nothing to
reason *from*. `triage-system.md` § Formulas flags `survivable_with_resources`
**[To be designed]** — "Do not hardcode this as always-true; it needs an
explicit design decision before the Expectant category can be authored
honestly." The [escalation report](output/escalations/severe_tbi_expectant.md)
says exactly that and names the decision to make. The row was kept out of the
CSV.

**7. The control passed first time (`ied_leg_hemorrhage_t1`).** The row closest
to the existing hand-authored casualty raised zero violations on its first draft
— evidence the evaluator is not simply failing everything.

That is at least one real catch from each of the four rule families, five
successful refines, and one escalation.

## What the live run caught

`uv run python -m pipeline --out output-live` → **7 requested, 5 accepted, 2
escalated, 16 drafts evaluated, 16 role calls** (7 generator + 9 refiner)
([`run_summary.json`](output-live/run_summary.json)). Model
`claude-sonnet-4-5`, run `2026-08-18T01:32:09Z`. Quotes below are copied from
[`ger_log.md`](output-live/ger_log.md) as generated, and every count in this
section is read out of those artifacts rather than typed.

A real model, with no fixture anywhere in the loop. It is reported *beside*
the offline run rather than in place of it: [`output/`](output) is untouched,
so every count and quote in the sections above still describes the file it
cites.

**The live run does not reproduce the offline headline, and that is the most
useful thing in it.** Offline, the only escalation is the Gray/Expectant
casualty and the story is *"the pipeline's only failure is the game's own open
question."* Live, that casualty was **accepted** after one refine, and both
escalations landed somewhere else entirely. Offline, `ied_leg_hemorrhage_t1`
is the clean control that passes first time; live, it is the row that tried to
overwrite existing game content. The fixtures were honest about the *loop*.
They were never evidence about a *model* — which is what the offline section
says of itself, and what this run now demonstrates rather than asserts.

**1. First-pass acceptances: 0 of 7.** Every item took at least one refine.
The verified-vs-not section used to pose this as the open question a live run
would settle — *how many pass first time with no SALT rule in their prompt* —
because a generator that never erred would make the evaluator decorative. The
answer is none of them, and they did not all break the same rule.

**2. The best catch of the run: a row key that would have silently destroyed
live game content (`ied_leg_hemorrhage_t1`, `R4_DUPLICATE_NAME`).** The
generator named its row `Casualty_IED_LegHemorrhage_T1` — which is *already
the row key in the shipped table*:

> Row name 'Casualty_IED_LegHemorrhage_T1' is already taken — either by a row
> accepted earlier in this run, or by the row already in the live table. Unreal
> keys DataTable rows by Name; a duplicate silently overwrites the earlier row
> on import.

Nothing about that row is clinically wrong, so a clinical reviewer would have
passed it, and the CSV imports without a warning. It is precisely the failure
a human reviewing generated content is worst at seeing and a mechanical check
is best at. The refiner renamed it to `Casualty_IED_FemoralHemorrhage_T1_Red`
and the row was accepted.

**3. Both escalations are the same misconception reached by two different
wrong routes — and the evaluator refused both.** [`salt.py`](pipeline/salt.py)
derives criterion (d) as `HemorrhageInsultMagnitude01 <= 0.0`, because a row
describes the casualty **at spawn, before any treatment**: at spawn, any
nonzero bleed is by definition not yet controlled. Both drafts assumed instead
that a *small* bleed counts as controlled, and each refine chain then chased
that assumption instead of the row:

- **`ambulatory_lac_forearm`** (declared Green, derived Red) went after
  `HemorrhageControlledFlowThreshold`, raising it 10 → 50 → 150 mL/min — a field
  the derivation never reads. By the third attempt it had written the intent
  into the row itself: *"HemorrhageControlledFlowThreshold raised to 150.0 mL/min
  to ensure SALT major hemorrhage controlled criterion (d) resolves true for
  Green category derivation."* That is a draft openly optimising for the checker
  rather than for the casualty, and the checker did not move.
- **`abdominal_evisceration`** (declared Yellow, derived Red) went after the
  right field and still could not land it, walking `HemorrhageInsultMagnitude01`
  0.35 → 0.25 → 0.05 — asymptotic toward a threshold that is exactly `0.0`.

Neither is resolvable from inside the loop **by construction**. The Refiner
receives the failing row and the violations against it, never the request
brief (the prompt-isolation boundary documented in
[`prompts.py`](pipeline/prompts.py)), so it cannot know that the forearm ooze
the brief calls *"essentially stopped"* should be authored as a bleed of
exactly zero. That boundary is what makes the circuit breaker reachable rather
than decorative, and this is the first evidence that a real model reaches it —
not only a fixture built to.

**4. The provenance rule fired on all 7 items
(`R3_MISSING_PLACEHOLDER_LABEL`), and the refiner fixed all 7.** The model
always volunteered *some* provenance disclaimer and never the required one —
"requiring SME validation", "vitals pending SME validation", "pending SME
validation" — where R3 looks for the phrase `SME validation pending`. It is
the least clinically interesting catch in the run and the most consistent one:
unlabelled placeholders are exactly what reaches a designer looking like
validated clinical data, and not one draft in 7 shipped the label unprompted.

**5. `R4_EMPTY_SITE_TAG` on the burn casualty (`flash_burn_forearms`).** With
no hemorrhage to site, the generator left `HemorrhageSiteTag` blank. Per Group
2 of the schema record that field "drives which limb's wound visual and
tourniquet snap volume are active on BP_Casualty", so blank ships a casualty
with no wound visual and nowhere to apply a tourniquet. The refiner set it to
`None` — Unreal's own spelling for an empty `name`, not a stray string.
`R2_TOURNIQUET_WINDOW_BAND` fired on 3 items, with windows of 600s, 300s and
0s against a documented 60–180 band.

**6. The breaker tripped on the policy it was designed for, and the run-level
breaker correctly did not fire.** Both escalations tripped the *no-progress*
policy — the same rule breaking on two consecutive attempts — not the attempt
budget. That is the distinction the breaker exists to make: an item the
refiner is genuinely converging on gets its budget; an item it is circling
does not. At 2 of 7 escalated (29%), the run-level tolerance of 50% was not
reached, so `run_aborted` is `false` and the 5 good rows shipped. A breaker
that stopped this run would have been wrong, and it didn't.

**What this run still does not show.** It is one run of one model at default
sampling — no claim here is a rate, and nothing in it says how often a model
does any of this. The generated vitals remain clinically plausible
placeholders with SME validation pending; the pipeline checks internal
coherence with the GDD, which is not clinical correctness. This specific
file, `output-live/DT_CasualtyArchetypes.generated.csv`, has still never
been imported into UE 5.8 — a *different* live run's output has, since:
see [Assignment #10 — recorded live run](#assignment-10--recorded-live-run)
below.

## Assignment #10 — recorded live run

A second live run, recorded start to finish and against the current
28-field schema (see
[Schema growth](#schema-growth-the-verb-12-stabilization-gate)) — the first
time the five VERB-12 fields have gone through the live path rather than
only the offline fixtures. One continuous take: the run itself, the
generated CSV, importing it into the Unreal editor, and PIE with a casualty
running a generated row.

**[Watch the recording](https://github.com/cjosewski/golden-hour-ger-pipeline/releases/download/a10-live-run-2026-08-23/golden-hour-a10-pipeline-run.mp4)**
· [release page](https://github.com/cjosewski/golden-hour-ger-pipeline/releases/tag/a10-live-run-2026-08-23)

`uv run python -m pipeline --out output-live-a10` →
[`run_summary.json`](output-live-a10/run_summary.json). Every number below
is quoted from that file and from its sibling
[`usage.json`](output-live-a10/usage.json) — self-test **28** asserts each
one is still present in this section, the same drift guard self-test 15b
already holds on the architecture diagram, so a hand-edit here that drifts
from the committed artifact fails the suite rather than going unnoticed.

- **7 requested, 6 accepted, 1 escalated** — 14 drafts evaluated, 14 role
  calls (7 generator + 7 refiner). The one escalation,
  `abdominal_evisceration`, is the same request key and the same
  criterion-(d) misconception as its A6 escalation above: the refiner chased
  `HemorrhageControlledFlowThreshold` and `HemorrhageInsultMagnitude01`
  toward — but never onto — the exact `0.0` the derivation requires,
  asymptotic across all three attempts (0.25 → 0.05 → 0.05, with the
  threshold itself dropped to 0.01 on the last attempt rather than the
  magnitude reaching zero). Not written to the CSV; see
  [`output-live-a10/escalations/abdominal_evisceration.md`](output-live-a10/escalations/abdominal_evisceration.md).
- **Usage**: **14 API calls**, **57,581 input tokens**, **12,683 output
  tokens**, **$0.362988 estimated cost**. Requested model
  `claude-sonnet-4-5`; the Messages API resolved it to the dated snapshot
  `claude-sonnet-4-5-20250929`, which is what `message.usage` actually
  reports — `PRICING` had to be extended to cover that exact id (the first
  take priced to `null` before that fix, by design: warn, never guess — see
  [Usage ledger and actual run cost](#usage-ledger-and-actual-run-cost)).
- Run at `2026-08-23T19:53:02+00:00`.

**What happened downstream, the same day.** The generated CSV — 29 columns,
`Casualty_IED_LegHemorrhage_T1_v2` and five other accepted rows — was
imported into the game's live `DT_CasualtyArchetypes`, alongside the one
hand-authored row, for a table of 7. The level's casualty (`BP_Gavin`) now
defaults to the generated row `Casualty_IED_LegHemorrhage_T1_v2` rather than
the hand-authored one — not a claim taken on the CSV's word: verified in
PIE, with the live Pulse physiology reporting the row's authored 108 bpm
heart rate (the hand-authored row's value is 71). Playable build:
[golden-hour-demo](https://github.com/cjosewski/golden-hour-demo).

## Repo layout

| Path | Purpose |
|---|---|
| [`knowledge_base/`](knowledge_base) | 9 files copied verbatim from the game repo so this repo is self-contained after a clean clone: 6 GDDs, the schema decision record, the DataTable-source rule, and the real one-row CSV. Two are read at runtime; the rest are shipped as cited authority |
| [`salt.py`](pipeline/salt.py) | The GDD rule as pure functions. Zero LLM. Every branch cites its GDD line |
| [`evaluator.py`](pipeline/evaluator.py) | R1–R4. Zero LLM |
| [`schema.py`](pipeline/schema.py) | Pydantic models; `CSV_COLUMNS` derived from the row model so it cannot drift from the header |
| [`requests.py`](pipeline/requests.py) | The 7 archetype requests spanning the SALT space |
| [`prompts.py`](pipeline/prompts.py) | Prompt builders + the prompt-isolation rationale |
| [`generator.py`](pipeline/generator.py) | Live generator, JSON extraction, offline fixtures |
| [`refiner.py`](pipeline/refiner.py) | Live refiner and the offline fixture |
| [`breaker.py`](pipeline/breaker.py) | Per-item `should_trip` + run-level `RunBreaker` |
| [`usage.py`](pipeline/usage.py) | Per-call usage ledger + `PRICING`-based cost math |
| [`orchestrate.py`](pipeline/orchestrate.py) | The GER loop and every output writer |
| [`selftest.py`](pipeline/selftest.py) | 98 offline assertions |
| [`__main__.py`](pipeline/__main__.py) | CLI + top-level error guard |

## What is verified vs. not

**Verified by running it, on this machine:**

- `uv sync` on pinned Python 3.13 (system default here is 3.14) — 16 packages.
- `--selftest`: **98/98 pass, exit 0** — including the GDD's worked example, the
  question-(c) inversion guard, the two mutation guards, the vitals gate, the
  JSON extractor against fenced / prose-wrapped / brace-in-string /
  escaped-quote / no-JSON / truncated input, the two end-to-end runs above, and
  the usage ledger's cost math plus its wiring into a real (fixture-driven)
  run of the loop (sections 25–26; see [Usage ledger and actual run
  cost](#usage-ledger-and-actual-run-cost) below).
- `--offline`: full loop, exit 0, every artifact written, breaker tripped and
  escalated one item.
- The generated CSV header is byte-identical to the exemplar's (SHA-256), and
  every file under `output/` contains zero carriage-return bytes. The
  `knowledge_base/` copies are byte-for-byte identical to their game-repo
  sources (SHA-256); some of those sources are CRLF, so `.gitattributes`
  normalises this repo to LF *except* `knowledge_base/`, exempted precisely so
  the copies stay byte-exact.
- **Determinism**: two consecutive offline runs produce byte-identical
  `DT_CasualtyArchetypes.generated.csv`, `archetypes.json` and
  `escalations/severe_tbi_expectant.md`. `ger_log.md`, the notes file and
  `run_summary.json` differ only by the timestamp each records; `usage.json`
  carries no timestamp at all, so an offline run's copy is byte-identical
  every time — it has nothing to record: `--offline` makes no API calls.
- Every module imports cleanly; `python -m compileall -f pipeline` is clean.
- **Self-test 24 was mutation-tested rather than assumed.** On a scratch copy I
  cited the SALT rule inside the schema excerpt the prompt slices, and
  separately leaked a rule variable into one request brief: 24a failed both
  times, and emptying the prompt failed 24b instead. That exercise also found
  something real — the failure *message* named the leak with an arrow, this
  console is cp1252, and printing it raised a codec error that killed the run
  before it could print the finding or the summary. A failing check that cannot
  say why is worth nothing, so stdout and stderr now substitute unencodable
  characters instead of raising; self-test 19d holds that.
- The live path's non-network parts. **Both prompt builders are built and
  inspected by name, not merely imported.** Self-test **24** builds the
  generator prompt for all seven requests and asserts none of them contains a
  fingerprint of the SALT decision tree, the derivation table or the R1 rule —
  the guard on the design claim above, which until now was only a comment in
  `prompts.py`; **24b** asserts each prompt still carries its brief and the
  field spec, so 24a cannot be satisfied by an empty prompt. Self-test **4d**
  builds the refiner prompt from a real failing item and asserts none of the
  five derived-category disclosure sentences survives into it. Also covered:
  the fail-fast missing-key guard, schema rejection, and the two knowledge-base
  loaders only the live generator uses (self-test 14 — unreachable from either
  offline command, so a heading edit in the copied schema document would
  otherwise break the live path alone, on its first call).
- `architecture.mmd` renders (validated with `mmdc`); self-test 15b asserts the
  embedded copy matches it.

**Not verified here:**

- ~~**The live Anthropic run.**~~ **Executed 2026-08-18** — see
  [What the live run caught](#what-the-live-run-caught) and
  [`output-live/`](output-live). Every question this bullet used to pose is now
  answered from artifacts rather than reasoning: 0 of 7 passed first time;
  the best genuine catch was `R4_DUPLICATE_NAME` against a row key already in the
  shipped table; the two R1 failures were corrected in neither direction and
  escalated; the breaker tripped on the no-progress policy both times, and the
  run-level breaker correctly did not fire. No false positive was observed.
  **What remains unverified about the live path is anything rate-like** — this is
  one run of one model at default sampling, so it establishes that these things
  happen, never how often.
- ~~**Import into the real Unreal DataTable.**~~ **Done, 2026-08-23** — see
  [Assignment #10 — recorded live run](#assignment-10--recorded-live-run) and
  the recording linked there: the A10 run's generated CSV, all 29 columns
  including the five VERB-12 added, imported into the live
  `DT_CasualtyArchetypes` and the level's casualty now spawns from a
  generated row in PIE. That is verification of *a* generated file — the two
  specific files committed in this repo,
  [`output/DT_CasualtyArchetypes.generated.csv`](output/DT_CasualtyArchetypes.generated.csv)
  and
  [`output-live/DT_CasualtyArchetypes.generated.csv`](output-live/DT_CasualtyArchetypes.generated.csv),
  are both pre-VERB-12 snapshots and have still never themselves been
  imported. It also writes some whole numbers bare where the exemplar writes
  a trailing `.0` (`120` vs `120.0`); both parse identically as floats, and
  the A10 import is now direct evidence neither form breaks the DataTable
  importer, not just reasoning about how floats parse.
- **The clinical accuracy of the generated vitals.** Every number is a
  clinically plausible placeholder with SME validation pending — R3 makes the
  rows say so and the notes file carries that into the artifact. The pipeline
  checks *internal coherence with the GDD*, which is not clinical correctness,
  and is no substitute for the SME pass the game's risk register already tracks.
- **R3 checks provenance, not wording.** It requires both "placeholder" and
  "SME validation pending", case- and whitespace-insensitively — not the literal
  label — so a note carrying both phrases in mangled prose passes. Matching the
  exact string would fail an honest note over an em dash an editor rewrote,
  which is the worse error of the two.
- **The usage ledger's live capture path.** `_AnthropicRole._complete` reading
  `message.usage.input_tokens` / `.output_tokens` off a genuine Anthropic
  reply has not been exercised since it was added — doing so would mean
  making a live call, which this change deliberately did not. Self-test
  sections 25–26 prove the cost math and the ledger's wiring into the GER loop
  against fixtures shaped exactly like `_AnthropicRole` (a `last_usage` dict,
  set the same way), not against a real response. The next live run
  (`uv run python -m pipeline --out output-live`) exercises the real path and
  is the first evidence this bullet can point to.

---

Chad Josewski — ELVTR Multi-Agent AI for Game Development, Assignment #6
