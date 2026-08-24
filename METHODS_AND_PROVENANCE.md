# TAYA demo: methods and provenance

**Version date: 24 August 2026**

## 1. Purpose and interpretation boundary

This repository demonstrates whether the proposed TAYA studies form a coherent, feasible sequence. It is designed for grant-development and collaborator discussion.

It is **not**:

- a clinical decision-support system;
- a screening or diagnostic tool;
- a treatment recommendation;
- an effectiveness model;
- a source of observed TAYA findings.

Every person-level record is synthetic. Any apparent symptom change in the Study 3 data is deliberately labelled exploratory and must not be interpreted as an effect of TAYA or of routine clinical care.

## 2. Proposal-derived design used in the demonstration

The following design elements come from the current TAYA proposal and are reproduced directly in the tool.

### Study 1

- 20 adolescents aged 12–15, 15 parents/carers and 10 practitioners in service-feature development interviews.
- 15 adolescents and 10 parents/carers in cognitive testing.
- 100 matched adolescent-parent/carer dyads in the pilot.
- The national DCE is retained only after wording, burden, plausibility and the two-stage response format have been tested.

### Candidate DCE attributes entering Study 1

| Attribute | Levels entering Study 1 |
|---|---|
| Time to first TAYA support contact | 3 days; 1 week; 2 weeks; 4 weeks |
| How the first contact occurs | Telephone; secure video; face-to-face; choice of video or face-to-face |
| Who provides access/engagement support | Trained youth/mental-health support worker; allied mental-health practitioner; provisional psychologist under supervision; registered psychologist/mental-health clinician |
| Parent/carer involvement and information sharing | Youth and provider agree what is shared within safety/legal duties; parent joins first contact + agreed summary; parent joins first contact + 6-week review; parent joins scheduled pathway contacts |
| Additional brief engagement contacts after first contact | 0; 1; 2; 4 |
| Family out-of-pocket cost for the TAYA access/engagement pathway | AUD0; AUD25; AUD75; AUD150 |

These are **candidate**, not final, attributes. The actual Study 1 may remove, combine, replace or reword an attribute if qualitative/cognitive evidence shows it is not decision-relevant, understandable, independent, modifiable, clinically plausible or suitable for 12–15-year-olds.

### Study 2

- Up to 1,500 adolescents aged 12–15 and 1,500 matched parents/carers.
- Parent/carer gateway with separate age-appropriate adolescent assent/consent.
- Same underlying DCE profiles with perspective-specific wording.
- Stage 1: choose A or B.
- Stage 2: indicate willingness to use the selected pathway (adolescent) or support the child using it (parent/carer).
- Separate youth and parent preference models.
- Scale-adjusted comparison before interpreting coefficient differences.
- Within-dyad concordance/disagreement.
- Holdout prediction and sensitivity analyses.

### TAYA-STEPS

The proposal defines TAYA-STEPS as a browser-based research prototype that converts national preference estimates into service-planning quantities. It contains no participant-level data and is not clinical decision support.

The demonstration accepts all six candidate pathway features plus explicit resource assumptions and returns:

- predicted youth acceptance;
- predicted parent endorsement;
- a transparent planning estimate of starters;
- professional contacts/time;
- indicative staffing/FTE;
- direct service cost;
- cost per predicted starter;
- capacity use.

The actual Study 3 configuration is to be selected from a prespecified Clinic-feasible subset after Study 2, not simply by choosing the most professional contact. The selection rule, Clinic-feasible levels, model specification and prediction method are to be fixed/registered before Study 3 recruitment.

### Study 3

The proposal’s Study 3 planning target is **80 eligible evaluation-enrolled dyads** during Months 13–20, with an indicative funnel of approximately:

**240 enquiries → 200 preliminary screens → 100 eligibility/safety assessments → 80 eligible evaluation-enrolled dyads.**

Evaluation consent/assent occurs before the decision to commence the fixed pathway so that offer, youth acceptance, parent endorsement, commencement and subsequent engagement remain distinct outcomes.

For participants who commence, TAYA-specific delivery consists of the selected first-contact/access-and-engagement configuration plus a 6-week pathway review. Routine clinical treatment is selected under normal Clinic practice according to need, recorded descriptively and not randomised or compared.

Primary/secondary feasibility measures demonstrated here include:

- adolescent acceptance;
- parent/carer endorsement;
- commencement;
- completion of planned brief engagement contacts;
- initiation/attendance at recommended routine Clinic anxiety care;
- 6-week pathway review;
- 12-week research follow-up;
- youth and parent acceptability;
- provider AIM/IAM/FIM demonstration fields;
- pathway fidelity;
- safety events;
- TAYA-specific professional time and direct cost;
- exploratory GAD-7 values, explicitly not used as evidence of effectiveness.

The qualitative component is represented by 33 synthetic records: 15 adolescents, 10 parents/carers and 8 Clinic staff/trainees, sampled across commencement, non-commencement and incomplete delivery experiences.

## 3. University of Newcastle Psychology Clinic information

The live University of Newcastle Psychology Clinic page states that the Clinic:

- is both a community service and a postgraduate training facility in the School of Psychological Sciences;
- offers assessments and psychological intervention programs;
- uses staff and postgraduate students who are closely supervised;
- has students training in Master of Clinical Psychology or Master of Professional Psychology programs;
- requires those students to hold provisional or full psychologist registration with AHPRA;
- provides services for adults, families, children and adolescents;
- accepts self-referrals and referrals from healthcare and educational professionals;
- provides individual/family interventions including for generalised anxiety disorder, specific phobias, panic/agoraphobia and social phobia;
- cannot manage clients likely to require more intensive support, including significant risk of harm to self/others or active psychosis, and seeks alternative services when it cannot accept a referral;
- is located at IDC109, Industry Development Centre, Callaghan;
- currently operates 9am–5pm Monday, Tuesday, Thursday and Friday;
- currently lists individual therapy fees of AUD25 regular and AUD15 low income, with services not claimable through Medicare/private health funds.

Source: [University of Newcastle Psychology Clinic](https://www.newcastle.edu.au/engage/school-and-community-programs/clinics/psychology-clinic), accessed for this demonstration in August 2026.

The **TAYA-specific $0 family cost in Study 3 is a proposed research configuration**, not the Clinic’s routine fee schedule.

No unverified claim about actual Study 3 referral volume or guaranteed Clinic capacity is made in this repository. The demonstration uses the proposal’s planning funnel and an explicitly synthetic capacity ceiling. Actual Study 3 activation would require ethics/site approval and confirmation of feasible provider roles, contact modes, supervision, recruitment routes and TAYA-specific capacity.

## 4. Literature and policy evidence used to structure the simulations

Published and official evidence informs the *choice of variables, directions and research questions*. It does not provide the numeric TAYA coefficients used in this demo.

### Waiting and navigation

- **Subotic-Kerry et al. (2025)** surveyed 375 Australian adolescents aged 13–17 who were currently waiting or had waited in the previous year for anxiety/depression treatment. The reported mean wait across providers was 99.6 days and 85.2% considered the wait too long. This justifies testing the value of faster first contact. [BMJ Open](https://bmjopen.bmj.com/content/15/3/e087342)
- **O'Dea et al. (2026)** describe the formative *While We Wait* service model for adolescents aged 14–17 following GP referral, combining GP support with brief self-directed digital interventions during the treatment wait. It supports wait-period service design as a legitimate research target, but does not establish effectiveness. [JMIR Formative Research](https://formative.jmir.org/2026/1/e87067)
- **Platell et al.** identify intake processes, service resourcing, service environment, additional support and client-centredness as determinants of adolescent mental-health access/use in Australian service research. [PubMed](https://pubmed.ncbi.nlm.nih.gov/32153067/)
- **Kan et al. (2025)** provide recent Australian practitioner evidence on dissatisfaction with the child/youth system, referral navigation and waitlists. [DOI](https://doi.org/10.1080/00049530.2025.2509649)

### Mode and provider

- **Bradford & Rickwood (2014)** found that a sample of 231 Australian young people aged 15–19 did not uniformly prefer online mental-health care; face-to-face had the strongest help-seeking intention in the study scenario. The age/scenario limitations mean its exact estimates should not be applied to TAYA. [DOI](https://doi.org/10.1111/camh.12002)
- **Mseke, Jessup & Barnett (2023)** found only four eligible studies in a systematic review of rural/remote youth telehealth versus face-to-face preferences; three reported face-to-face preference while telehealth was often valued as an adjunct. [DOI](https://doi.org/10.1111/ajr.12961)
- **Mseke et al. (2025)** examined 214 non-metropolitan Tasmanian young people aged 13–25; provider, cost, waiting and mode were important service characteristics. Their coefficients are not transferred to TAYA. [DOI](https://doi.org/10.1111/ajr.70052)
- **Ho et al. (2025)** conducted an Australian DCE with 199 young adults aged 18–25 considering web-based anxiety/depression interventions; cost and trained support mattered. Again, the population differs from TAYA, so the paper justifies asking the question rather than importing coefficients. [DOI](https://doi.org/10.1007/s40258-025-00958-9)

### Engagement

- **March et al. (2018)** demonstrated national-scale self-directed BRAVE dissemination and substantial early attrition. This motivates studying commencement and early engagement without assuming clinician support is necessarily the answer. [JMIR](https://www.jmir.org/2018/7/e234/)
- **Senyard et al. (2025)** analysed 2,850 adolescents using BRAVE Self-Help and found that early program engagement in the first two sessions was associated with later engagement. This motivates treating early engagement as a measurable service target. [JMIR Pediatrics and Parenting](https://pediatrics.jmir.org/2025/1/e60523)

### Adolescents and parents as separate decision-makers

- **Schnyder et al. (2019)** used a nationally representative Australian sample of 2,310 adolescent-parent dyads aged 13–17. Agreement on perceived need and barriers was limited, and adolescent and parent barriers differed. This supports separate youth and parent responses rather than treating the parent as a proxy. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8061128/)

### Stepped care and workforce

- **Australian Government PHN low-intensity guidance (2026)** describes low-intensity services for mild or emerging conditions as part of stepped care. [Health.gov.au](https://www.health.gov.au/resources/publications/phn-primary-mental-health-care-guidance-low-intensity-mental-health-services-2026?language=en)
- **Liew et al. (2026)** discuss current developments and challenges adapting stepped care for Australian child/youth mental-health services. [PubMed](https://pubmed.ncbi.nlm.nih.gov/42449495/)

### Existing services / age boundaries

The Current pathways tab links directly to official sources for Better Access, PHN low-intensity services, headspace, eheadspace, Medicare Mental Health Centres, Kids Hubs, Check In, state/territory community mental-health services, Kids Helpline and Beyond Blue. The service-landscape argument is therefore **fragmentation and fit**, not absence of services.

## 5. How synthetic numerical data are generated

The file `generate_synthetic_data.py` uses fixed seed **20260824**.

### Preference model

The synthetic youth and parent utility functions include the six candidate attributes. Directions were chosen to create a plausible demonstration consistent with the literature above:

- shorter waits receive positive synthetic utility;
- face-to-face/choice modes receive higher synthetic utility than telephone in the base simulation;
- more specialised provider categories receive higher synthetic utility, while consuming more scarce professional capacity conceptually;
- youth and parent coefficients differ for parent involvement to ensure the matched design visibly produces potential disagreement;
- two brief contacts have higher base synthetic utility than zero, while four contacts show diminishing value;
- cost has negative synthetic utility.

**The magnitudes are invented for demonstration.** They are not calibrated to a published TAYA-aged sample and must never be reported as evidence.

### Study 1 synthetic data

- 45 development interview records are synthetic coded summaries, not quotations.
- 25 cognitive-testing records include synthetic comprehension/burden scores and wording/design issues.
- 100 matched pilot dyads each complete 8 synthetic choice tasks from both youth and parent perspectives.

### Study 2 synthetic data

- 1,500 matched dyads are generated with age, sex, state, metro/regional status, area-SES quintile, prior service use and a synthetic GAD-7 descriptor.
- Each youth and parent completes 8 DCE tasks.
- Choice and Stage 2 responses are simulated from the illustrative preference functions plus random error.

### Study 3 synthetic data

The selected **demonstration** configuration is:

- first TAYA contact within 1 week;
- face-to-face;
- provisional psychologist under supervision;
- parent joins first contact + agreed summary;
- two additional brief engagement contacts;
- AUD0 family pathway cost.

This is **not claimed to be the configuration the real Study 2 will select**.

The 80 synthetic records are intentionally constructed as a successful-but-imperfect feasibility demonstration. The generator fixes 53 synthetic starters and 43 6-week reviews so collaborators can see the base Go rule operate. This is not a forecast of real recruitment, acceptance or engagement.

Synthetic provider AIM/IAM/FIM, fidelity, costs and exploratory GAD-7 values are included to demonstrate the planned data architecture. The symptom values are generated with random variation/regression-to-the-mean structure, not a treatment-effect parameter.

## 6. Study 3 exercises shown in the tool

These are **TAYA access-and-engagement exercises**, not clinical anxiety-treatment modules:

1. **Orientation: what TAYA is and is not** — clarify the pathway, consent/assent boundaries, configuration and next steps.
2. **What matters to me** — identify one practical goal for making support easier to start/use.
3. **My support map** — identify preferred people, contact method and practical supports around appointments.
4. **Barrier plan** — identify a likely attendance/engagement barrier and a concrete response plan.
5. **Parent/carer agreement** — record practical parent support and agreed information sharing within safety/legal duties.
6. **Brief check-in** — review whether the pathway is working and whether navigation/escalation is needed.
7. **Six-week pathway review** — review commencement, contacts, service fit, safety and next-step pathway needs.

The exercises deliberately avoid pretending that TAYA provides a new anxiety treatment. Evidence-based clinical care remains under Clinic governance.

## 7. Professional-time demonstration

The proposal’s high-contact Study 3 calculation uses:

- up to 100 eligibility/safety assessments × 45 minutes = 75 direct hours;
- 80 enrolled dyads × (30-minute first/orientation contact + up to four 15-minute engagement contacts + 30-minute 6-week review) = 160 direct hours;
- total direct TAYA-specific time = 235 hours;
- +25% documentation/supervision and +15% contingency ≈ 338 hours.

The proposal specifies a **0.30 FTE Year-2 research-practitioner allocation**. The interactive demo uses **500 available TAYA hours** as an explicit synthetic planning ceiling so the capacity visualisation has a denominator. That 500-hour value is **not a confirmed Clinic commitment**.

For generic TAYA-STEPS scenarios, a synthetic hourly direct-service cost is used. This is a user-editable planning input and is not a University of Newcastle wage quote or Clinic fee.

## 8. Go / Modify / Stop implementation

The demonstration implements the proposal’s criteria:

- at least 72 of the planned 80 evaluation dyads enrolled by Month 20;
- at least 60% commencement among enrolled eligible dyads offered TAYA;
- at least 70% of starters completing the 6-week review;
- at least 80% pathway-process fidelity;
- at least 70% youth acceptability;
- at least 70% parent/carer acceptability;
- no unresolved serious TAYA-attributable safety/privacy event;
- TAYA-specific professional time within confirmed capacity.

One remediable shortfall leads to **Modify**. A non-remediable safety/feasibility/capacity problem leads to **Stop**. Meeting the feasibility criteria does not establish clinical effectiveness; it supports progression to a later effectiveness/implementation study.

## 9. Reproducibility

Run:

```bash
python generate_synthetic_data.py
```

The same fixed seed recreates the synthetic datasets and `simulation_parameters.json`.
