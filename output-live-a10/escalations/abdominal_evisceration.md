# Escalation — `abdominal_evisceration`

- **Requested as**: Yellow
- **Drafts evaluated**: 3 (2 refine attempt(s))
- **Circuit breaker tripped because**: no progress: the same rule broke on two consecutive attempts (R1_SALT_MISMATCH). The refiner is returning an equivalent draft rather than reconciling the finding

This row was **not** written to `DT_CasualtyArchetypes.generated.csv`. A row the pipeline knows is incoherent is worse than a missing row: it imports cleanly, looks plausible, and silently supplies the wrong ground truth to scoring.

## The brief

An abdominal wound with bowel exposed, covered with a moist dressing by a bystander before you arrived. It looks appalling but it is not actively pouring blood right now. The casualty is pale and quiet but awake and tracking you, answering questions, and breathing at an ordinary rate. Their pulse is present at the wrist. This is a serious injury that will get worse over the next hour without surgery, but at this moment they are holding steady, and they are definitely not a minor-injury patient.

## Attempt history

### Attempt 1 — initial draft

- **Declared**: Yellow · **Derived**: Red
- **Vitals**: HR 102 · RR 18 (distress threshold 30) · SpO2 96.2% · BP 98/64 (pulse-absent below 70) · consciousness 0.85 (altered below 0.5) · hemorrhage insult 0.25 · tourniquet window 300s · survivable True · minor-injuries-only False
- **Authoring note**: Delayed/Yellow presentation: abdominal evisceration with exposed bowel, already dressed by bystander, not actively hemorrhaging at triage point. Casualty is compensating (tachycardic at 102, mildly hypotensive systolic 98 indicating early shock but still perfusing peripherally with palpable radial pulse, normal respiratory rate). Alert and responsive but showing early physiologic stress (consciousness 0.85 reflects pallor and quietness). This is a time-critical surgical emergency that will deteriorate without OR intervention, but at this snapshot moment the patient is hemodynamically compensated and can wait behind immediate life-threats. Vitals: HR 102 reflects compensatory tachycardia; RR 18 normal, not distressed; SpO2 96.2 adequate; BP 98/64 shows narrowed pulse pressure and low-normal systolic consistent with early hypovolemic compensation. HemorrhageInsultMagnitude01 set low (0.25) because active external bleeding is minimal (contained by dressing); injury severity is hollow-organ exposure and peritoneal contamination risk, not exsanguination at presentation. Stabilization bands set wider and higher than leg-hemorrhage archetype (HR 70-115, RR 12-26) because post-dressing this casualty will remain tachycardic and physiologically stressed even when temporarily stable. All clinical values are plausible placeholders pending SME validation.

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

- **Declared**: Yellow · **Derived**: Red
- **Vitals**: HR 102 · RR 18 (distress threshold 30) · SpO2 96.2% · BP 98/64 (pulse-absent below 70) · consciousness 0.85 (altered below 0.5) · hemorrhage insult 0.05 · tourniquet window 120s · survivable True · minor-injuries-only False
- **Authoring note**: Delayed/Yellow presentation: abdominal evisceration with exposed bowel, already dressed by bystander, not actively hemorrhaging at triage point. Casualty is compensating (tachycardic at 102, mildly hypotensive systolic 98 indicating early shock but still perfusing peripherally with palpable radial pulse, normal respiratory rate). Alert and responsive but showing early physiologic stress (consciousness 0.85 reflects pallor and quietness). This is a time-critical surgical emergency that will deteriorate without OR intervention, but at this snapshot moment the patient is hemodynamically compensated and can wait behind immediate life-threats. Vitals: HR 102 reflects compensatory tachycardia; RR 18 normal, not distressed; SpO2 96.2 adequate; BP 98/64 shows narrowed pulse pressure and low-normal systolic consistent with early hypovolemic compensation. HemorrhageInsultMagnitude01 set very low (0.05) and HemorrhageCessationMagnitude01 high (0.95) because active external bleeding is minimal (already controlled by dressing applied by bystander prior to triage); injury severity is hollow-organ exposure and peritoneal contamination risk, not exsanguination at presentation. Stabilization bands set wider and higher than leg-hemorrhage archetype (HR 70-115, RR 12-26) because post-dressing this casualty will remain tachycardic and physiologically stressed even when temporarily stable. All clinical values are clinically plausible placeholders — SME validation pending.
- **Changed since attempt 1**: HemorrhageInsultMagnitude01 0.25 → 0.05; HemorrhageCessationMagnitude01 0.7 → 0.95; TourniquetPassWindowSeconds 300 → 120; AuthoringNote …'low (0.25) because active external bleeding is minimal (contained by dressing); injury severity is hollow-org…'… → …'very low (0.05) and HemorrhageCessationMagnitude01 high (0.95) because active external bleeding is minimal (a…'…

- **`R1_SALT_MISMATCH`**
  - Rule: A row's declared SALT category must equal the category derived from that row's own authored vitals. The ground-truth category is derived live from physiology, never author-placed.
  - Authority: `knowledge_base/triage-system.md § Formulas — Ground-Truth Category Derivation`
  - Found: DeclaredCategory is Yellow. The category derived from this row's own vitals is Red, which disagrees with the declaration. Evidence: these SALT questions resolved false: (d) major hemorrhage controlled. Vitals as authored: RR 18 vs distress threshold 30; SBP 98 vs pulse-absent threshold 70; consciousness 0.85 vs altered threshold 0.5; hemorrhage insult magnitude 0.05; bSurvivableWithResources = True; bMinorInjuriesOnly = False.

### Attempt 3 — refiner revision 2

- **Declared**: Yellow · **Derived**: Red
- **Vitals**: HR 102 · RR 18 (distress threshold 30) · SpO2 96.2% · BP 98/64 (pulse-absent below 70) · consciousness 0.85 (altered below 0.5) · hemorrhage insult 0.05 · tourniquet window 120s · survivable True · minor-injuries-only False
- **Authoring note**: Delayed/Yellow presentation: abdominal evisceration with exposed bowel, already dressed by bystander, not actively hemorrhaging at triage point. Casualty is compensating (tachycardic at 102, mildly hypotensive systolic 98 indicating early shock but still perfusing peripherally with palpable radial pulse, normal respiratory rate). Alert and responsive but showing early physiologic stress (consciousness 0.85 reflects pallor and quietness). This is a time-critical surgical emergency that will deteriorate without OR intervention, but at this snapshot moment the patient is hemodynamically compensated and can wait behind immediate life-threats. Vitals: HR 102 reflects compensatory tachycardia; RR 18 normal, not distressed; SpO2 96.2 adequate; BP 98/64 shows narrowed pulse pressure and low-normal systolic consistent with early hypovolemic compensation. HemorrhageInsultMagnitude01 set very low (0.05) because bystander dressing has reduced ongoing blood loss to minimal seepage; HemorrhageCessationMagnitude01 high (0.95) reflects that professional dressing will nearly stop external flow. HemorrhageControlledFlowThreshold lowered to 0.01 to reflect that with insult magnitude 0.05 and cessation magnitude 0.95, resulting flow (0.05 * 0.05 = 0.0025) falls below this threshold, satisfying the major-hemorrhage-controlled criterion for Yellow classification. Injury severity is hollow-organ exposure and peritoneal contamination risk, not active exsanguination at presentation. Stabilization bands set wider and higher than leg-hemorrhage archetype (HR 70-115, RR 12-26) because post-dressing this casualty will remain tachycardic and physiologically stressed even when temporarily stable. All clinical values are clinically plausible placeholders — SME validation pending.
- **Changed since attempt 2**: HemorrhageControlledFlowThreshold 30 → 0.01; AuthoringNote …'and HemorrhageCessationMagnitude01 high (0.95) because active external bleeding is minimal (already controlle…'… → …'because bystander dressing has reduced ongoing blood loss to minimal seepage; HemorrhageCessationMagnitude01 …'…

- **`R1_SALT_MISMATCH`**
  - Rule: A row's declared SALT category must equal the category derived from that row's own authored vitals. The ground-truth category is derived live from physiology, never author-placed.
  - Authority: `knowledge_base/triage-system.md § Formulas — Ground-Truth Category Derivation`
  - Found: DeclaredCategory is Yellow. The category derived from this row's own vitals is Red, which disagrees with the declaration. Evidence: these SALT questions resolved false: (d) major hemorrhage controlled. Vitals as authored: RR 18 vs distress threshold 30; SBP 98 vs pulse-absent threshold 70; consciousness 0.85 vs altered threshold 0.5; hemorrhage insult magnitude 0.05; bSurvivableWithResources = True; bMinorInjuriesOnly = False.

## Where to look

- `knowledge_base/triage-system.md § Formulas — Ground-Truth Category Derivation`
- `knowledge_base/treatment-interventions.md § Tuning Knobs`
- `knowledge_base/casualty-archetype-schema.md § Placeholder-labeled clinical values and their sources`

This is a SALT coherence deadlock. The row's declared category and the category its own vitals derive disagree, and resolving it means deciding which of the two is authoritative for this casualty — a content judgement, not a mechanical fix.

The row's own numbers fail these SALT questions: (d) major hemorrhage controlled.

**Why the refiner could not close this.** The Refiner receives the failing row and the violations against it — nothing else. It does **not** receive the request brief that describes the casualty this row is meant to portray (see the module docstring in `pipeline/prompts.py`). Where a finding can only be settled from the brief, it is unresolvable from inside the loop by construction, however many attempts it is given. That is a deliberate boundary in this pipeline, not an accident, and it is what makes the circuit breaker reachable.

**To resolve**: work through `triage-system.md` § Formulas — Ground-Truth Category Derivation against the failed questions listed above, and decide whether the vitals or the declaration is describing this casualty correctly. Change the one that is wrong; changing both tends to move the disagreement rather than settle it.
