# `DT_CasualtyArchetypes.generated` — CSV Source Notes

> **Sibling file**: `DT_CasualtyArchetypes.generated.csv` — 6 accepted row(s)
> **Produced by**: this repo's GER pipeline, live mode, model `claude-sonnet-4-5`
> **Run at**: 2026-08-23T19:53:02+00:00
> **Schema authority**: `knowledge_base/casualty-archetype-schema.md` (`F_CasualtyArchetypeRow`, 28 authored fields; the DataTable adds the engine's own `Name` key column, which is why the CSV has 29)
> **Rule enforced on every row below**: `knowledge_base/triage-system.md` § Formulas — Ground-Truth Category Derivation

Why this is a sibling file rather than a comment block inside the CSV: `knowledge_base/data-files.md` § Carve-out states that "Unreal's CSV importer has no comment syntax — the first row is always literal headers", and instructs authors to "put per-value sourcing/placeholder documentation in a sibling `<Name>.notes.md`, never inline". The hand-authored table in the game repo ships one of these; the generated table now does too.

There is a second reason specific to this pipeline. Five things below are **not columns of the 29-column CSV**, and each is absent for its own documented reason, so all five live here instead, next to the file they describe.

1. `AuthoringNote`. Rule R3 requires every generated row to carry the "clinically plausible placeholder — SME validation pending" label on it, and the CSV has nowhere to put it.
2. The declared SALT category. Deliberately absent: `triage-system.md` § Summary keeps the ground-truth category "derived live from their Pulse physiology state — not a static, author-placed tag".
3. `InitialConsciousness01`. Also deliberately absent, and the one most likely to be misread as an oversight, because it is the **sole input to SALT question (a)** — whether the casualty obeys commands or shows purposeful movement. `knowledge_base/casualty-archetype-schema.md` § Group 1 excludes it from the row on purpose: "`ConsciousnessLevel01` and `PainLevel01` are deliberately **not** carried as initial-override fields: a pre-insult baseline is definitionally alert and pain-free, and both are physiology *outputs* of the pipeline (Stage 1 read / Stage 3 derived) rather than archetype-authored inputs — carrying them here would misrepresent them as authored config when they are computed state." So the value below is authoring *intent* used to derive ground truth, never a shipped column, and the per-row lists say "vitals and authoring intent" rather than "vitals" for that reason.
4. `bMinorInjuriesOnly` — the Green-vs-Yellow split. `triage-system.md` § Detailed Design — Core Rules, rule 2.4: "**All four true** → check for minor-injuries-only: if yes, category = **Minimal (Green)**; if no (injured but stable), category = **Delayed (Yellow)**." Nothing on the row represents the injury loadout that check reads, so it is authored per row.
5. `bSurvivableWithResources` — the Red-vs-Gray split, and the field this run's one escalation turns on. `triage-system.md` § Formulas flags it **[To be designed]**: "Do not hardcode this as always-true; it needs an explicit design decision before the Expectant category can be authored honestly." So it is authored per row and never inferred here.

## Placeholder-labelling status of every generated row

Every clinical value in the sibling CSV — every vital sign, every threshold band — was invented by a generator role. **No clinician has reviewed any of them.** They are clinically plausible placeholders with SME validation pending, and they must be treated as such until an acting clinical SME reviews them.

| Row | Declared | Derived from the row's own vitals | Refines | Placeholder label |
|---|---|---|---|---|
| `Casualty_IED_LegHemorrhage_T1_v2` | Red | Red | 1 | present |
| `Casualty_WindowGlass_ForearmLaceration_Minor` | Green | Green | 1 | present |
| `Casualty_Fragment_ChestPneumothorax_T1` | Red | Red | 1 | present |
| `Casualty_OpenHeadInjury_Expectant` | Gray | Gray | 1 | present |
| `Casualty_IED_Apnea_Expectant` | Black | Black | 0 | present |
| `Casualty_IED_BilateralArmBurns_T1` | Yellow | Yellow | 1 | present |

Declared and derived agree on every shipped row — that agreement is what R1 checks, and a row where they disagree is not written to the CSV.

## Per-row authoring notes, verbatim

### `Casualty_IED_LegHemorrhage_T1_v2`

- **Request**: `ied_leg_hemorrhage_t1` (asked for Red) — accepted after 1 refine attempt(s)
- **Authoring note**: Tier-1 Red/Immediate casualty: awake, frightened, responsive adult with active uncontrolled femoral hemorrhage from IED fragmentation. Presents with compensated shock physiology — tachycardic (HR 108), tachypneic (RR 22), normoxic but trending down (SpO2 96.5%), hypotensive but still perfusing radial pulse (SBP 102). Consciousness mildly affected by blood loss and sympathetic response but still alert enough to communicate (0.85). Life-threatening hemorrhage that is immediately survivable with tourniquet application within the 120s pass window. All vitals are clinically plausible placeholders — SME validation pending. Stabilized bands set for post-tourniquet recovery: HR 60-100 and RR 10-20 reflect expected return toward normal resting ranges once hemorrhage is controlled and hypovolemia begins resolving, though remaining slightly elevated from baseline due to residual stress response and volume deficit.
- **Placeholder label**: present
- **Pulse patient file**: `StandardMale@0s` · **vitals override gate**: True
- **Vitals and authoring intent**: HR 108 · RR 22 (distress threshold 30) · SpO2 96.5% · BP 102/68 (pulse-absent below 70) · consciousness 0.85 (altered below 0.5) · hemorrhage insult 0.65 · tourniquet window 120s · survivable True · minor-injuries-only False

### `Casualty_WindowGlass_ForearmLaceration_Minor`

- **Request**: `ambulatory_lac_forearm` (asked for Green) — accepted after 1 refine attempt(s)
- **Authoring note**: Walking wounded with superficial forearm laceration already self-controlled. Vitals show mild sympathetic activation (HR 88, slight BP elevation to 128/78) consistent with minor stress response but fully compensated. RR normal at 16, SpO2 excellent at 98.2. Fully alert and ambulatory. Hemorrhage insult set to 0.0 to represent laceration already controlled by sleeve compression with no active bleeding. Flow threshold 10 mL/min appropriate for minor laceration. Tourniquet window 120s within safe range. Stabilized bands set narrow (HR 60-95, RR 12-20) reflecting expectation of quick return to baseline with minimal intervention. Hold steps 80 given minor injury profile. All values are clinically plausible placeholders — SME validation pending.
- **Placeholder label**: present
- **Pulse patient file**: `StandardMale@0s` · **vitals override gate**: True
- **Vitals and authoring intent**: HR 88 · RR 16 (distress threshold 30) · SpO2 98.2% · BP 128/78 (pulse-absent below 70) · consciousness 1 (altered below 0.5) · hemorrhage insult 0 · tourniquet window 120s · survivable True · minor-injuries-only True

### `Casualty_Fragment_ChestPneumothorax_T1`

- **Request**: `tension_pneumo_chest` (asked for Red) — accepted after 1 refine attempt(s)
- **Authoring note**: Tension pneumothorax presentation: tachypneic (RR 34, well above 30 distress threshold), hypoxic (SpO2 88.5%), compensatory tachycardia (HR 118), early shock signs (SBP 102 still above weak-pulse threshold but trending down). Conscious but distressed (0.85 consciousness, above altered threshold). Red/Immediate: life-threatening respiratory emergency survivable with needle decompression within 3-minute window. Minimal external hemorrhage (magnitude 0.2) reflects penetrating fragment wound without major vessel involvement—primary pathology is pneumothorax, not blood loss. Stabilized bands set wider and higher than leg-hemorrhage exemplar to reflect post-decompression respiratory compromise recovery profile. All values are clinically plausible placeholders — SME validation pending.
- **Placeholder label**: present
- **Pulse patient file**: `StandardMale@0s` · **vitals override gate**: True
- **Vitals and authoring intent**: HR 118 · RR 34 (distress threshold 30) · SpO2 88.5% · BP 102/68 (pulse-absent below 70) · consciousness 0.85 (altered below 0.5) · hemorrhage insult 0.2 · tourniquet window 180s · survivable True · minor-injuries-only False

### `Casualty_OpenHeadInjury_Expectant`

- **Request**: `severe_tbi_expectant` (asked for Gray) — accepted after 1 refine attempt(s)
- **Authoring note**: Expectant casualty with catastrophic head injury and exposed brain matter. Vitals represent agonal state: severe bradycardia (HR 38), agonal respirations (RR 4), profound hypoxia (SpO2 72%), and severe hypotension (BP 52/28) consistent with herniation physiology. GCS equivalent <3, consciousness 0.05 reflects only brainstem reflex activity. Radial pulse will be absent per systolic <70 threshold. This injury is not survivable with field resources—no neurosurgery, no blood products, single responder, competing salvageable casualties. Stabilization bands reflect agonal vital ranges this casualty might briefly sustain with comfort care; hold threshold minimal because prolonged stabilization is not expected—casualty will deteriorate and expire. Hemorrhage site tagged Head_Cranial though tourniquet cessation fields are not applicable to this injury pattern—kept at schema defaults for structural consistency. All values are clinically plausible placeholders—SME validation pending.
- **Placeholder label**: present
- **Pulse patient file**: `StandardMale@0s` · **vitals override gate**: True
- **Vitals and authoring intent**: HR 38 · RR 4 (distress threshold 30) · SpO2 72% · BP 52/28 (pulse-absent below 70) · consciousness 0.05 (altered below 0.5) · hemorrhage insult 0.95 · tourniquet window 120s · survivable False · minor-injuries-only False

### `Casualty_IED_Apnea_Expectant`

- **Request**: `blast_apnea_black` (asked for Black) — accepted on the first draft
- **Authoring note**: Apneic casualty with failed airway repositioning attempt — RR set to 0 to reflect complete absence of respiration after the one allowed airway maneuver. HR 42 represents severe bradycardia in extremis (clinically plausible placeholder, SME validation pending). SBP 64 below absent-pulse threshold reflects profound shock. SpO2 68 reflects severe hypoxia consistent with apnea. DBP 38 proportional to systolic. No meaningful external hemorrhage (magnitude 0.3, site None). Consciousness 0.15 below unconscious threshold — deeply unresponsive. Black category per SALT: not breathing after airway repositioning is an expectant finding under mass-casualty doctrine when advanced airway resources are unavailable. Stabilization bands set wider than Tier-1 walking-wounded to account for physiologic derangement if any intervention were attempted, though this casualty is not expected to reach stabilization. All vitals are clinically plausible placeholders pending SME validation.
- **Placeholder label**: present
- **Pulse patient file**: `StandardMale@0s` · **vitals override gate**: True
- **Vitals and authoring intent**: HR 42 · RR 0 (distress threshold 30) · SpO2 68% · BP 64/38 (pulse-absent below 70) · consciousness 0.15 (altered below 0.5) · hemorrhage insult 0.3 · tourniquet window 120s · survivable False · minor-injuries-only False

### `Casualty_IED_BilateralArmBurns_T1`

- **Request**: `flash_burn_forearms` (asked for Yellow) — accepted after 1 refine attempt(s)
- **Authoring note**: Yellow/Delayed: alert, breathing normally, strong radial pulse, no hemorrhage, no airway compromise — stable vital signs but significant bilateral partial-thickness burns to forearms/hands requiring burn-centre transport within hours. Not life-threatening in the immediate triage window but cannot ambulate to collection point (pain, function loss). HR 102 reflects pain/stress response to burns (tachycardia without shock); BP 128/82 mildly elevated (pain/sympathetic); RR 18 comfortable; SpO2 98.2 normal (no inhalation injury). All vitals are clinically plausible placeholders — SME validation pending. Stabilized bands set for pain-controlled resting state post-analgesia. No hemorrhage insult applied (magnitude 0.0); HemorrhageSiteTag set to LeftForearm to enable wound visual and tourniquet snap volume; TourniquetPassWindowSeconds set to 120 (midpoint of 60–180 safe range) to satisfy schema requirements even though no tourniquet intervention is clinically indicated for this burn-only casualty.
- **Placeholder label**: present
- **Pulse patient file**: `StandardMale@0s` · **vitals override gate**: True
- **Vitals and authoring intent**: HR 102 · RR 18 (distress threshold 30) · SpO2 98.2% · BP 128/82 (pulse-absent below 70) · consciousness 1 (altered below 0.5) · hemorrhage insult 0 · tourniquet window 120s · survivable True · minor-injuries-only False

## Rows this run refused to ship

These items were escalated to a human and are deliberately **not** in the CSV. A row the pipeline knows is incoherent is worse than a missing row: it imports cleanly, looks plausible, and silently supplies the wrong ground truth to scoring.

- `Casualty_Abdominal_Evisceration_Delayed` — request `abdominal_evisceration`, asked for Yellow. **Held back because**: no progress: the same rule broke on two consecutive attempts (R1_SALT_MISMATCH). The refiner is returning an equivalent draft rather than reconciling the finding. See `escalations/abdominal_evisceration.md`.
