# TAYA interactive grant demonstration

**Transition and Youth Anxiety (TAYA): Preference-Informed Design and Feasibility Testing of Early Anxiety Support for Australian Adolescents Aged 12–15 Years**

This repository is a static, GitHub-Pages-ready demonstration of the complete proposed TAYA research pathway:

1. **Study 1** — service-feature development, cognitive testing and a 100 matched-dyad pilot.
2. **Study 2** — a national matched adolescent-parent/carer discrete choice experiment (DCE), targeting up to 1,500 dyads.
3. **TAYA-STEPS** — an interactive service-planning demonstration that converts synthetic preference estimates into acceptance/endorsement, professional time, staffing and cost scenarios.
4. **Study 3** — an end-to-end prospective feasibility demonstration using 80 fully synthetic adolescent-parent/carer dyads and the proposed University of Newcastle Psychology Clinic workflow.
5. **Go / Modify / Stop** — the prespecified Incubator progression logic.

## Deployment-critical fix (24 August 2026)

This build fixes the earlier `Cannot set properties of null (setting 'innerHTML')` failure. The cause was two JavaScript-rendered sections (`developmentThemeBox` and `qualitativeSummary`) that did not have matching HTML containers. Both are now present, and the navigation is wired before data loading so a data-file problem cannot destroy the tabs.

The data loader now resolves files relative to `app.js`, so the application works when deployed in a subdirectory such as `https://mesfingenie.com/TAYA-STEPS-DEMO/`. Script/style URLs also carry a version query to prevent an old cached JavaScript file from being reused after deployment.

### Exact GitHub Pages deployment

Upload the **contents of this folder directly to the published directory/repository root**. `index.html`, `app.js`, `simulation.js`, `styles.css`, `.nojekyll` and the `data/` folder must sit beside one another. Do **not** upload an extra outer `taya-github-demo/` folder unless that is intentionally part of the public URL.

For the current public address, the files should resolve as:

- `/TAYA-STEPS-DEMO/index.html`
- `/TAYA-STEPS-DEMO/app.js`
- `/TAYA-STEPS-DEMO/simulation.js`
- `/TAYA-STEPS-DEMO/styles.css`
- `/TAYA-STEPS-DEMO/data/simulation_parameters.json`
- all remaining CSV/JSON files under `/TAYA-STEPS-DEMO/data/`

After pushing the files, allow GitHub Pages to finish the deployment, then perform a hard refresh once. The versioned script URLs in this build should normally make that unnecessary, but a hard refresh is useful after replacing an earlier broken deployment.

## Important status

This is a **grant-design demonstration, not a clinical system**. All participant records, model coefficients, predicted probabilities, Study 3 outcomes, costs and qualitative records are synthetic. The data are designed to show how the proposed analyses and workflows fit together. They are not TAYA findings, forecasts, clinical outcomes or treatment recommendations.

Published literature and official service information are used to justify *which questions and service features are worth studying*. Numerical preference coefficients are not copied from studies of different populations and are deliberately synthetic.

## Deploy on GitHub Pages

No build system, database or server is required.

1. Create a new GitHub repository.
2. Upload **all files and folders in this repository**, preserving the `data/` folder.
3. In GitHub, open **Settings → Pages**.
4. Under **Build and deployment**, choose **Deploy from a branch**.
5. Select the branch containing the files (usually `main`) and folder `/ (root)`.
6. Save. GitHub will provide the public Pages URL after deployment.

For local testing, run:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000`. Opening `index.html` directly with a `file://` URL will not work reliably because browsers block local data-file requests.

## What collaborators can demonstrate

### Current Australian pathways
The **Current pathways** tab shows all 11 routes considered in the proposal rationale, with links to official or peer-reviewed sources. The point is not that Australia lacks services. The design problem is that services differ in age boundaries, entry processes, costs, provider intensity, waiting, delivery mode and scope.

### Study 1
The Study 1 tab demonstrates the full development sequence:

- 45 synthetic development interview records: 20 adolescents, 15 parents/carers and 10 practitioners;
- 25 synthetic cognitive-testing records: 15 adolescents and 10 parents/carers;
- a 100 matched-dyad synthetic pilot;
- all six candidate attributes and all proposed levels;
- an interactive two-stage DCE task: A/B preference followed by willingness to use/support.

### Study 2
The Study 2 tab contains:

- 1,500 synthetic matched adolescent-parent/carer dyads;
- 24,000 synthetic DCE response records (8 tasks × 2 respondents × 1,500 dyads);
- separate illustrative youth and parent preference models;
- synthetic acceptance/endorsement predictions;
- within-dyad concordance;
- an interactive matched youth-parent task showing why the two respondents should not be collapsed into one “family preference”.

### TAYA-STEPS
All six current candidate attributes can be configured:

- time to first TAYA support contact;
- first-contact mode;
- provider category;
- parent/carer involvement and information sharing;
- number of additional brief engagement contacts;
- family out-of-pocket pathway cost.

The tool then reports synthetic:

- youth acceptance;
- parent endorsement;
- predicted starters under a transparent planning rule;
- professional hours;
- indicative FTE;
- direct service cost;
- cost per predicted starter;
- capacity use.

Up to four scenarios can be saved side-by-side.

### Study 3
The Study 3 tab is deliberately detailed because feasibility is the main Incubator endpoint. It demonstrates:

- the proposed planning funnel: approximately 240 enquiries → 200 preliminary screens → 100 eligibility/safety assessments → 80 eligible evaluation-enrolled dyads;
- one fixed synthetic demonstration configuration chosen from the same attribute structure used in Studies 1–2;
- current University of Newcastle Psychology Clinic infrastructure and service boundaries, with a direct link to the official Clinic page;
- all seven TAYA-specific access/engagement exercises;
- separation of TAYA access/engagement support from routine evidence-based anxiety care;
- all 80 synthetic participants, including non-commencement and incomplete follow-up;
- youth acceptance, parent endorsement, commencement, brief contacts, 6-week review, 12-week follow-up, acceptability, AIM/IAM/FIM, fidelity, safety, professional time, synthetic direct cost and exploratory GAD-7 values;
- 33 synthetic qualitative interview records: 15 adolescents, 10 parents/carers and 8 Clinic staff/trainees.

The **Participant journey** tab lets a collaborator actively run a new synthetic participant through the Study 3 workflow from referral to 12-week follow-up. The record stays only in browser local storage and can be exported as JSON.

### Go / Modify / Stop
The decision tab applies the proposal’s prespecified thresholds to the 80-person synthetic dataset. A stress-test button shows how a remediable shortfall produces **Modify**, while serious safety/capacity failures are treated separately.

## Repository structure

```text
.
├── index.html
├── styles.css
├── simulation.js
├── app.js
├── README.md
├── METHODS_AND_PROVENANCE.md
├── generate_synthetic_data.py
├── .nojekyll
└── data/
    ├── simulation_parameters.json
    ├── sources.json
    ├── study1_development_interviews.csv
    ├── study1_cognitive_testing.csv
    ├── study1_pilot_dyads.csv
    ├── study1_pilot_choices.csv
    ├── study2_dyads.csv
    ├── study2_choices.csv
    ├── study3_participants.csv
    ├── study3_event_log.csv
    ├── study3_exercise_catalog.csv
    ├── study3_exercise_log.csv
    └── study3_qualitative_interviews.csv
```

## Reproduce the synthetic datasets

```bash
python generate_synthetic_data.py
```

The generator uses the fixed seed `20260824`. Re-running it recreates the demonstration data and parameters.

See [METHODS_AND_PROVENANCE.md](METHODS_AND_PROVENANCE.md) for the exact boundary between proposal-derived design, verified public information, literature-informed simulation structure and deliberately synthetic numerical assumptions.
