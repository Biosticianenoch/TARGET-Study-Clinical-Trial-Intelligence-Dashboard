# TARGET Study Clinical Trial Intelligence Dashboard

### A Multi-Country Epidemiological and Biostatistical Monitoring Platform for Childhood Diarrhoea and Malnutrition

<p align="center">

**An interactive clinical trial monitoring and health data intelligence platform built with Python and Streamlit.**

</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Management-150458?logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Visualisation-3F4F75?logo=plotly)
![Status](https://img.shields.io/badge/Status-Portfolio%20Demonstration-orange)
![License](https://img.shields.io/badge/License-Not%20Specified-lightgrey)

</p>

---

## 1. Project Overview

The **TARGET Study Clinical Trial Intelligence Dashboard** is an interactive, multi-module epidemiological and biostatistical monitoring platform developed using Python, Streamlit, Pandas, NumPy, Plotly, and complementary statistical analysis libraries.

The platform demonstrates how clinical trial data can be transformed into actionable information through interactive visualisation, epidemiological monitoring, statistical modelling, survival analysis, safety surveillance, and geographical analysis.

The project is designed around a multi-country clinical research scenario involving childhood diarrhoea and malnutrition in Kenya and Tanzania.

It provides an integrated environment for exploring key dimensions of clinical trial monitoring, including:

- Participant screening and recruitment.
- Study enrolment and participant demographics.
- Baseline clinical characteristics.
- Treatment allocation.
- Clinical outcomes and recovery patterns.
- Time-to-event analysis.
- Hospitalisation and mortality monitoring.
- Adverse event surveillance.
- Geospatial distribution of study sites.
- Statistical modelling and reporting.
- Data quality assessment.

Rather than presenting clinical trial information as disconnected spreadsheets, the platform demonstrates how different study datasets can be integrated into a unified analytical environment for research monitoring and decision support.

**Important data disclosure:** This repository contains simulated demonstration data created for software development, analytical demonstration, and educational purposes. It does not contain actual TARGET Study, KEMRI, hospital, patient, or clinical trial records. The study design, treatment groups, site information, geographical coordinates, and observed outcomes are illustrative. They must not be interpreted as actual research findings.

---

## 2. Project Objectives

The dashboard was developed to demonstrate the application of epidemiology, biostatistics, data science, and interactive business intelligence techniques in clinical trial monitoring.

The specific objectives are to:

1. Develop an integrated platform for monitoring clinical trial activities across multiple countries.
2. Demonstrate participant recruitment, screening, and enrolment monitoring.
3. Explore demographic and clinical characteristics of enrolled participants.
4. Visualise treatment allocation and compare clinical outcomes across treatment groups.
5. Demonstrate survival analysis and time-to-recovery modelling.
6. Monitor hospitalisation, mortality, and adverse events.
7. Visualise geographical distributions of study sites and participants.
8. Demonstrate the application of statistical modelling to clinical research data.
9. Support exploratory data quality assessment and reporting.
10. Illustrate how interactive dashboards can improve access to complex epidemiological and clinical trial information.

---

## 3. Live Application

**Live Dashboard:**  
https://target-study-clinical-trial-intelligence-dashboard-zl2u2amhe97.streamlit.app/

**GitHub Repository:**  
https://github.com/Biosticianenoch/TARGET-Study-Clinical-Trial-Intelligence-Dashboard

---

## 4. Dashboard Modules and Functionalities

The dashboard is organised into twelve analytical modules.

### 4.1 Executive Overview

Provides a high-level summary of study performance and major clinical indicators.

Key components include:

- Total participants enrolled.
- Participant distribution by country.
- Monthly recruitment trends.
- Participant sex distribution.
- Age distribution.
- Selected clinical outcomes.
- Clinical outcomes by treatment group.
- Clinical outcomes by country.
- Adverse events by treatment group.
- Study site performance summary.

The module provides an initial overview of the study population, recruitment performance, and selected clinical indicators.

### 4.2 Recruitment and Enrolment

Focuses on participant screening, eligibility, recruitment, and enrolment performance.

Analytical components include:

- Screening records.
- Screening outcomes.
- Recruitment trends over time.
- Participant enrolment by country.
- Recruitment performance by study site.
- Screening-to-enrolment patterns.
- Monthly recruitment monitoring.

This module demonstrates how recruitment indicators can be used to assess enrolment progress and identify potential recruitment bottlenecks.

### 4.3 Participant Demographics

Explores the demographic characteristics of enrolled participants.

Variables and indicators include:

- Age in months.
- Sex distribution.
- Country of recruitment.
- Participant distribution across study sites.
- Age distribution across study populations.
- Demographic comparisons between study groups.

The module supports descriptive epidemiological assessment of the study population.

### 4.4 Clinical Characteristics

Provides an exploratory view of participant clinical characteristics and baseline health information.

The module is intended to support:

- Baseline clinical profiling.
- Distribution of clinical measurements.
- Comparisons across countries.
- Comparisons across treatment groups.
- Identification of potential baseline differences.

The availability of individual indicators depends on the variables included in the demonstration dataset.

### 4.5 Treatment Allocation

Explores the distribution of participants across illustrative treatment groups.

Key components include:

- Treatment group distribution.
- Allocation by country.
- Allocation by study site.
- Participant characteristics by treatment group.
- Comparative treatment group summaries.

This module demonstrates treatment allocation monitoring. It does not establish that the illustrative allocation process follows an actual trial randomisation protocol.

### 4.6 Clinical Outcomes

Provides an analytical environment for exploring clinical outcomes during follow-up.

Selected indicators include:

- Clinical recovery by Day 14.
- Time to clinical recovery.
- Treatment failure.
- Hospitalisation during follow-up.
- Mortality by Day 28.
- Outcomes by treatment group.
- Outcomes by country.

The module supports descriptive comparisons of clinical outcomes across the illustrative study population.

### 4.7 Survival Analysis

Demonstrates the application of time-to-event statistical methods in clinical research.

Analytical components include:

- Time-to-recovery analysis.
- Kaplan–Meier survival curves.
- Recovery patterns across treatment groups.
- Median time-to-recovery estimates.
- Log-rank testing for eligible two-group comparisons.
- Cox proportional hazards regression.
- Hazard ratio visualisation.

The module illustrates how survival analysis can be incorporated into clinical trial monitoring.

**Methodological consideration:** Valid survival analysis requires correctly defined event indicators, event times, censoring times, and follow-up periods. Death before recovery may also introduce a competing event. The demonstration analysis should not be interpreted as a definitive treatment-effect analysis without a verified statistical analysis plan and appropriate handling of censoring and competing risks.

### 4.8 Hospitalisation and Mortality

Explores selected serious clinical outcomes during the follow-up period.

Components include:

- Hospitalisation indicators.
- Mortality indicators.
- Distribution of outcomes across countries.
- Comparisons across treatment groups.
- Summary of serious clinical events.

This module demonstrates how important clinical outcomes can be monitored through an integrated reporting interface.

### 4.9 Safety and Adverse Events

Provides an exploratory safety surveillance environment.

Components include:

- Total recorded adverse events.
- Serious adverse event records.
- Adverse event distribution.
- Events by treatment group.
- Events by country.
- Comparative safety summaries.

**Important analytical distinction:** Adverse event counts represent recorded event records, not necessarily the number of participants experiencing an adverse event. Participants may experience multiple events. Participant-level incidence requires deduplication and appropriate denominator calculations.

### 4.10 Geospatial Epidemiology

Explores the geographical distribution of illustrative study sites and participants.

Components include:

- Interactive geographical maps.
- Study site distribution.
- Participant distribution by country.
- Participant counts by study site.
- Geographical comparisons across countries.

The mapping component uses Plotly's interactive mapping functionality.

**Geographical data disclosure:** Site coordinates and location labels are fictional placeholders for dashboard development. They do not identify actual clinical research facilities or approved study locations.

### 4.11 Statistical Modelling

Provides an environment for demonstrating statistical modelling approaches relevant to clinical research.

The module is intended to support exploratory modelling and interpretation of associations between study characteristics and selected outcomes.

Potential extensions include:

- Logistic regression.
- Multivariable regression.
- Generalised linear models.
- Treatment group comparisons.
- Model diagnostics.
- Effect estimates and confidence intervals.

The interpretation of any model must account for the outcome definition, variable coding, missing data, study design, confounding, and assumptions of the selected statistical method.

### 4.12 Data Quality and Reporting

Demonstrates how data quality checks can be incorporated into a clinical trial monitoring platform.

Potential assessment areas include:

- Missing observations.
- Duplicate participant identifiers.
- Variable completeness.
- Data type consistency.
- Invalid or implausible values.
- Participant record consistency.
- Summary reporting.

This module can be extended with protocol-specific validation rules, automated data queries, and exportable monitoring reports.

---

## 5. Technology Stack

The project uses Python-based tools for data processing, statistical analysis, interactive visualisation, and dashboard development.

| Technology | Application |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive dashboard development |
| Pandas | Data manipulation and management |
| NumPy | Numerical computing |
| Plotly | Interactive charts and geographical visualisations |
| OpenPyXL | Excel file handling |
| Statsmodels | Statistical modelling |
| Lifelines | Survival analysis |

### Core Architecture

The platform follows a modular analytical workflow:

1. Data ingestion.
2. Data validation and preprocessing.
3. Integration of study datasets.
4. Epidemiological and biostatistical analysis.
5. Interactive visualisation.
6. Monitoring and reporting.

The architecture is designed to support further development into a more comprehensive clinical research intelligence platform.

---

## 6. Repository Structure

The repository is organised around the main dashboard application and its supporting datasets.

```text
TARGET-Study-Clinical-Trial-Intelligence-Dashboard/
│
├── Dashboard.py
│
├── participants.csv
├── screening.csv
├── recruitment_monthly.csv
├── visits.csv
├── outcomes.csv
├── adverse_events.csv
├── study_sites.csv
│
├── data_dictionary.xlsx
│
├── README.md
├── requirements.txt
├── .gitignore
│
└── TARGET_Study_Dashboard_Dataset.zip
```

### File Descriptions

| File | Description |
|---|---|
| `Dashboard.py` | Main Streamlit dashboard application |
| `participants.csv` | Participant demographic and study allocation information |
| `screening.csv` | Participant screening records |
| `recruitment_monthly.csv` | Monthly recruitment information |
| `visits.csv` | Study visit and follow-up records |
| `outcomes.csv` | Clinical outcome information |
| `adverse_events.csv` | Recorded adverse event information |
| `study_sites.csv` | Illustrative study site metadata |
| `data_dictionary.xlsx` | Dataset variable documentation |
| `requirements.txt` | Python dependencies |
| `README.md` | Project documentation |
| `TARGET_Study_Dashboard_Dataset.zip` | Packaged demonstration datasets |

The dashboard uses these files as its data sources. Their contents and variable definitions should be reviewed using the accompanying data dictionary.

---

## 7. Installation and Setup

You can run the dashboard locally on Windows, Linux, or macOS.

### 7.1 Prerequisites

Ensure you have installed:

- Python 3.
- pip package manager.
- Git.
- A code editor such as Visual Studio Code or PyCharm.

### 7.2 Clone the Repository

Open PowerShell or your terminal and run:

```bash
git clone https://github.com/Biosticianenoch/TARGET-Study-Clinical-Trial-Intelligence-Dashboard.git
```

Navigate into the project directory:

```bash
cd TARGET-Study-Clinical-Trial-Intelligence-Dashboard
```

### 7.3 Create a Virtual Environment

For Windows PowerShell:

```powershell
python -m venv venv
```

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 7.4 Install Dependencies

Install the required packages:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The `requirements.txt` file contains the dashboard's core Python dependencies.

### 7.5 Run the Dashboard

Execute:

```bash
python -m streamlit run Dashboard.py
```

The dashboard should open in your default browser.

If it does not open automatically, navigate to:

```text
http://localhost:8501
```

---

## 8. Dependencies

The principal dependencies are:

```text
streamlit
pandas
numpy
plotly
openpyxl
statsmodels
lifelines
```

To install them individually:

```bash
pip install streamlit pandas numpy plotly openpyxl statsmodels lifelines
```

For reproducible deployment, consider testing the application with a pinned and validated dependency set before releasing a production version.

---

## 9. Data Management and Integration

The demonstration platform integrates multiple datasets representing different components of a clinical trial workflow.

The principal data domains include:

**Participant information:** Demographic and study allocation information.

**Screening information:** Eligibility and screening records.

**Recruitment information:** Monthly enrolment and recruitment indicators.

**Visit information:** Participant follow-up and study visit records.

**Clinical outcomes:** Recovery, treatment failure, hospitalisation, and mortality indicators.

**Safety information:** Adverse event and serious adverse event records.

**Study site information:** Site identifiers, country labels, and illustrative geographical coordinates.

The data integration process relies on appropriate identifiers and compatible variable definitions.

For a real clinical trial deployment, data integration should additionally address:

- Unique participant identifiers.
- Referential integrity.
- Visit-level record consistency.
- Data dictionary standardisation.
- Missing data management.
- Date and time validation.
- Duplicate detection.
- Data provenance and audit trails.
- Role-based access controls.

---

## 10. Statistical and Epidemiological Considerations

Clinical trial dashboards should do more than display charts. Their indicators must be statistically meaningful and consistent with the study protocol.

The following considerations are particularly important when adapting this platform to real clinical research.

### 10.1 Denominator Definitions

Every rate and proportion should have a clearly defined denominator.

For example:

- Recruitment rate should use a clearly defined recruitment target or eligible population.
- Clinical recovery rate should use the appropriate analysis population.
- Adverse event incidence should use participants at risk, not simply total event records.
- Mortality estimates should account for the relevant follow-up period.

### 10.2 Treatment Group Comparisons

Treatment group comparisons should consider:

- Randomisation design.
- Baseline comparability.
- Intention-to-treat population.
- Per-protocol population, where applicable.
- Missing outcome data.
- Confounding and adjustment requirements.
- Prespecified primary and secondary outcomes.

### 10.3 Survival Analysis

Time-to-event analysis requires:

- Clearly specified time origin.
- Clearly defined event.
- Accurate event times.
- Appropriate censoring information.
- Assessment of proportional hazards assumptions where Cox regression is used.
- Consideration of competing risks where relevant.

### 10.4 Missing Data

Missing data should be assessed before statistical modelling.

Depending on the research question and missingness mechanism, suitable approaches may include:

- Complete-case analysis.
- Multiple imputation.
- Sensitivity analysis.
- Explicit reporting of missing observations.

### 10.5 Statistical Interpretation

Exploratory dashboard findings should not automatically be interpreted as causal treatment effects.

Final clinical trial conclusions should be based on an approved statistical analysis plan, appropriate estimands, validated data, and prespecified statistical procedures.

---

## 11. Data Governance, Privacy and Research Ethics

Clinical trial information is sensitive and requires appropriate governance.

This demonstration repository does not provide a validated clinical research data management system.

Before adapting the platform for real-world clinical research, implement appropriate safeguards, including:

- Ethical approval where required.
- Informed consent and applicable participant protections.
- Data protection and confidentiality controls.
- De-identification or pseudonymisation.
- Secure authentication.
- Role-based access controls.
- Encryption in transit and at rest.
- Secure storage and backups.
- Audit logging.
- Data retention and deletion policies.
- Institutional and regulatory compliance.

For research conducted in Kenya, applicable data protection requirements and institutional research governance procedures must be observed. Equivalent requirements should be considered for other participating countries.

**Never upload identifiable participant information, confidential clinical records, or restricted research datasets to this public repository.**

---

## 12. Deployment

The application is built with Streamlit and can be deployed using Streamlit Community Cloud or another compatible hosting environment.

### Streamlit Community Cloud

General deployment workflow:

1. Push the project to a GitHub repository.
2. Sign in to Streamlit Community Cloud.
3. Connect your GitHub account.
4. Select this repository.
5. Select the `main` branch.
6. Set the application entry point to `Dashboard.py`.
7. Deploy the application.
8. Verify that all required datasets and dependencies are accessible.

Repository:

https://github.com/Biosticianenoch/TARGET-Study-Clinical-Trial-Intelligence-Dashboard

Deployment documentation:

https://docs.streamlit.io/deploy/streamlit-community-cloud

### Deployment Considerations

Before public deployment:

- Test the dashboard from a clean environment.
- Confirm all dataset paths resolve correctly.
- Verify all required packages are listed in `requirements.txt`.
- Test each dashboard module.
- Confirm that no confidential information is exposed.
- Validate the application with the deployment environment's Python version.
- Review resource consumption and application performance.

For real clinical trial applications, use an appropriately secured hosting environment with institutional approval and access controls.

---

## 13. Limitations

This project is a portfolio and technical demonstration rather than a validated clinical trial management or regulatory reporting system.

Current limitations include:

1. The data are simulated demonstration records rather than actual clinical trial observations.
2. Study sites and geographical coordinates are illustrative.
3. Treatment allocation and clinical outcomes do not represent actual trial results.
4. Statistical analyses are exploratory demonstrations.
5. The platform is not a substitute for a validated electronic data capture system.
6. It does not independently establish regulatory compliance.
7. It does not replace clinical monitoring, medical review, or an approved statistical analysis plan.
8. Production deployment would require additional authentication, security, validation, auditability, and governance controls.

These limitations should be considered before adapting the project to operational research environments.

---

## 14. Future Development Roadmap

Potential future enhancements include:

- Integration with REDCap, KoboToolbox, and other electronic data capture systems.
- Automated data imports and scheduled data refreshes.
- Advanced participant-level monitoring.
- Protocol deviation monitoring.
- Automated data quality alerts.
- More advanced longitudinal data analysis.
- Mixed-effects and generalised linear mixed models.
- Competing risks and recurrent event analysis.
- Bayesian clinical trial modelling.
- Advanced multivariable survival analysis.
- Interactive study site performance monitoring.
- Downloadable statistical reports.
- Secure user authentication and role-based permissions.
- Database integration using PostgreSQL.
- Automated reporting and notification systems.

The long-term vision is to extend the platform into a more comprehensive clinical research intelligence environment.

---

## 15. Reproducibility and Responsible Use

To reproduce the demonstration:

1. Clone the repository.
2. Install the dependencies.
3. Confirm that the required demonstration datasets are present.
4. Run the Streamlit application.
5. Explore the available dashboard modules.

For reproducibility, users should retain the original dataset files and document any modifications made to the analytical workflow.

Any replacement dataset should be accompanied by an appropriate data dictionary and clearly documented variable definitions.

Results generated from modified datasets may differ from the original demonstration outputs.

---

## 16. Contributing

Contributions that improve the platform's analytical functionality, usability, documentation, and software quality are welcome.

Suggested contribution areas include:

- New clinical trial monitoring indicators.
- Additional epidemiological visualisations.
- Statistical modelling improvements.
- Survival analysis enhancements.
- Data quality validation.
- Performance optimisation.
- User interface improvements.
- Documentation and reproducibility.

### Contribution Workflow

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Test the application.
5. Commit your changes with a descriptive message.
6. Submit a pull request.

Example:

```bash
git checkout -b feature/new-analysis-module
git add .
git commit -m "Add new clinical analysis module"
git push origin feature/new-analysis-module
```

---

## 17. Author and Project Developer

**Enock Bereka**  
Data Scientist | Epidemiologist | Biostatistician

Founder, **DataQuest Solutions**

Specialisation:

- Health Data Science.
- Epidemiology and Biostatistics.
- Clinical Research Analytics.
- Statistical Modelling.
- Machine Learning.
- Python and R Programming.
- Interactive Dashboard Development.
- Geospatial Epidemiology.
- Business Intelligence.

**Professional tagline:**

*I Teach. I Analyze. I Empower Decisions.*

### Connect

- **GitHub:** https://github.com/Biosticianenoch
- **LinkedIn:** https://www.linkedin.com/in/enock-bereka/
- **Website:** https://dataquestsolutions.co.ke/
- **YouTube:** https://www.youtube.com/@EnockDataQuest
- **TikTok:** https://www.tiktok.com/@enockdataquest
- **Facebook:** https://www.facebook.com/DataQuestSolutions

---

## 18. About DataQuest Solutions

**DataQuest Solutions** is a data science, analytics, research, and technology consultancy based in Kenya.

The organisation focuses on helping individuals, researchers, institutions, and businesses leverage data through:

- Data Science and Analytics.
- Epidemiology and Biostatistics.
- Statistical Consulting.
- Machine Learning and Artificial Intelligence.
- Business Intelligence and Dashboard Development.
- Research Data Management.
- Spatial and Geographical Analysis.
- Data Collection Systems.
- Professional Data Science Training.

Website: https://dataquestsolutions.co.ke/

---

## 19. Disclaimer

This project is an independent educational and technical demonstration developed to showcase the application of data science, epidemiology, biostatistics, and interactive dashboard technologies in clinical research monitoring.

It is not an official product of KEMRI, the TARGET Study, any hospital, research institution, or clinical trial sponsor.

The simulated demonstration data, illustrative treatment groups, geographical locations, and analytical outputs must not be presented as actual clinical research findings.

The platform has not been validated for clinical decision-making, regulatory submissions, or operational clinical trial management.

Users adapting the platform for real research must independently validate the data, analytical methods, security controls, and regulatory requirements.

---

## 20. Acknowledgement

This project demonstrates the potential of integrating epidemiological thinking, biostatistical methods, data engineering, and interactive visualisation to strengthen the interpretation and monitoring of clinical research data.

**Transforming complex health data into meaningful intelligence for better research and informed decisions.**

---

<p align="center">

**Developed by Enock Bereka | DataQuest Solutions**

*I Teach. I Analyze. I Empower Decisions.*

</p>
