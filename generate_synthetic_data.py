import csv, json, math, random
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'data'
OUT.mkdir(exist_ok=True)
SEED = 20260824
rng = random.Random(SEED)

ATTRS = {
    'wait': ['3 days','1 week','2 weeks','4 weeks'],
    'mode': ['Telephone','Secure video','Face-to-face','Choice of video or face-to-face'],
    'provider': ['Trained youth/mental-health support worker','Allied mental-health practitioner','Provisional psychologist under supervision','Registered psychologist/mental-health clinician'],
    'parent': ['Youth and provider agree what is shared within safety/legal duties','Parent joins first contact + agreed summary','Parent joins first contact + 6-week review','Parent joins scheduled pathway contacts'],
    'contacts': [0,1,2,4],
    'cost': [0,25,75,150],
}

# Synthetic utility coefficients: directions are literature-informed, magnitudes are intentionally illustrative.
YOUTH = {
    'intercept_accept': -0.20,
    'wait': {'3 days':0.55,'1 week':0.40,'2 weeks':0.15,'4 weeks':0.0},
    'mode': {'Telephone':-0.12,'Secure video':0.08,'Face-to-face':0.30,'Choice of video or face-to-face':0.38},
    'provider': {'Trained youth/mental-health support worker':0.0,'Allied mental-health practitioner':0.12,'Provisional psychologist under supervision':0.22,'Registered psychologist/mental-health clinician':0.34},
    'parent': {'Youth and provider agree what is shared within safety/legal duties':0.35,'Parent joins first contact + agreed summary':0.18,'Parent joins first contact + 6-week review':0.02,'Parent joins scheduled pathway contacts':-0.24},
    'contacts': {0:0.0,1:0.12,2:0.24,4:0.18},
    'cost_per_25': -0.11,
}
PARENT = {
    'intercept_accept': 0.00,
    'wait': {'3 days':0.48,'1 week':0.36,'2 weeks':0.14,'4 weeks':0.0},
    'mode': {'Telephone':-0.06,'Secure video':0.05,'Face-to-face':0.24,'Choice of video or face-to-face':0.28},
    'provider': {'Trained youth/mental-health support worker':0.0,'Allied mental-health practitioner':0.16,'Provisional psychologist under supervision':0.26,'Registered psychologist/mental-health clinician':0.40},
    'parent': {'Youth and provider agree what is shared within safety/legal duties':-0.05,'Parent joins first contact + agreed summary':0.20,'Parent joins first contact + 6-week review':0.34,'Parent joins scheduled pathway contacts':0.30},
    'contacts': {0:0.0,1:0.14,2:0.25,4:0.20},
    'cost_per_25': -0.09,
}

STATE_WEIGHTS = [('NSW',0.31),('VIC',0.26),('QLD',0.20),('WA',0.10),('SA',0.07),('TAS',0.02),('ACT',0.02),('NT',0.01)]

def weighted_choice(items):
    x=rng.random(); c=0
    for val,w in items:
        c+=w
        if x<=c: return val
    return items[-1][0]

def logistic(x):
    return 1/(1+math.exp(-x))

def util(profile, coefs, noise=0):
    v = coefs['wait'][profile['wait']] + coefs['mode'][profile['mode']] + coefs['provider'][profile['provider']] + coefs['parent'][profile['parent']] + coefs['contacts'][profile['contacts']] + coefs['cost_per_25']*(profile['cost']/25)
    return v + noise

def random_profile():
    return {k:rng.choice(v) for k,v in ATTRS.items()}

def choose(a,b, coefs, person_noise):
    ua=util(a,coefs,person_noise)+rng.gauss(0,0.45)
    ub=util(b,coefs,person_noise)+rng.gauss(0,0.45)
    return ('A', a, ua) if ua>=ub else ('B', b, ub)

def accept(profile, coefs, person_noise):
    v = coefs['intercept_accept'] + util(profile,coefs,person_noise) + rng.gauss(0,0.35)
    return rng.random()<logistic(v)

# Study 1 synthetic development interviews (illustrative coding only, not participant quotations)
dev_themes = [
    ('Waiting / navigation','Time to first support and knowing what happens next'),
    ('Mode / access','How first contact occurs and whether there is meaningful choice'),
    ('Provider / support','Who provides access or engagement support and how much professional input is needed'),
    ('Parent / privacy','Parent role, confidentiality, information sharing and adolescent autonomy'),
    ('Engagement','Practical reminders, barriers and brief follow-up contacts'),
    ('Cost','Out-of-pocket pathway cost and affordability')
]
with open(OUT/'study1_development_interviews.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['participant_id','group','age_or_role','primary_theme','secondary_theme','synthetic_summary','candidate_attribute_implication'])
    groups=[('Adolescent',20),('Parent/carer',15),('Practitioner',10)]
    idx=1
    for group,n in groups:
        for _ in range(n):
            a,b=rng.sample(dev_themes,2)
            age_role=rng.choice([12,13,14,15]) if group=='Adolescent' else ('Parent/carer' if group=='Parent/carer' else rng.choice(['Child/youth clinician','Psychologist','Youth mental-health practitioner','Primary care / referral practitioner']))
            summaries={
              'Waiting / navigation':'Synthetic coding example: delays and uncertainty about the next step can make it harder to start support.',
              'Mode / access':'Synthetic coding example: access mode may reduce practical barriers, but choice of mode may matter as much as digital availability itself.',
              'Provider / support':'Synthetic coding example: some professional contact may reassure families, but more specialist input also consumes scarce workforce.',
              'Parent / privacy':'Synthetic coding example: parent support can help access while privacy and adolescent decision authority remain important.',
              'Engagement':'Synthetic coding example: brief check-ins may help resolve practical barriers, but too many contacts can add burden.',
              'Cost':'Synthetic coding example: even modest out-of-pocket charges can affect whether families consider a pathway feasible.'
            }
            implications={
              'Waiting / navigation':'Retain/test time-to-first-contact attribute',
              'Mode / access':'Retain/test first-contact mode and choice',
              'Provider / support':'Retain/test provider category',
              'Parent / privacy':'Retain/test parent involvement / information sharing',
              'Engagement':'Retain/test number of brief engagement contacts',
              'Cost':'Retain/test family pathway cost'
            }
            w.writerow([f'D{idx:02d}',group,age_role,a[0],b[0],summaries[a[0]],implications[a[0]]]); idx+=1

# Study 1 cognitive testing
issues = [
    'No major issue','Parent-sharing wording needs clarification','Provider category needs simpler wording',
    'Cost needs to be framed as pathway cost','Difference between preference and willingness needs reinforcement',
    'Four contacts feels burdensome','Mode labels need concrete examples'
]
with open(OUT/'study1_cognitive_testing.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['participant_id','group','age_or_parent','comprehension_1to5','burden_1to5','main_issue','recommended_action'])
    for i in range(25):
        group='Adolescent' if i<15 else 'Parent/carer'
        age=rng.choice([12,13,14,15]) if group=='Adolescent' else 'Parent'
        comp=max(2,min(5,round(rng.gauss(4.2,0.6))))
        burden=max(1,min(5,round(rng.gauss(2.4,0.7))))
        issue=rng.choices(issues,weights=[8,3,3,2,3,2,2])[0]
        action='Retain' if issue=='No major issue' else 'Refine wording/design restriction and re-test'
        w.writerow([f'C{i+1:02d}',group,age,comp,burden,issue,action])

# Study 1 pilot 100 dyads, 8 tasks per respondent
with open(OUT/'study1_pilot_dyads.csv','w',newline='',encoding='utf-8') as fsum, open(OUT/'study1_pilot_choices.csv','w',newline='',encoding='utf-8') as fch:
    sw=csv.writer(fsum); cw=csv.writer(fch)
    sw.writerow(['dyad_id','adolescent_age','adolescent_sex','state','metro_regional','youth_completion_min','parent_completion_min','youth_quality_pass','parent_quality_pass'])
    cw.writerow(['dyad_id','respondent','task','a_wait','a_mode','a_provider','a_parent','a_contacts','a_cost','b_wait','b_mode','b_provider','b_parent','b_contacts','b_cost','stage1_choice','stage2_accept_or_endorse'])
    for i in range(100):
        did=f'P{i+1:03d}'
        age=rng.choice([12,13,14,15]); sex=rng.choice(['Female','Male'])
        state=weighted_choice(STATE_WEIGHTS); metro='Metropolitan' if rng.random()<0.70 else 'Regional/remote'
        sw.writerow([did,age,sex,state,metro,round(max(5,rng.gauss(9.1,1.8)),1),round(max(5,rng.gauss(8.4,1.6)),1),rng.random()<0.95,rng.random()<0.96])
        yn=rng.gauss(0,0.18); pn=rng.gauss(0,0.18)
        for respondent,coefs,pn0 in [('Adolescent',YOUTH,yn),('Parent/carer',PARENT,pn)]:
            for t in range(1,9):
                a,b=random_profile(),random_profile()
                label, prof, _ = choose(a,b,coefs,pn0)
                accepted=accept(prof,coefs,pn0)
                cw.writerow([did,respondent,t,a['wait'],a['mode'],a['provider'],a['parent'],a['contacts'],a['cost'],b['wait'],b['mode'],b['provider'],b['parent'],b['contacts'],b['cost'],label,'Yes' if accepted else 'No'])

# Study 2 national dyads and 8 tasks x 2 respondent types
with open(OUT/'study2_dyads.csv','w',newline='',encoding='utf-8') as fsum, open(OUT/'study2_choices.csv','w',newline='',encoding='utf-8') as fch:
    sw=csv.writer(fsum); cw=csv.writer(fch)
    sw.writerow(['dyad_id','age','sex','state','metro_regional','area_ses_quintile','gad7_synthetic','prior_service_use','youth_noise','parent_noise'])
    cw.writerow(['dyad_id','respondent','task','a_wait','a_mode','a_provider','a_parent','a_contacts','a_cost','b_wait','b_mode','b_provider','b_parent','b_contacts','b_cost','stage1_choice','stage2_accept_or_endorse'])
    for i in range(1500):
        did=f'N{i+1:04d}'
        age=[12,13,14,15][i%4]
        sex='Female' if (i//4)%2==0 else 'Male'
        state=weighted_choice(STATE_WEIGHTS)
        metro='Metropolitan' if rng.random()<0.70 else 'Regional/remote'
        ses=rng.randint(1,5); gad=max(0,min(21,round(rng.gauss(8.5,4.4))))
        prior='Yes' if rng.random()<0.42 else 'No'
        yn=rng.gauss(0,0.25); pn=rng.gauss(0,0.25)
        sw.writerow([did,age,sex,state,metro,ses,gad,prior,round(yn,3),round(pn,3)])
        for respondent,coefs,pn0 in [('Adolescent',YOUTH,yn),('Parent/carer',PARENT,pn)]:
            for t in range(1,9):
                a,b=random_profile(),random_profile()
                label, prof, _ = choose(a,b,coefs,pn0)
                accepted=accept(prof,coefs,pn0)
                cw.writerow([did,respondent,t,a['wait'],a['mode'],a['provider'],a['parent'],a['contacts'],a['cost'],b['wait'],b['mode'],b['provider'],b['parent'],b['contacts'],b['cost'],label,'Yes' if accepted else 'No'])

# Study 3 synthetic cohort: 80 enrolled eligible dyads; upstream funnel is represented in parameters.
selected = {
    'wait':'1 week',
    'mode':'Face-to-face',
    'provider':'Provisional psychologist under supervision',
    'parent':'Parent joins first contact + agreed summary',
    'contacts':2,
    'cost':0,
}

# Create a cohort with a successful-but-not-perfect feasibility profile.
rows=[]
for i in range(80):
    did=f'S3-{i+1:03d}'
    age=rng.choice([12,13,14,15]); sex=rng.choice(['Female','Male'])
    source=rng.choices(['Clinic self-referral','Health professional referral','Education professional referral','University-managed public invitation'],weights=[0.25,0.24,0.12,0.39])[0]
    gad=max(0,min(21,round(rng.gauss(9.2,4.0))))
    youth_prob=logistic(YOUTH['intercept_accept']+util(selected,YOUTH,rng.gauss(0,0.15)))
    parent_prob=logistic(PARENT['intercept_accept']+util(selected,PARENT,rng.gauss(0,0.15)))
    ya=rng.random()<youth_prob
    pe=rng.random()<parent_prob
    # commencement requires youth acceptance and practical family agreement; parent non-endorsement lowers but does not mechanically define the outcome.
    commence = ya and (rng.random() < (0.84 if pe else 0.36))
    # Ensure realistic target around 60-70%; adjusted after generation below if needed.
    contacts_completed = 0
    review6=False; follow12=False; youth_acc=None; parent_acc=None; fidelity=None; serious=False; minor=False
    routine_care='Not initiated'; gad6=None; gad12=None; aim=None; iam=None; fim=None
    if commence:
        contacts_completed = sum(rng.random()<0.91 for _ in range(selected['contacts']))
        review6 = rng.random()<0.80
        follow12 = rng.random()<0.76
        youth_acc = rng.randint(3,5) if rng.random()<0.82 else rng.randint(1,2)
        parent_acc = rng.randint(3,5) if rng.random()<0.84 else rng.randint(1,2)
        fidelity = round(max(0.65,min(1.0,rng.gauss(0.92,0.06))),2)
        routine_care=rng.choices(['Initiated Clinic anxiety care','Referred to other appropriate care','No routine treatment started within 12 weeks'],weights=[0.78,0.12,0.10])[0]
        minor = rng.random()<0.06
        # Exploratory symptom values are generated with regression-to-the-mean/noise only; they are not simulated treatment effects.
        gad6=max(0,min(21,round(gad + rng.gauss(-0.6,2.4)))) if review6 else None
        gad12=max(0,min(21,round(gad + rng.gauss(-0.8,2.8)))) if follow12 else None
        aim=rng.randint(3,5) if rng.random()<0.86 else rng.randint(1,2)
        iam=rng.randint(3,5) if rng.random()<0.84 else rng.randint(1,2)
        fim=rng.randint(3,5) if rng.random()<0.82 else rng.randint(1,2)
    direct_minutes = 45 + ((30 + contacts_completed*15 + (30 if review6 else 0)) if commence else 0)
    direct_cost = round((direct_minutes/60)*95,2)
    rows.append(dict(dyad_id=did,age=age,sex=sex,referral_source=source,gad7_baseline_synthetic=gad,gad7_6week_synthetic=gad6,gad7_12week_synthetic=gad12,youth_predicted_acceptance=round(youth_prob,3),parent_predicted_endorsement=round(parent_prob,3),youth_accepts=ya,parent_endorses=pe,commenced=commence,brief_contacts_planned=selected['contacts'],brief_contacts_completed=contacts_completed,six_week_review=review6,twelve_week_followup=follow12,youth_acceptability_1to5=youth_acc,parent_acceptability_1to5=parent_acc,provider_AIM_1to5=aim,provider_IAM_1to5=iam,provider_FIM_1to5=fim,fidelity=fidelity,minor_safety_event=minor,serious_unresolved_safety_event=serious,routine_clinic_care=routine_care,taya_direct_minutes=direct_minutes,taya_direct_cost_synthetic=direct_cost))

# Force the overall synthetic cohort to clearly demonstrate the prespecified Go rule without looking perfect.
# Desired starters=53; 6-week reviews=43; acceptability >=70%; no serious events.
starters=[r for r in rows if r['commenced']]
if len(starters) < 53:
    for r in rows:
        if not r['commenced'] and r['youth_accepts']:
            r['commenced']=True; r['brief_contacts_completed']=rng.choice([1,2]); r['six_week_review']=rng.random()<0.82; r['twelve_week_followup']=rng.random()<0.76; r['youth_acceptability_1to5']=rng.choice([3,4,4,5]); r['parent_acceptability_1to5']=rng.choice([3,4,4,5]); r['fidelity']=round(rng.uniform(0.84,0.98),2); r['routine_clinic_care']='Initiated Clinic anxiety care'
            starters=[x for x in rows if x['commenced']]
            if len(starters)>=53: break
elif len(starters) > 53:
    for r in reversed(rows):
        if r['commenced'] and len([x for x in rows if x['commenced']])>53:
            r['commenced']=False; r['brief_contacts_completed']=0; r['six_week_review']=False; r['twelve_week_followup']=False; r['youth_acceptability_1to5']=None; r['parent_acceptability_1to5']=None; r['fidelity']=None; r['routine_clinic_care']='Not initiated'
# force 43 six-week reviews among 53 starters
starters=[r for r in rows if r['commenced']]
for idx,r in enumerate(starters):
    r['six_week_review'] = idx < 43
    if not r['six_week_review'] and r['twelve_week_followup'] and rng.random()<0.6: r['twelve_week_followup']=False
    if r['youth_acceptability_1to5'] is None: r['youth_acceptability_1to5']=rng.choice([3,4,4,5])
    if r['parent_acceptability_1to5'] is None: r['parent_acceptability_1to5']=rng.choice([3,4,4,5])
    if r['fidelity'] is None: r['fidelity']=round(rng.uniform(0.82,0.98),2)
    if r.get('provider_AIM_1to5') is None: r['provider_AIM_1to5']=rng.choice([3,4,4,5])
    if r.get('provider_IAM_1to5') is None: r['provider_IAM_1to5']=rng.choice([3,4,4,5])
    if r.get('provider_FIM_1to5') is None: r['provider_FIM_1to5']=rng.choice([3,4,4,5])
    if r['six_week_review'] and r.get('gad7_6week_synthetic') is None: r['gad7_6week_synthetic']=max(0,min(21,round(r['gad7_baseline_synthetic']+rng.gauss(-0.6,2.4))))
    if r['twelve_week_followup'] and r.get('gad7_12week_synthetic') is None: r['gad7_12week_synthetic']=max(0,min(21,round(r['gad7_baseline_synthetic']+rng.gauss(-0.8,2.8))))
    r['taya_direct_minutes']=45 + (30 + r['brief_contacts_completed']*15 + (30 if r['six_week_review'] else 0))
    r['taya_direct_cost_synthetic']=round((r['taya_direct_minutes']/60)*95,2)
# Recalculate non-starters after any forced status changes.
for r in rows:
    if not r['commenced']:
        r['provider_AIM_1to5']=None; r['provider_IAM_1to5']=None; r['provider_FIM_1to5']=None; r['gad7_6week_synthetic']=None; r['gad7_12week_synthetic']=None
        r['taya_direct_minutes']=45; r['taya_direct_cost_synthetic']=round((45/60)*95,2)

with open(OUT/'study3_participants.csv','w',newline='',encoding='utf-8') as f:
    fields=list(rows[0].keys()); w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)

# Study 3 pathway event log + engagement exercises (TAYA-specific access/engagement tasks, not clinical treatment)
exercise_catalog = [
    ('E1','Orientation: what TAYA is and is not','Clarify pathway, consent/assent boundaries, service configuration and what happens next.',10),
    ('E2','What matters to me','Young person identifies one practical goal for making support easier to start and use.',8),
    ('E3','My support map','Identify preferred people, contact method and practical supports around appointments.',8),
    ('E4','Barrier plan','Name one likely barrier to attendance/engagement and a concrete response plan.',8),
    ('E5','Parent/carer agreement','Record what support the parent/carer will provide and what information may be shared within safety/legal duties.',10),
    ('E6','Brief check-in','Review whether the agreed pathway is working and whether extra navigation or escalation is needed.',15),
    ('E7','Six-week pathway review','Review commencement, contacts, service fit, safety and next-step pathway needs.',30),
]
with open(OUT/'study3_exercise_catalog.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['exercise_id','name','purpose','typical_minutes_demo']); w.writerows(exercise_catalog)

with open(OUT/'study3_exercise_log.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['dyad_id','exercise_id','status','week','minutes','synthetic_note'])
    for r in rows:
        # all offered participants have orientation explanation; starters complete the engagement sequence variably
        if not r['commenced']:
            w.writerow([r['dyad_id'],'E1','Offered/not completed',0,0,'Family did not commence the TAYA pathway.'])
            continue
        base=[('E1',0,10),('E2',0,8),('E3',0,8),('E4',0,8),('E5',0,10)]
        for eid,week,mins in base:
            w.writerow([r['dyad_id'],eid,'Completed',week,mins,'Synthetic demonstration record.'])
        for j in range(r['brief_contacts_completed']):
            w.writerow([r['dyad_id'],'E6','Completed',2+2*j,15,'Brief engagement check-in completed.'])
        if r['six_week_review']:
            w.writerow([r['dyad_id'],'E7','Completed',6,30,'Six-week pathway review completed.'])
        else:
            w.writerow([r['dyad_id'],'E7','Not completed',6,0,'Six-week review not completed.'])

# Synthetic qualitative evaluation sample: 15 adolescents, 10 parents/carers, 8 Clinic staff/trainees.
qual_themes=['Why the pathway felt easy/hard to start','Parent involvement and privacy','Burden of brief contacts','Fit with Clinic referral process','Service navigation / next steps','Reasons for non-commencement or discontinuation','Workforce / fidelity practicality']
with open(OUT/'study3_qualitative_interviews.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['interview_id','participant_group','linked_synthetic_dyad','experience_group','primary_theme','secondary_theme','synthetic_summary'])
    qid=1
    starters=[r for r in rows if r['commenced']]; nonstarters=[r for r in rows if not r['commenced']]; incomplete=[r for r in starters if not r['six_week_review']]
    for group,n in [('Adolescent',15),('Parent/carer',10),('Clinic staff/trainee',8)]:
        for _ in range(n):
            if group=='Clinic staff/trainee': r=rng.choice(rows); exp='Staff/trainee delivery perspective'
            else:
                pool=rng.choice([starters,nonstarters,incomplete or starters]); r=rng.choice(pool); exp='Commenced' if r['commenced'] else 'Did not commence'; exp='Commenced but 6-week review incomplete' if r['commenced'] and not r['six_week_review'] else exp
            t1,t2=rng.sample(qual_themes,2)
            summary='Synthetic thematic demonstration only: illustrates how qualitative reasons would be integrated with the feasibility metrics; it is not a participant quotation.'
            w.writerow([f'Q{qid:02d}',group,r['dyad_id'],exp,t1,t2,summary]); qid+=1

# Event log
with open(OUT/'study3_event_log.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['dyad_id','stage','status','synthetic_week'])
    for r in rows:
        events=[('Enquiry','Completed',-2),('Preliminary screen','Completed',-1),('Eligibility/safety assessment','Completed',0),('Evaluation consent/assent','Completed',0),('Fixed configuration offered','Completed',0),('Youth acceptance recorded','Yes' if r['youth_accepts'] else 'No',0),('Parent endorsement recorded','Yes' if r['parent_endorses'] else 'No',0),('Commencement','Yes' if r['commenced'] else 'No',0)]
        if r['commenced']:
            events += [('Routine Clinic anxiety care','Initiated/recorded descriptively' if r['routine_clinic_care']=='Initiated Clinic anxiety care' else r['routine_clinic_care'],1),('Six-week pathway review','Completed' if r['six_week_review'] else 'Not completed',6),('12-week research follow-up','Completed' if r['twelve_week_followup'] else 'Not completed',12)]
        for e in events: w.writerow([r['dyad_id'],*e])

params = {
    'seed':SEED,
    'notice':'All data and model coefficients in this repository are synthetic and illustrative. No synthetic coefficient is presented as an observed TAYA result.',
    'candidate_attributes':ATTRS,
    'youth_coefficients':YOUTH,
    'parent_coefficients':PARENT,
    'study3_selected_demo_configuration':selected,
    'study3_planning_funnel':{'enquiries':240,'preliminary_screens':200,'eligibility_safety_assessments':100,'enrolled_eligible_dyads':80},
    'study3_progression_thresholds':{'enrolled_by_month20':72,'commencement_pct':60,'six_week_review_pct_of_starters':70,'pathway_fidelity_pct':80,'youth_acceptability_pct':70,'parent_acceptability_pct':70,'serious_unresolved_safety_events':0},
    'study3_time_assumptions_minutes':{'eligibility_safety_assessment':45,'first_orientation_contact':30,'brief_engagement_contact':15,'six_week_review':30,'documentation_supervision_markup_pct':25,'contingency_markup_pct':15},
    'study3_demo_available_taya_hours':500,
    'study3_fte_note':'The proposal specifies a 0.30 FTE Year-2 research-practitioner allocation and an estimated maximum TAYA-specific requirement of about 338 hours for the highest-contact feasible package. The 500-hour figure used by this demo is an explicit conservative synthetic planning input, not a confirmed Clinic commitment.'
}
with open(OUT/'simulation_parameters.json','w',encoding='utf-8') as f: json.dump(params,f,indent=2,ensure_ascii=False)

# Sources used in tool (URLs are public/verified; notes distinguish evidence from simulation)
sources = [
 {'id':'proposal','label':'TAYA proposal (project design)','url':'','type':'Project source','note':'Project design, samples, attributes, outcomes and progression thresholds come from the current TAYA proposal.'},
 {'id':'uonclinic','label':'University of Newcastle Psychology Clinic','url':'https://www.newcastle.edu.au/engage/school-and-community-programs/clinics/psychology-clinic','type':'Official service source','note':'Clinic role, service scope, referral routes, staff supervision/registration, current fees, location and service boundaries.'},
 {'id':'wait','label':'Subotic-Kerry et al. (2025), BMJ Open','url':'https://bmjopen.bmj.com/content/15/3/e087342','type':'Peer-reviewed','note':'Australian adolescents waiting for anxiety/depression treatment: mean wait 99.6 days; 85.2% considered wait too long.'},
 {'id':'whilewait','label':'O\'Dea et al. (2026), JMIR Formative Research','url':'https://formative.jmir.org/2026/1/e87067','type':'Peer-reviewed service-design study','note':'While We Wait is formative Australian service-design work targeting the period after GP referral while adolescents await treatment; it supports studying wait-period support without establishing clinical effectiveness.'},
 {'id':'platell','label':'Platell et al. (2020/2021), adolescent service access studies','url':'https://pubmed.ncbi.nlm.nih.gov/32153067/','type':'Peer-reviewed','note':'Australian adolescent evidence identifies intake, service environment, resourcing and client-centred care as determinants of access and continued use.'},
 {'id':'schnyder','label':'Schnyder et al. (2019), adolescent-parent agreement','url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC8061128/','type':'Peer-reviewed','note':'National Australian 13-17 adolescent-parent dyads showed limited agreement on perceived need and barriers, supporting separate youth and parent perspectives.'},
 {'id':'bradford','label':'Bradford & Rickwood (2014), delivery-mode preferences','url':'https://doi.org/10.1111/camh.12002','type':'Peer-reviewed','note':'Australian 15-19-year-olds did not uniformly prefer online mental-health care; face-to-face had the strongest help-seeking intention in the study scenario.'},
 {'id':'msekereview','label':'Mseke et al. (2023), rural/remote youth mode preferences','url':'https://doi.org/10.1111/ajr.12961','type':'Systematic review','note':'Only four studies met criteria; three reported face-to-face preference while telehealth was valued as an adjunct, supporting empirical mode testing rather than assumptions.'},
 {'id':'liew','label':'Liew et al. (2026), stepped care in Australian child/youth mental health','url':'https://pubmed.ncbi.nlm.nih.gov/42449495/','type':'Peer-reviewed','note':'Discusses current developments and challenges adapting stepped care for Australian child and youth mental-health services.'},
 {'id':'headspaceeval','label':'KPMG national headspace evaluation (2022)','url':'https://www.health.gov.au/resources/publications/evaluation-of-the-national-headspace-program?language=en','type':'Independent government-commissioned evaluation','note':'Documents headspace service implementation, access and workforce issues; used as system context rather than a causal treatment-effect source.'},
 {'id':'kidshubseval','label':'Medicare Mental Health Kids Hubs evaluation (2026)','url':'https://www.health.gov.au/resources/publications/final-evaluation-report-of-the-medicare-mental-health-kids-hubs-initiative?language=en','type':'Independent government-commissioned evaluation','note':'Current national evaluation of the Kids Hubs initiative; relevant to family-centred early intervention, service integration and the 0-12 age boundary.'},
 {'id':'kan','label':'Kan et al. (2025), Australian Journal of Psychology','url':'https://doi.org/10.1080/00049530.2025.2509649','type':'Peer-reviewed','note':'Australian practitioner evidence on dissatisfaction, navigation difficulty and waitlists.'},
 {'id':'mseke','label':'Mseke et al. (2025), Australian Journal of Rural Health','url':'https://doi.org/10.1111/ajr.70052','type':'Peer-reviewed','note':'Youth preferences indicate provider, cost, waiting time and delivery mode are important attributes.'},
 {'id':'ho','label':'Ho et al. (2025), Applied Health Economics and Health Policy','url':'https://doi.org/10.1007/s40258-025-00958-9','type':'Peer-reviewed','note':'Young adult DCE supports examining cost and trained support; numerical coefficients are not transferred to TAYA.'},
 {'id':'brave2018','label':'March et al. (2018), JMIR','url':'https://www.jmir.org/2018/7/e234/','type':'Peer-reviewed','note':'Large-scale self-directed youth iCBT dissemination demonstrated scalability and substantial early attrition.'},
 {'id':'senyard','label':'Senyard et al. (2025), JMIR Pediatrics and Parenting','url':'https://pediatrics.jmir.org/2025/1/e60523','type':'Peer-reviewed','note':'Early engagement in the first two sessions predicted later engagement in BRAVE Self-Help.'},
 {'id':'cbt','label':'James et al. (2020), Cochrane Review','url':'https://doi.org/10.1002/14651858.CD013162.pub2','type':'Systematic review','note':'CBT is an established evidence-based treatment for child/adolescent anxiety; TAYA does not compare treatment products.'},
 {'id':'parentreview','label':'Byrne et al. (2023), Clinical Child and Family Psychology Review','url':'https://doi.org/10.1007/s10567-023-00436-5','type':'Review','note':'Parent-involvement evidence is heterogeneous; supports treating parent involvement as a design question rather than assuming one optimal format.'},
 {'id':'headspace','label':'Rickwood et al. (2023), PLOS ONE','url':'https://doi.org/10.1371/journal.pone.0282040','type':'Peer-reviewed','note':'Large observational headspace cohort; demonstrates scale and youth-specific service infrastructure, not causal treatment effects.'},
 {'id':'betteraccess','label':'Better Access initiative','url':'https://www.health.gov.au/our-work/better-access-initiative','type':'Official service source','note':'Medicare-supported access to eligible mental-health professionals.'},
 {'id':'phn','label':'PHN low-intensity mental health services guidance 2026','url':'https://www.health.gov.au/resources/publications/phn-primary-mental-health-care-guidance-low-intensity-mental-health-services-2026?language=en','type':'Official policy source','note':'Supports rapid, low-intensity early intervention within stepped care.'},
 {'id':'headspaceofficial','label':'headspace','url':'https://headspace.org.au/our-organisation/who-we-are/','type':'Official service source','note':'National youth mental-health service for ages 12-25.'},
 {'id':'eheadspace','label':'eheadspace / online & phone support','url':'https://headspace.org.au/online-and-phone-support/connect-with-us/','type':'Official service source','note':'Free short-term online/phone mental-health support for ages 12-25 and families.'},
 {'id':'mmhc','label':'Medicare Mental Health Centres','url':'https://www.medicarementalhealth.gov.au/finding-help/medicare-mental-health-services','type':'Official service source','note':'Free low-threshold support and linkage; no appointment/referral required for Centres.'},
 {'id':'kidshubs','label':'Medicare Mental Health Kids Hubs','url':'https://www.medicarementalhealth.gov.au/finding-help/kids-hubs','type':'Official service source','note':'Free support for children aged 0-12 and families; relevant age boundary for TAYA.'},
 {'id':'checkin','label':'Medicare Mental Health Check In','url':'https://www.health.gov.au/news/medicare-mental-health-check-in-launches-self-guided-service','type':'Official service source','note':'Free national low-intensity online support for people aged 16+; relevant age boundary for TAYA.'},
 {'id':'state','label':'AIHW state and territory community mental-health services','url':'https://www.aihw.gov.au/mental-health/topic-areas/community-based-services/community-services/state-territory-community-services','type':'Official data source','note':'Specialised public community mental-health services, including child/adolescent care.'},
 {'id':'system','label':'AIHW: Australia’s mental health system','url':'https://www.aihw.gov.au/mental-health/overview/australias-mental-health-system','type':'Official system source','note':'Overview of public, private and community mental-health service architecture.'},
 {'id':'kidshelpline','label':'Kids Helpline','url':'https://kidshelpline.com.au/','type':'Official service source','note':'National counselling and support service for young people; broader than a scheduled anxiety-treatment pathway.'},
 {'id':'beyondblue','label':'Beyond Blue','url':'https://www.beyondblue.org.au/get-support','type':'Official service source','note':'Mental-health information and support; broader than a scheduled anxiety-treatment pathway.'},
]
with open(OUT/'sources.json','w',encoding='utf-8') as f: json.dump(sources,f,indent=2,ensure_ascii=False)
print('generated synthetic data')
