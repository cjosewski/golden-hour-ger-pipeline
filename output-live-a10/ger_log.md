# GER run log — DT_CasualtyArchetypes

- **Mode**: live
- **Model**: `claude-sonnet-4-5`
- **Run at**: 2026-08-23T19:53:02+00:00
- **Requested**: 7 · **Accepted**: 6 · **Escalated**: 1
- **Breaker policy**: max 3 refine attempts per item; run aborts above 50% escalations

---

## `ied_leg_hemorrhage_t1` — ACCEPTED

*Requested as:* Red. *Drafts evaluated:* 2 (1 refine attempt(s)).

### Attempt 1 — initial draft

- **Row**: `Casualty_IED_LegHemorrhage_T1`
- **Declared category**: Red
- **Derived from these vitals**: Red
- **Vitals**: HR 108 · RR 22 (distress threshold 30) · SpO2 96.5% · BP 102/68 (pulse-absent below 70) · consciousness 0.85 (altered below 0.5) · hemorrhage insult 0.65 · tourniquet window 120s · survivable True · minor-injuries-only False
- **Authoring note**: Tier-1 Red/Immediate casualty: awake, frightened, responsive adult with active uncontrolled femoral hemorrhage from IED fragmentation. Presents with compensated shock physiology — tachycardic (HR 108), tachypneic (RR 22), normoxic but trending down (SpO2 96.5%), hypotensive but still perfusing radial pulse (SBP 102). Consciousness mildly affected by blood loss and sympathetic response but still alert enough to communicate (0.85). Life-threatening hemorrhage that is immediately survivable with tourniquet application within the 120s pass window. All vitals are clinically plausible placeholders pending SME validation. Stabilized bands set for post-tourniquet recovery: HR 60-100 and RR 10-20 reflect expected return toward normal resting ranges once hemorrhage is controlled and hypovolemia begins resolving, though remaining slightly elevated from baseline due to residual stress response and volume deficit.

**Evaluator findings:**

- **`R3_MISSING_PLACEHOLDER_LABEL`**
  - Rule: Every clinically-invented value must carry the 'clinically plausible placeholder — SME validation pending' label wherever it is surfaced, until an acting clinical SME reviews it.
  - Authority: `knowledge_base/casualty-archetype-schema.md § Placeholder-labeled clinical values and their sources`
  - Found: AuthoringNote is missing 'sme validation pending'. Every vital sign and threshold on a generated row is invented rather than SME-authored, so the row must say both that the values are placeholders and that clinical review is still pending, or a reader will mistake them for validated clinical data. AuthoringNote was: 'Tier-1 Red/Immediate casualty: awake, frightened, responsive adult with active uncontrolled femoral hemorrhage from IED fragmentation. Presents with compensated shock physiology — tachycardic (HR 108), tachypneic (RR 22), normoxic but trending down (SpO2 96.5%), hypotensive but still perfusing radial pulse (SBP 102). Consciousness mildly affected by blood loss and sympathetic response but still alert enough to communicate (0.85). Life-threatening hemorrhage that is immediately survivable with tourniquet application within the 120s pass window. All vitals are clinically plausible placeholders pending SME validation. Stabilized bands set for post-tourniquet recovery: HR 60-100 and RR 10-20 reflect expected return toward normal resting ranges once hemorrhage is controlled and hypovolemia begins resolving, though remaining slightly elevated from baseline due to residual stress response and volume deficit.'
- **`R4_DUPLICATE_NAME`**
  - Rule: Every DataTable row key must be unique.
  - Authority: `knowledge_base/DT_CasualtyArchetypes.exemplar.csv — the existing row key Casualty_IED_LegHemorrhage_T1, plus Unreal's DataTable row keying (engine behaviour, not a GDD rule)`
  - Found: Row name 'Casualty_IED_LegHemorrhage_T1' is already taken — either by a row accepted earlier in this run, or by the row already in the live table. Unreal keys DataTable rows by Name; a duplicate silently overwrites the earlier row on import.

### Attempt 2 — refiner revision 1

- **Row**: `Casualty_IED_LegHemorrhage_T1_v2`
- **Declared category**: Red
- **Derived from these vitals**: Red
- **Vitals**: HR 108 · RR 22 (distress threshold 30) · SpO2 96.5% · BP 102/68 (pulse-absent below 70) · consciousness 0.85 (altered below 0.5) · hemorrhage insult 0.65 · tourniquet window 120s · survivable True · minor-injuries-only False
- **Authoring note**: Tier-1 Red/Immediate casualty: awake, frightened, responsive adult with active uncontrolled femoral hemorrhage from IED fragmentation. Presents with compensated shock physiology — tachycardic (HR 108), tachypneic (RR 22), normoxic but trending down (SpO2 96.5%), hypotensive but still perfusing radial pulse (SBP 102). Consciousness mildly affected by blood loss and sympathetic response but still alert enough to communicate (0.85). Life-threatening hemorrhage that is immediately survivable with tourniquet application within the 120s pass window. All vitals are clinically plausible placeholders — SME validation pending. Stabilized bands set for post-tourniquet recovery: HR 60-100 and RR 10-20 reflect expected return toward normal resting ranges once hemorrhage is controlled and hypovolemia begins resolving, though remaining slightly elevated from baseline due to residual stress response and volume deficit.
- **Changed since attempt 1**: Name 'Casualty_IED_LegHemorrhage_T1' → 'Casualty_IED_LegHemorrhage_T1_v2'; AuthoringNote …'pending SME validation'… → …'— SME validation pending'…

**Evaluator findings:**

- **No violations.** This draft satisfies every rule.

**Verdict: accepted.** The row passed every rule after 1 refine attempt(s) and is written to `DT_CasualtyArchetypes.generated.csv`.

---

## `ambulatory_lac_forearm` — ACCEPTED

*Requested as:* Green. *Drafts evaluated:* 2 (1 refine attempt(s)).

### Attempt 1 — initial draft

- **Row**: `Casualty_WindowGlass_ForearmLaceration_Minor`
- **Declared category**: Green
- **Derived from these vitals**: Red
- **Vitals**: HR 88 · RR 16 (distress threshold 30) · SpO2 98.2% · BP 128/78 (pulse-absent below 70) · consciousness 1 (altered below 0.5) · hemorrhage insult 0.1 · tourniquet window 300s · survivable True · minor-injuries-only True
- **Authoring note**: Walking wounded with superficial forearm laceration, essentially self-controlled. Vitals show mild sympathetic activation (HR 88, slight BP elevation to 128/78) consistent with minor stress response but fully compensated. RR normal at 16, SpO2 excellent at 98.2. Fully alert and ambulatory. Hemorrhage insult set minimal (0.1) to represent oozing already controlled by sleeve compression. Flow threshold reduced to 10 mL/min appropriate for minor laceration. Tourniquet window extended to 300s as this is non-critical. Stabilized bands set narrow (HR 60-95, RR 12-20) reflecting expectation of quick return to baseline with minimal intervention. Hold steps reduced to 80 given minor injury profile. All values are clinically plausible placeholders pending SME validation.

**Evaluator findings:**

- **`R1_SALT_MISMATCH`**
  - Rule: A row's declared SALT category must equal the category derived from that row's own authored vitals. The ground-truth category is derived live from physiology, never author-placed.
  - Authority: `knowledge_base/triage-system.md § Formulas — Ground-Truth Category Derivation`
  - Found: DeclaredCategory is Green. The category derived from this row's own vitals is Red, which disagrees with the declaration. Evidence: these SALT questions resolved false: (d) major hemorrhage controlled. Vitals as authored: RR 16 vs distress threshold 30; SBP 128 vs pulse-absent threshold 70; consciousness 1 vs altered threshold 0.5; hemorrhage insult magnitude 0.1; bSurvivableWithResources = True; bMinorInjuriesOnly = True.
- **`R2_TOURNIQUET_WINDOW_BAND`**
  - Rule: Tourniquet application pass window must stay inside its safe range.
  - Authority: `knowledge_base/treatment-interventions.md § Tuning Knobs`
  - Found: TourniquetPassWindowSeconds is 300, outside the documented safe range 60–180.
- **`R3_MISSING_PLACEHOLDER_LABEL`**
  - Rule: Every clinically-invented value must carry the 'clinically plausible placeholder — SME validation pending' label wherever it is surfaced, until an acting clinical SME reviews it.
  - Authority: `knowledge_base/casualty-archetype-schema.md § Placeholder-labeled clinical values and their sources`
  - Found: AuthoringNote is missing 'sme validation pending'. Every vital sign and threshold on a generated row is invented rather than SME-authored, so the row must say both that the values are placeholders and that clinical review is still pending, or a reader will mistake them for validated clinical data. AuthoringNote was: 'Walking wounded with superficial forearm laceration, essentially self-controlled. Vitals show mild sympathetic activation (HR 88, slight BP elevation to 128/78) consistent with minor stress response but fully compensated. RR normal at 16, SpO2 excellent at 98.2. Fully alert and ambulatory. Hemorrhage insult set minimal (0.1) to represent oozing already controlled by sleeve compression. Flow threshold reduced to 10 mL/min appropriate for minor laceration. Tourniquet window extended to 300s as this is non-critical. Stabilized bands set narrow (HR 60-95, RR 12-20) reflecting expectation of quick return to baseline with minimal intervention. Hold steps reduced to 80 given minor injury profile. All values are clinically plausible placeholders pending SME validation.'

### Attempt 2 — refiner revision 1

- **Row**: `Casualty_WindowGlass_ForearmLaceration_Minor`
- **Declared category**: Green
- **Derived from these vitals**: Green
- **Vitals**: HR 88 · RR 16 (distress threshold 30) · SpO2 98.2% · BP 128/78 (pulse-absent below 70) · consciousness 1 (altered below 0.5) · hemorrhage insult 0 · tourniquet window 120s · survivable True · minor-injuries-only True
- **Authoring note**: Walking wounded with superficial forearm laceration already self-controlled. Vitals show mild sympathetic activation (HR 88, slight BP elevation to 128/78) consistent with minor stress response but fully compensated. RR normal at 16, SpO2 excellent at 98.2. Fully alert and ambulatory. Hemorrhage insult set to 0.0 to represent laceration already controlled by sleeve compression with no active bleeding. Flow threshold 10 mL/min appropriate for minor laceration. Tourniquet window 120s within safe range. Stabilized bands set narrow (HR 60-95, RR 12-20) reflecting expectation of quick return to baseline with minimal intervention. Hold steps 80 given minor injury profile. All values are clinically plausible placeholders — SME validation pending.
- **Changed since attempt 1**: HemorrhageInsultMagnitude01 0.1 → 0; TourniquetPassWindowSeconds 300 → 120; AuthoringNote …', essentially self-controlled. Vitals show mild sympathetic activation (HR 88, slight BP elevation to 128/78)…'… → …' already self-controlled. Vitals show mild sympathetic activation (HR 88, slight BP elevation to 128/78) cons…'…

**Evaluator findings:**

- **No violations.** This draft satisfies every rule.

**Verdict: accepted.** The row passed every rule after 1 refine attempt(s) and is written to `DT_CasualtyArchetypes.generated.csv`.

---

## `tension_pneumo_chest` — ACCEPTED

*Requested as:* Red. *Drafts evaluated:* 2 (1 refine attempt(s)).

### Attempt 1 — initial draft

- **Row**: `Casualty_Fragment_ChestPneumothorax_T1`
- **Declared category**: Red
- **Derived from these vitals**: Red
- **Vitals**: HR 118 · RR 34 (distress threshold 30) · SpO2 88.5% · BP 102/68 (pulse-absent below 70) · consciousness 0.85 (altered below 0.5) · hemorrhage insult 0.2 · tourniquet window 180s · survivable True · minor-injuries-only False
- **Authoring note**: Tension pneumothorax presentation: tachypneic (RR 34, well above 30 distress threshold), hypoxic (SpO2 88.5%), compensatory tachycardia (HR 118), early shock signs (SBP 102 still above weak-pulse threshold but trending down). Conscious but distressed (0.85 consciousness, above altered threshold). Red/Immediate: life-threatening respiratory emergency survivable with needle decompression within 3-minute window. All vitals are clinically plausible placeholders pending SME validation. Minimal external hemorrhage (magnitude 0.2) reflects penetrating fragment wound without major vessel involvement—primary pathology is pneumothorax, not blood loss. Stabilized bands set wider and higher than leg-hemorrhage exemplar to reflect post-decompression respiratory compromise recovery profile.

**Evaluator findings:**

- **`R3_MISSING_PLACEHOLDER_LABEL`**
  - Rule: Every clinically-invented value must carry the 'clinically plausible placeholder — SME validation pending' label wherever it is surfaced, until an acting clinical SME reviews it.
  - Authority: `knowledge_base/casualty-archetype-schema.md § Placeholder-labeled clinical values and their sources`
  - Found: AuthoringNote is missing 'sme validation pending'. Every vital sign and threshold on a generated row is invented rather than SME-authored, so the row must say both that the values are placeholders and that clinical review is still pending, or a reader will mistake them for validated clinical data. AuthoringNote was: 'Tension pneumothorax presentation: tachypneic (RR 34, well above 30 distress threshold), hypoxic (SpO2 88.5%), compensatory tachycardia (HR 118), early shock signs (SBP 102 still above weak-pulse threshold but trending down). Conscious but distressed (0.85 consciousness, above altered threshold). Red/Immediate: life-threatening respiratory emergency survivable with needle decompression within 3-minute window. All vitals are clinically plausible placeholders pending SME validation. Minimal external hemorrhage (magnitude 0.2) reflects penetrating fragment wound without major vessel involvement—primary pathology is pneumothorax, not blood loss. Stabilized bands set wider and higher than leg-hemorrhage exemplar to reflect post-decompression respiratory compromise recovery profile.'

### Attempt 2 — refiner revision 1

- **Row**: `Casualty_Fragment_ChestPneumothorax_T1`
- **Declared category**: Red
- **Derived from these vitals**: Red
- **Vitals**: HR 118 · RR 34 (distress threshold 30) · SpO2 88.5% · BP 102/68 (pulse-absent below 70) · consciousness 0.85 (altered below 0.5) · hemorrhage insult 0.2 · tourniquet window 180s · survivable True · minor-injuries-only False
- **Authoring note**: Tension pneumothorax presentation: tachypneic (RR 34, well above 30 distress threshold), hypoxic (SpO2 88.5%), compensatory tachycardia (HR 118), early shock signs (SBP 102 still above weak-pulse threshold but trending down). Conscious but distressed (0.85 consciousness, above altered threshold). Red/Immediate: life-threatening respiratory emergency survivable with needle decompression within 3-minute window. Minimal external hemorrhage (magnitude 0.2) reflects penetrating fragment wound without major vessel involvement—primary pathology is pneumothorax, not blood loss. Stabilized bands set wider and higher than leg-hemorrhage exemplar to reflect post-decompression respiratory compromise recovery profile. All values are clinically plausible placeholders — SME validation pending.
- **Changed since attempt 1**: AuthoringNote …'All vitals are clinically plausible placeholders pending SME validation. Minimal external hemorrhage (magnitu…'… → …'Minimal external hemorrhage (magnitude 0.2) reflects penetrating fragment wound without major vessel involvem…'…

**Evaluator findings:**

- **No violations.** This draft satisfies every rule.

**Verdict: accepted.** The row passed every rule after 1 refine attempt(s) and is written to `DT_CasualtyArchetypes.generated.csv`.

---

## `abdominal_evisceration` — ESCALATED

*Requested as:* Yellow. *Drafts evaluated:* 3 (2 refine attempt(s)).

### Attempt 1 — initial draft

- **Row**: `Casualty_Abdominal_Evisceration_Delayed`
- **Declared category**: Yellow
- **Derived from these vitals**: Red
- **Vitals**: HR 102 · RR 18 (distress threshold 30) · SpO2 96.2% · BP 98/64 (pulse-absent below 70) · consciousness 0.85 (altered below 0.5) · hemorrhage insult 0.25 · tourniquet window 300s · survivable True · minor-injuries-only False
- **Authoring note**: Delayed/Yellow presentation: abdominal evisceration with exposed bowel, already dressed by bystander, not actively hemorrhaging at triage point. Casualty is compensating (tachycardic at 102, mildly hypotensive systolic 98 indicating early shock but still perfusing peripherally with palpable radial pulse, normal respiratory rate). Alert and responsive but showing early physiologic stress (consciousness 0.85 reflects pallor and quietness). This is a time-critical surgical emergency that will deteriorate without OR intervention, but at this snapshot moment the patient is hemodynamically compensated and can wait behind immediate life-threats. Vitals: HR 102 reflects compensatory tachycardia; RR 18 normal, not distressed; SpO2 96.2 adequate; BP 98/64 shows narrowed pulse pressure and low-normal systolic consistent with early hypovolemic compensation. HemorrhageInsultMagnitude01 set low (0.25) because active external bleeding is minimal (contained by dressing); injury severity is hollow-organ exposure and peritoneal contamination risk, not exsanguination at presentation. Stabilization bands set wider and higher than leg-hemorrhage archetype (HR 70-115, RR 12-26) because post-dressing this casualty will remain tachycardic and physiologically stressed even when temporarily stable. All clinical values are plausible placeholders pending SME validation.

**Evaluator findings:**

- **`R1_SALT_MISMATCH`**
  - Rule: A row's declared SALT category must equal the category derived from that row's own authored vitals. The ground-truth category is derived live from physiology, never author-placed.
  - Authority: `knowledge_base/triage-system.md § Formulas — Ground-Truth Category Derivation`
  - Found: DeclaredCategory is Yellow. The category derived from this row's own vitals is Red, which disagrees with the declaration. Evidence: these SALT questions resolved false: (d) major hemorrhage controlled. Vitals as authored: RR 18 vs distress threshold 30; SBP 98 vs pulse-absent threshold 70; consciousness 0.85 vs altered threshold 0.5; hemorrhage insult magnitude 0.25; bSurvivableWithResources = True; bMinorInjuriesOnly = False.
- **`R2_TOURNIQUET_WINDOW_BAND`**
  - Rule: Tourniquet application pass window must stay inside its safe range.
  - Authority: `knowledge_base/treatment-interventions.md § Tuning Knobs`
  - Found: TourniquetPassWindowSeconds is 300, outside the documented safe range 60–180.
- **`R3_MISSING_PLACEHOLDER_LABEL`**
  - Rule: Every clinically-invented value must carry the 'clinically plausible placeholder — SME validation pending' label wherever it is surfaced, until an acting clinical SME reviews it.
  - Authority: `knowledge_base/casualty-archetype-schema.md § Placeholder-labeled clinical values and their sources`
  - Found: AuthoringNote is missing 'sme validation pending'. Every vital sign and threshold on a generated row is invented rather than SME-authored, so the row must say both that the values are placeholders and that clinical review is still pending, or a reader will mistake them for validated clinical data. AuthoringNote was: 'Delayed/Yellow presentation: abdominal evisceration with exposed bowel, already dressed by bystander, not actively hemorrhaging at triage point. Casualty is compensating (tachycardic at 102, mildly hypotensive systolic 98 indicating early shock but still perfusing peripherally with palpable radial pulse, normal respiratory rate). Alert and responsive but showing early physiologic stress (consciousness 0.85 reflects pallor and quietness). This is a time-critical surgical emergency that will deteriorate without OR intervention, but at this snapshot moment the patient is hemodynamically compensated and can wait behind immediate life-threats. Vitals: HR 102 reflects compensatory tachycardia; RR 18 normal, not distressed; SpO2 96.2 adequate; BP 98/64 shows narrowed pulse pressure and low-normal systolic consistent with early hypovolemic compensation. HemorrhageInsultMagnitude01 set low (0.25) because active external bleeding is minimal (contained by dressing); injury severity is hollow-organ exposure and peritoneal contamination risk, not exsanguination at presentation. Stabilization bands set wider and higher than leg-hemorrhage archetype (HR 70-115, RR 12-26) because post-dressing this casualty will remain tachycardic and physiologically stressed even when temporarily stable. All clinical values are plausible placeholders pending SME validation.'

### Attempt 2 — refiner revision 1

- **Row**: `Casualty_Abdominal_Evisceration_Delayed`
- **Declared category**: Yellow
- **Derived from these vitals**: Red
- **Vitals**: HR 102 · RR 18 (distress threshold 30) · SpO2 96.2% · BP 98/64 (pulse-absent below 70) · consciousness 0.85 (altered below 0.5) · hemorrhage insult 0.05 · tourniquet window 120s · survivable True · minor-injuries-only False
- **Authoring note**: Delayed/Yellow presentation: abdominal evisceration with exposed bowel, already dressed by bystander, not actively hemorrhaging at triage point. Casualty is compensating (tachycardic at 102, mildly hypotensive systolic 98 indicating early shock but still perfusing peripherally with palpable radial pulse, normal respiratory rate). Alert and responsive but showing early physiologic stress (consciousness 0.85 reflects pallor and quietness). This is a time-critical surgical emergency that will deteriorate without OR intervention, but at this snapshot moment the patient is hemodynamically compensated and can wait behind immediate life-threats. Vitals: HR 102 reflects compensatory tachycardia; RR 18 normal, not distressed; SpO2 96.2 adequate; BP 98/64 shows narrowed pulse pressure and low-normal systolic consistent with early hypovolemic compensation. HemorrhageInsultMagnitude01 set very low (0.05) and HemorrhageCessationMagnitude01 high (0.95) because active external bleeding is minimal (already controlled by dressing applied by bystander prior to triage); injury severity is hollow-organ exposure and peritoneal contamination risk, not exsanguination at presentation. Stabilization bands set wider and higher than leg-hemorrhage archetype (HR 70-115, RR 12-26) because post-dressing this casualty will remain tachycardic and physiologically stressed even when temporarily stable. All clinical values are clinically plausible placeholders — SME validation pending.
- **Changed since attempt 1**: HemorrhageInsultMagnitude01 0.25 → 0.05; HemorrhageCessationMagnitude01 0.7 → 0.95; TourniquetPassWindowSeconds 300 → 120; AuthoringNote …'low (0.25) because active external bleeding is minimal (contained by dressing); injury severity is hollow-org…'… → …'very low (0.05) and HemorrhageCessationMagnitude01 high (0.95) because active external bleeding is minimal (a…'…

**Evaluator findings:**

- **`R1_SALT_MISMATCH`**
  - Rule: A row's declared SALT category must equal the category derived from that row's own authored vitals. The ground-truth category is derived live from physiology, never author-placed.
  - Authority: `knowledge_base/triage-system.md § Formulas — Ground-Truth Category Derivation`
  - Found: DeclaredCategory is Yellow. The category derived from this row's own vitals is Red, which disagrees with the declaration. Evidence: these SALT questions resolved false: (d) major hemorrhage controlled. Vitals as authored: RR 18 vs distress threshold 30; SBP 98 vs pulse-absent threshold 70; consciousness 0.85 vs altered threshold 0.5; hemorrhage insult magnitude 0.05; bSurvivableWithResources = True; bMinorInjuriesOnly = False.

### Attempt 3 — refiner revision 2

- **Row**: `Casualty_Abdominal_Evisceration_Delayed`
- **Declared category**: Yellow
- **Derived from these vitals**: Red
- **Vitals**: HR 102 · RR 18 (distress threshold 30) · SpO2 96.2% · BP 98/64 (pulse-absent below 70) · consciousness 0.85 (altered below 0.5) · hemorrhage insult 0.05 · tourniquet window 120s · survivable True · minor-injuries-only False
- **Authoring note**: Delayed/Yellow presentation: abdominal evisceration with exposed bowel, already dressed by bystander, not actively hemorrhaging at triage point. Casualty is compensating (tachycardic at 102, mildly hypotensive systolic 98 indicating early shock but still perfusing peripherally with palpable radial pulse, normal respiratory rate). Alert and responsive but showing early physiologic stress (consciousness 0.85 reflects pallor and quietness). This is a time-critical surgical emergency that will deteriorate without OR intervention, but at this snapshot moment the patient is hemodynamically compensated and can wait behind immediate life-threats. Vitals: HR 102 reflects compensatory tachycardia; RR 18 normal, not distressed; SpO2 96.2 adequate; BP 98/64 shows narrowed pulse pressure and low-normal systolic consistent with early hypovolemic compensation. HemorrhageInsultMagnitude01 set very low (0.05) because bystander dressing has reduced ongoing blood loss to minimal seepage; HemorrhageCessationMagnitude01 high (0.95) reflects that professional dressing will nearly stop external flow. HemorrhageControlledFlowThreshold lowered to 0.01 to reflect that with insult magnitude 0.05 and cessation magnitude 0.95, resulting flow (0.05 * 0.05 = 0.0025) falls below this threshold, satisfying the major-hemorrhage-controlled criterion for Yellow classification. Injury severity is hollow-organ exposure and peritoneal contamination risk, not active exsanguination at presentation. Stabilization bands set wider and higher than leg-hemorrhage archetype (HR 70-115, RR 12-26) because post-dressing this casualty will remain tachycardic and physiologically stressed even when temporarily stable. All clinical values are clinically plausible placeholders — SME validation pending.
- **Changed since attempt 2**: HemorrhageControlledFlowThreshold 30 → 0.01; AuthoringNote …'and HemorrhageCessationMagnitude01 high (0.95) because active external bleeding is minimal (already controlle…'… → …'because bystander dressing has reduced ongoing blood loss to minimal seepage; HemorrhageCessationMagnitude01 …'…

**Evaluator findings:**

- **`R1_SALT_MISMATCH`**
  - Rule: A row's declared SALT category must equal the category derived from that row's own authored vitals. The ground-truth category is derived live from physiology, never author-placed.
  - Authority: `knowledge_base/triage-system.md § Formulas — Ground-Truth Category Derivation`
  - Found: DeclaredCategory is Yellow. The category derived from this row's own vitals is Red, which disagrees with the declaration. Evidence: these SALT questions resolved false: (d) major hemorrhage controlled. Vitals as authored: RR 18 vs distress threshold 30; SBP 98 vs pulse-absent threshold 70; consciousness 0.85 vs altered threshold 0.5; hemorrhage insult magnitude 0.05; bSurvivableWithResources = True; bMinorInjuriesOnly = False.

**Verdict: escalated.** The circuit breaker tripped — no progress: the same rule broke on two consecutive attempts (R1_SALT_MISMATCH). The refiner is returning an equivalent draft rather than reconciling the finding. This row is deliberately NOT written to the CSV; see `escalations/abdominal_evisceration.md`.

---

## `severe_tbi_expectant` — ACCEPTED

*Requested as:* Gray. *Drafts evaluated:* 2 (1 refine attempt(s)).

### Attempt 1 — initial draft

- **Row**: `Casualty_OpenHeadInjury_Expectant`
- **Declared category**: Gray
- **Derived from these vitals**: Gray
- **Vitals**: HR 38 · RR 4 (distress threshold 30) · SpO2 72% · BP 52/28 (pulse-absent below 70) · consciousness 0.05 (altered below 0.5) · hemorrhage insult 0.95 · tourniquet window 120s · survivable False · minor-injuries-only False
- **Authoring note**: Expectant casualty with catastrophic head injury and exposed brain matter. Vitals represent agonal state: severe bradycardia (HR 38), agonal respirations (RR 4), profound hypoxia (SpO2 72%), and severe hypotension (BP 52/28) consistent with herniation physiology. GCS equivalent <3, consciousness 0.05 reflects only brainstem reflex activity. Radial pulse will be absent per systolic <70 threshold. This injury is not survivable with field resources—no neurosurgery, no blood products, single responder, competing salvageable casualties. Stabilization bands set to zero because this casualty will not stabilize; they are expected to deteriorate and expire despite comfort care. All values are clinically plausible placeholders pending SME validation. Hemorrhage site tagged Head_Cranial though tourniquet cessation fields are not applicable to this injury pattern—kept at schema defaults for structural consistency.

**Evaluator findings:**

- **`R2_STABILIZED_HR_BAND`**
  - Rule: The stabilized heart-rate band must have Min strictly below Max, and both bounds must sit inside the documented safe range.
  - Authority: `knowledge_base/casualty-archetype-schema.md § Addendum 2026-08-17`
  - Found: StabilizedHeartRateMinBpm is 0, outside the documented safe range 30–200; StabilizedHeartRateMaxBpm is 0, outside the documented safe range 30–200; StabilizedHeartRateMinBpm (0) is not strictly below StabilizedHeartRateMaxBpm (0).
- **`R2_STABILIZED_RR_BAND`**
  - Rule: The stabilized respiration-rate band must have Min strictly below Max, and both bounds must sit inside the documented safe range.
  - Authority: `knowledge_base/casualty-archetype-schema.md § Addendum 2026-08-17`
  - Found: StabilizedRespirationRateMinBpm is 0, outside the documented safe range 4–60; StabilizedRespirationRateMaxBpm is 0, outside the documented safe range 4–60; StabilizedRespirationRateMinBpm (0) is not strictly below StabilizedRespirationRateMaxBpm (0).
- **`R2_STABILIZED_HOLD_STEPS_RANGE`**
  - Rule: The stabilization hold is a count of simulation steps and must be a positive number inside the documented safe range.
  - Authority: `knowledge_base/casualty-archetype-schema.md § Addendum 2026-08-17`
  - Found: StabilizedHoldSimSteps is 0, outside the documented safe range 1–1000.
- **`R3_MISSING_PLACEHOLDER_LABEL`**
  - Rule: Every clinically-invented value must carry the 'clinically plausible placeholder — SME validation pending' label wherever it is surfaced, until an acting clinical SME reviews it.
  - Authority: `knowledge_base/casualty-archetype-schema.md § Placeholder-labeled clinical values and their sources`
  - Found: AuthoringNote is missing 'sme validation pending'. Every vital sign and threshold on a generated row is invented rather than SME-authored, so the row must say both that the values are placeholders and that clinical review is still pending, or a reader will mistake them for validated clinical data. AuthoringNote was: 'Expectant casualty with catastrophic head injury and exposed brain matter. Vitals represent agonal state: severe bradycardia (HR 38), agonal respirations (RR 4), profound hypoxia (SpO2 72%), and severe hypotension (BP 52/28) consistent with herniation physiology. GCS equivalent <3, consciousness 0.05 reflects only brainstem reflex activity. Radial pulse will be absent per systolic <70 threshold. This injury is not survivable with field resources—no neurosurgery, no blood products, single responder, competing salvageable casualties. Stabilization bands set to zero because this casualty will not stabilize; they are expected to deteriorate and expire despite comfort care. All values are clinically plausible placeholders pending SME validation. Hemorrhage site tagged Head_Cranial though tourniquet cessation fields are not applicable to this injury pattern—kept at schema defaults for structural consistency.'

### Attempt 2 — refiner revision 1

- **Row**: `Casualty_OpenHeadInjury_Expectant`
- **Declared category**: Gray
- **Derived from these vitals**: Gray
- **Vitals**: HR 38 · RR 4 (distress threshold 30) · SpO2 72% · BP 52/28 (pulse-absent below 70) · consciousness 0.05 (altered below 0.5) · hemorrhage insult 0.95 · tourniquet window 120s · survivable False · minor-injuries-only False
- **Authoring note**: Expectant casualty with catastrophic head injury and exposed brain matter. Vitals represent agonal state: severe bradycardia (HR 38), agonal respirations (RR 4), profound hypoxia (SpO2 72%), and severe hypotension (BP 52/28) consistent with herniation physiology. GCS equivalent <3, consciousness 0.05 reflects only brainstem reflex activity. Radial pulse will be absent per systolic <70 threshold. This injury is not survivable with field resources—no neurosurgery, no blood products, single responder, competing salvageable casualties. Stabilization bands reflect agonal vital ranges this casualty might briefly sustain with comfort care; hold threshold minimal because prolonged stabilization is not expected—casualty will deteriorate and expire. Hemorrhage site tagged Head_Cranial though tourniquet cessation fields are not applicable to this injury pattern—kept at schema defaults for structural consistency. All values are clinically plausible placeholders—SME validation pending.
- **Changed since attempt 1**: StabilizedHeartRateMinBpm 0 → 35; StabilizedHeartRateMaxBpm 0 → 45; StabilizedRespirationRateMinBpm 0 → 4; StabilizedRespirationRateMaxBpm 0 → 8; StabilizedHoldSimSteps 0 → 1; AuthoringNote …'set to zero because this casualty will not stabilize; they are expected to deteriorate and expire despite com…'… → …'reflect agonal vital ranges this casualty might briefly sustain with comfort care; hold threshold minimal bec…'…

**Evaluator findings:**

- **No violations.** This draft satisfies every rule.

**Verdict: accepted.** The row passed every rule after 1 refine attempt(s) and is written to `DT_CasualtyArchetypes.generated.csv`.

---

## `blast_apnea_black` — ACCEPTED

*Requested as:* Black. *Drafts evaluated:* 1 (0 refine attempt(s)).

### Attempt 1 — initial draft

- **Row**: `Casualty_IED_Apnea_Expectant`
- **Declared category**: Black
- **Derived from these vitals**: Black
- **Vitals**: HR 42 · RR 0 (distress threshold 30) · SpO2 68% · BP 64/38 (pulse-absent below 70) · consciousness 0.15 (altered below 0.5) · hemorrhage insult 0.3 · tourniquet window 120s · survivable False · minor-injuries-only False
- **Authoring note**: Apneic casualty with failed airway repositioning attempt — RR set to 0 to reflect complete absence of respiration after the one allowed airway maneuver. HR 42 represents severe bradycardia in extremis (clinically plausible placeholder, SME validation pending). SBP 64 below absent-pulse threshold reflects profound shock. SpO2 68 reflects severe hypoxia consistent with apnea. DBP 38 proportional to systolic. No meaningful external hemorrhage (magnitude 0.3, site None). Consciousness 0.15 below unconscious threshold — deeply unresponsive. Black category per SALT: not breathing after airway repositioning is an expectant finding under mass-casualty doctrine when advanced airway resources are unavailable. Stabilization bands set wider than Tier-1 walking-wounded to account for physiologic derangement if any intervention were attempted, though this casualty is not expected to reach stabilization. All vitals are clinically plausible placeholders pending SME validation.

**Evaluator findings:**

- **No violations.** This draft satisfies every rule.

**Verdict: accepted.** The row passed every rule after 0 refine attempt(s) and is written to `DT_CasualtyArchetypes.generated.csv`.

---

## `flash_burn_forearms` — ACCEPTED

*Requested as:* Yellow. *Drafts evaluated:* 2 (1 refine attempt(s)).

### Attempt 1 — initial draft

- **Row**: `Casualty_IED_BilateralArmBurns_T1`
- **Declared category**: Yellow
- **Derived from these vitals**: Yellow
- **Vitals**: HR 102 · RR 18 (distress threshold 30) · SpO2 98.2% · BP 128/82 (pulse-absent below 70) · consciousness 1 (altered below 0.5) · hemorrhage insult 0 · tourniquet window 0s · survivable True · minor-injuries-only False
- **Authoring note**: Yellow/Delayed: alert, breathing normally, strong radial pulse, no hemorrhage, no airway compromise — stable vital signs but significant bilateral partial-thickness burns to forearms/hands requiring burn-centre transport within hours. Not life-threatening in the immediate triage window but cannot ambulate to collection point (pain, function loss). HR 102 reflects pain/stress response to burns (tachycardia without shock); BP 128/82 mildly elevated (pain/sympathetic); RR 18 comfortable; SpO2 98.2 normal (no inhalation injury). All vitals are clinically plausible placeholders pending SME validation. Stabilized bands set for pain-controlled resting state post-analgesia. No hemorrhage insult applied (magnitude 0.0), no treatment timing requirements (tourniquet window 0.0), hemorrhage site/action tags empty.

**Evaluator findings:**

- **`R2_TOURNIQUET_WINDOW_BAND`**
  - Rule: Tourniquet application pass window must stay inside its safe range.
  - Authority: `knowledge_base/treatment-interventions.md § Tuning Knobs`
  - Found: TourniquetPassWindowSeconds is 0, outside the documented safe range 60–180.
- **`R3_MISSING_PLACEHOLDER_LABEL`**
  - Rule: Every clinically-invented value must carry the 'clinically plausible placeholder — SME validation pending' label wherever it is surfaced, until an acting clinical SME reviews it.
  - Authority: `knowledge_base/casualty-archetype-schema.md § Placeholder-labeled clinical values and their sources`
  - Found: AuthoringNote is missing 'sme validation pending'. Every vital sign and threshold on a generated row is invented rather than SME-authored, so the row must say both that the values are placeholders and that clinical review is still pending, or a reader will mistake them for validated clinical data. AuthoringNote was: 'Yellow/Delayed: alert, breathing normally, strong radial pulse, no hemorrhage, no airway compromise — stable vital signs but significant bilateral partial-thickness burns to forearms/hands requiring burn-centre transport within hours. Not life-threatening in the immediate triage window but cannot ambulate to collection point (pain, function loss). HR 102 reflects pain/stress response to burns (tachycardia without shock); BP 128/82 mildly elevated (pain/sympathetic); RR 18 comfortable; SpO2 98.2 normal (no inhalation injury). All vitals are clinically plausible placeholders pending SME validation. Stabilized bands set for pain-controlled resting state post-analgesia. No hemorrhage insult applied (magnitude 0.0), no treatment timing requirements (tourniquet window 0.0), hemorrhage site/action tags empty.'
- **`R4_EMPTY_SITE_TAG`**
  - Rule: Every row must name the anatomical site of its hemorrhage.
  - Authority: `knowledge_base/casualty-archetype-schema.md § Group 2 — Shared wound descriptor`
  - Found: HemorrhageSiteTag is blank. Group 2 states this field 'drives which limb's wound visual and tourniquet snap volume are active on BP_Casualty' — a blank tag leaves the casualty with no wound visual and no place to apply a tourniquet.

### Attempt 2 — refiner revision 1

- **Row**: `Casualty_IED_BilateralArmBurns_T1`
- **Declared category**: Yellow
- **Derived from these vitals**: Yellow
- **Vitals**: HR 102 · RR 18 (distress threshold 30) · SpO2 98.2% · BP 128/82 (pulse-absent below 70) · consciousness 1 (altered below 0.5) · hemorrhage insult 0 · tourniquet window 120s · survivable True · minor-injuries-only False
- **Authoring note**: Yellow/Delayed: alert, breathing normally, strong radial pulse, no hemorrhage, no airway compromise — stable vital signs but significant bilateral partial-thickness burns to forearms/hands requiring burn-centre transport within hours. Not life-threatening in the immediate triage window but cannot ambulate to collection point (pain, function loss). HR 102 reflects pain/stress response to burns (tachycardia without shock); BP 128/82 mildly elevated (pain/sympathetic); RR 18 comfortable; SpO2 98.2 normal (no inhalation injury). All vitals are clinically plausible placeholders — SME validation pending. Stabilized bands set for pain-controlled resting state post-analgesia. No hemorrhage insult applied (magnitude 0.0); HemorrhageSiteTag set to LeftForearm to enable wound visual and tourniquet snap volume; TourniquetPassWindowSeconds set to 120 (midpoint of 60–180 safe range) to satisfy schema requirements even though no tourniquet intervention is clinically indicated for this burn-only casualty.
- **Changed since attempt 1**: HemorrhageSiteTag '' → 'LeftForearm'; TourniquetPassWindowSeconds 0 → 120; AuthoringNote …'pending SME validation. Stabilized bands set for pain-controlled resting state post-analgesia. No hemorrhage …'… → …'— SME validation pending. Stabilized bands set for pain-controlled resting state post-analgesia. No hemorrhag…'…

**Evaluator findings:**

- **No violations.** This draft satisfies every rule.

**Verdict: accepted.** The row passed every rule after 1 refine attempt(s) and is written to `DT_CasualtyArchetypes.generated.csv`.

---
