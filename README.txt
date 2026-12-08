TARGET STUDY DASHBOARD DATASET — SIMULATED / SYNTHETIC
========================================================

This package contains entirely simulated records created for dashboard development and statistical programming practice.
It is NOT actual TARGET Study data, does not describe actual enrolled children, and must not be represented as KEMRI/TARGET Study findings.

Study context used for the scenario:
- Childhood diarrhoea and malnutrition clinical trial
- Kenya and Tanzania
- Illustrative recruitment target: 2,800 randomised participants
- Two generic groups labelled Arm A and Arm B solely to demonstrate trial dashboard functionality

Files:
1. participants.csv       One row per randomised participant (n=2,800)
2. screening.csv          Screening log including 800 simulated screen failures
3. recruitment_monthly.csv Monthly recruitment summaries by country and coded site
4. visits.csv             Longitudinal visit-level records (baseline, days 3, 7, 14, 28; incomplete visits possible)
5. outcomes.csv           One row per participant with simulated clinical outcomes
6. adverse_events.csv     Event-level adverse event records (multiple events per participant possible)
7. study_sites.csv        Coded fictional sites and approximate fictional coordinates for map testing
8. data_dictionary.xlsx   Variable descriptions, units and caveats
9. README.txt             This file

Important assumptions and cautions:
- Actual protocol, treatment arms, eligibility criteria, endpoints, site names, visit schedule and statistical analysis plan have not been supplied.
- "Arm A" and "Arm B" are placeholders, NOT confirmed TARGET Study treatment groups.
- Visit days and outcome definitions are illustrative, NOT confirmed protocol endpoints.
- Site names and coordinates are fictional and must not be used to infer actual study locations.
- The data-generating process includes plausible associations for demonstration only. Apparent treatment differences are randomised simulation artefacts, not evidence of antibiotic efficacy or safety.
- Death and serious adverse events are simulated and should not be used for clinical inference.
- For time-to-event analyses, use a clearly defined event indicator and censoring time. The time_to_recovery_days field is simplified for dashboard demonstrations; do not treat it as a protocol-ready survival endpoint without revising its derivation.
- No direct identifiers, names, phone numbers, addresses or real patient data are included.

Suggested joins:
participants.participant_id = visits.participant_id
participants.participant_id = outcomes.participant_id
participants.participant_id = adverse_events.participant_id
participants.participant_id = screening.participant_id (randomised participants only)
participants.site_id = study_sites.site_id

Recommended first dashboard pages:
Executive overview; Recruitment; Demographics; Clinical characteristics; Treatment allocation; Clinical outcomes; Survival analysis; Hospitalisation and mortality; Safety; Geospatial epidemiology; Statistical modelling; Data quality and reporting.
