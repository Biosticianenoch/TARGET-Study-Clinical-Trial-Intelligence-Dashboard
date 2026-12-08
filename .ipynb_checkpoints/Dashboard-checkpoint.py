# TARGET Study Clinical Trial Intelligence Dashboard

from pathlib import Path
import zipfile
import warnings

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

warnings.filterwarnings("ignore")

## ---------------------------------------------------------
## PAGE CONFIGURATION
## ---------------------------------------------------------
st.set_page_config(
    page_title="TARGET Study | Clinical Trial Intelligence",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

NAVY = "#0D2853"
NAVY_DARK = "#081B3A"
ORANGE = "#FF7A38"
TEAL = "#16856A"
BLUE = "#2878B5"
LIGHT_BG = "#F4F6F9"
TEXT = "#263445"
MUTED = "#6B7785"
BORDER = "#DCE2EA"

## ---------------------------------------------------------
## SHINYDASHBOARD-INSPIRED CSS
## ---------------------------------------------------------
st.markdown(f"""
<style>

    [data-testid="stMainBlockContainer"] {{
        padding: 1.6rem 1rem 1rem 1rem;
        max-width: 100%;
    }}
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}
    .stApp {{
        background: {LIGHT_BG};
        color: {TEXT};
    }}
    [data-testid="stHeader"] {{
        background: transparent;
    }}
    [data-testid="stSidebar"] {{
        background: {NAVY_DARK};
        border-right: 1px solid #132D55;
    }}
    [data-testid="stSidebar"] * {{
        color: #FFFFFF !important;
    }}
    [data-testid="stSidebar"] [data-testid="stRadio"] label {{
        padding: 5px 10px;
        border-radius: 5px;
        margin-bottom: 3px;
    }}
    [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {{
        background: #173965;
    }}
    [data-testid="stSidebar"] hr {{
        border-color: #294466;
    }}
    .brand {{
        background: linear-gradient(135deg, {NAVY}, #17477A);
        padding: 20px 18px;
        border-radius: 8px;
        margin-bottom: 18px;
        border-left: 5px solid {ORANGE};
    }}
    .brand-title {{
        color: white;
        font-size: 23px;
        font-weight: 800;
        letter-spacing: 1px;
        margin: 0;
    }}
    .brand-sub {{
        color: #DCE8F6;
        font-size: 10px;
        letter-spacing: 1.4px;
        margin-top: 5px;
    }}
    .top-banner {{
        background: white;
        border-radius: 8px;
        border-left: 5px solid {ORANGE};
        padding: 17px 22px;
        margin: 0 0 18px 0;
        box-shadow: 0 1px 4px rgba(20,40,70,.07);
    }}
    .top-banner h1 {{
        color: {NAVY};
        font-size: 24px;
        font-weight: 800;
        margin: 0;
    }}
    .top-banner p {{
        color: {MUTED};
        margin: 4px 0 0 0;
        font-size: 12px;
    }}
    .section-title {{
        color: {NAVY};
        font-size: 18px;
        font-weight: 750;
        border-bottom: 2px solid {ORANGE};
        padding-bottom: 7px;
        margin: 18px 0 12px 0;
    }}
    .small-note {{
        color: {MUTED};
        font-size: 11px;
    }}
    div[data-testid="stMetric"] {{
        background: white;
        border: 1px solid {BORDER};
        border-top: 4px solid {BLUE};
        border-radius: 7px;
        padding: 13px 15px;
        box-shadow: 0 1px 3px rgba(20,40,70,.04);
    }}
    div[data-testid="stMetric"] label {{
        color: {MUTED} !important;
        font-size: 12px !important;
    }}
    div[data-testid="stMetric"] [data-testid="stMetricValue"] {{
        color: {NAVY};
        font-weight: 800;
    }}
    .panel {{
        background: white;
        border: 1px solid {BORDER};
        border-radius: 8px;
        padding: 14px 16px;
        box-shadow: 0 1px 3px rgba(20,40,70,.04);
        margin-bottom: 12px;
    }}
    .panel-heading {{
        color: {NAVY};
        font-weight: 700;
        font-size: 14px;
        margin-bottom: 8px;
    }}
    .status-pill {{
        display: inline-block;
        background: #E5F4EF;
        color: #08744F;
        padding: 4px 9px;
        border-radius: 20px;
        font-size: 10px;
        font-weight: 700;
    }}
    .stButton > button, .stDownloadButton > button {{
        background: {NAVY};
        color: white;
        border: 0;
        border-radius: 5px;
        font-weight: 600;
    }}
    .stButton > button:hover, .stDownloadButton > button:hover {{
        background: {ORANGE};
        color: white;
    }}
    div[data-testid="stDataFrame"] {{
        border: 1px solid {BORDER};
        border-radius: 7px;
    }}
    footer {{visibility: hidden;}}

        /* PLOTLY CHART AXES AND LABELS */
    .js-plotly-plot .xtick text,
    .js-plotly-plot .ytick text {{
        fill: #26364A !important;
        font-size: 12px !important;
        font-weight: 600 !important;
    }}

    .js-plotly-plot .g-xtitle text,
    .js-plotly-plot .g-ytitle text {{
        fill: #0D2853 !important;
        font-size: 14px !important;
        font-weight: 700 !important;
    }}

    .js-plotly-plot .xaxislayer-above path,
    .js-plotly-plot .yaxislayer-above path {{
        stroke: #52647A !important;
        stroke-width: 1.5px !important;
    }}

    .js-plotly-plot .gridlayer path {{
        stroke: #DCE3EC !important;
        stroke-width: 1px !important;
    }}

    .js-plotly-plot .legend text {{
        fill: #26364A !important;
        font-size: 12px !important;
        font-weight: 600 !important;
    }}
         /* STREAMLIT ALERT VISIBILITY */
    [data-testid="stAlert"] {{
        background: #FFF3CD !important;
        border: 1px solid #E0A000 !important;
        border-left: 6px solid #FF7A38 !important;
        border-radius: 8px !important;
        padding: 16px 18px !important;
        box-shadow: 0 2px 5px rgba(0,0,0,0.08) !important;
    }}

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span,
    [data-testid="stAlert"] li,
    [data-testid="stAlert"] div {{
        color: #563D00 !important;
        font-size: 14px !important;
        font-weight: 600 !important;
        line-height: 1.6 !important;
    }}

    [data-testid="stAlert"] svg {{
        color: #B77900 !important;
        fill: #B77900 !important;
    }}
    
</style>
""", unsafe_allow_html=True)

## ---------------------------------------------------------
## DATA LOCATION AND LOADING
## ---------------------------------------------------------
DEFAULT_BASE = Path(r"C:\Users\ADMIN\OneDrive\Desktop\Streamlit")

def locate_dataset():
    """Find the extracted dataset folder or ZIP in the Streamlit directory."""
    candidates = [
        DEFAULT_BASE / "TARGET_Study_Dashboard_Dataset",
        DEFAULT_BASE / "TARGET_Study_Dashboard_Dataset.zip",
        Path.cwd() / "TARGET_Study_Dashboard_Dataset",
        Path.cwd() / "TARGET_Study_Dashboard_Dataset.zip",
    ]

    for candidate in candidates:
        if candidate.is_dir() and (candidate / "participants.csv").exists():
            return candidate, None
        if candidate.is_file() and candidate.suffix.lower() == ".zip":
            return None, candidate

    # Search one level below the configured folder.
    if DEFAULT_BASE.exists():
        for candidate in DEFAULT_BASE.glob("**/participants.csv"):
            return candidate.parent, None
        for candidate in DEFAULT_BASE.glob("*.zip"):
            if "TARGET_Study" in candidate.name:
                return None, candidate

    return None, None


@st.cache_data(show_spinner="Loading TARGET Study datasets...")
def load_data():
    folder, zip_file = locate_dataset()

    if folder is None and zip_file is None:
        raise FileNotFoundError(
            "Dataset not found. Extract TARGET_Study_Dashboard_Dataset.zip "
            "inside C:\\Users\\ADMIN\\OneDrive\\Desktop\\Streamlit, "
            "so that the participants.csv file is inside the "
            "TARGET_Study_Dashboard_Dataset folder."
        )

    if zip_file is not None:
        source = zipfile.ZipFile(zip_file)
        def read_csv(name):
            return pd.read_csv(source.open(name))
        def read_excel(name):
            return pd.read_excel(source.open(name))
    else:
        def read_csv(name):
            return pd.read_csv(folder / name)
        def read_excel(name):
            return pd.read_excel(folder / name)

    data = {
        "participants": read_csv("participants.csv"),
        "screening": read_csv("screening.csv"),
        "recruitment": read_csv("recruitment_monthly.csv"),
        "visits": read_csv("visits.csv"),
        "outcomes": read_csv("outcomes.csv"),
        "adverse": read_csv("adverse_events.csv"),
        "sites": read_csv("study_sites.csv"),
    }

    data["participants"]["enrolment_date"] = pd.to_datetime(
        data["participants"]["enrolment_date"], errors="coerce"
    )
    data["screening"]["screening_date"] = pd.to_datetime(
        data["screening"]["screening_date"], errors="coerce"
    )
    data["visits"]["visit_date"] = pd.to_datetime(
        data["visits"]["visit_date"], errors="coerce"
    )
    data["recruitment"]["month"] = data["recruitment"]["month"].astype(str)
    return data


try:
    D = load_data()
except Exception as exc:
    st.error("The dashboard could not load the dataset.")
    st.exception(exc)
    st.info(
        "Check that you extracted the ZIP file and that the folder contains "
        "participants.csv, screening.csv, visits.csv, outcomes.csv, "
        "adverse_events.csv, recruitment_monthly.csv and study_sites.csv."
    )
    st.stop()

P = D["participants"].copy()
S = D["screening"].copy()
V = D["visits"].copy()
O = D["outcomes"].copy()
A = D["adverse"].copy()
SITE = D["sites"].copy()

## ---------------------------------------------------------
## HELPERS
## ---------------------------------------------------------
def section(title):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)

def fmt_pct(value):
    return f"{value:.1f}%" if pd.notna(value) else "N/A"

def safe_rate(series):
    if len(series) == 0:
        return np.nan
    return 100 * (series.astype(str).str.lower() == "yes").mean()

def filtered_participants(df):
    result = df.copy()
    if selected_country != "All countries":
        result = result[result["country"] == selected_country]
    if selected_site != "All sites":
        result = result[result["site_id"] == selected_site]
    if selected_sex != "All":
        result = result[result["sex"] == selected_sex]
    if selected_arm != "All arms":
        result = result[result["treatment_arm"] == selected_arm]
    if start_date and end_date:
        result = result[
            result["enrolment_date"].between(
                pd.Timestamp(start_date), pd.Timestamp(end_date)
            )
        ]
    return result

def plotly_layout(fig, height=360):
    fig.update_layout(
        height=height,
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Inter, Arial", color=TEXT, size=11),
        margin=dict(l=15, r=15, t=45, b=15),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        title_font=dict(size=14, color=NAVY),
    )
    fig.update_xaxes(showgrid=False, linecolor=BORDER)
    fig.update_yaxes(gridcolor="#E9EDF2", zeroline=False)
    return fig

def show_table(df, height=330):
    st.dataframe(df, use_container_width=True, height=height, hide_index=True)

def download_csv(df, filename, label="Download CSV"):
    st.download_button(
        label=label,
        data=df.to_csv(index=False).encode("utf-8"),
        file_name=filename,
        mime="text/csv"
    )

def no_data(message="No records match the selected filters."):
    st.info(message)

## ---------------------------------------------------------
## SIDEBAR — SHINYDASHBOARD-STYLE NAVIGATION
## ---------------------------------------------------------
with st.sidebar:
    st.markdown("""
    <div class="brand">
        <div class="brand-title">TARGET STUDY</div>
        <div class="brand-sub">CLINICAL TRIAL INTELLIGENCE</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### MAIN NAVIGATION")
    pages = [
        "Executive Overview",
        "Recruitment & Enrolment",
        "Participant Demographics",
        "Clinical Characteristics",
        "Treatment Allocation",
        "Clinical Outcomes",
        "Survival Analysis",
        "Hospitalisation & Mortality",
        "Safety & Adverse Events",
        "Geospatial Epidemiology",
        "Statistical Modelling",
        "Data Quality & Reporting",
    ]
    page = st.radio("Navigate", pages, label_visibility="collapsed")

    st.markdown("---")
    st.markdown("### GLOBAL FILTERS")

    countries = ["All countries"] + sorted(P["country"].dropna().unique().tolist())
    selected_country = st.selectbox("Country", countries)

    sites_available = P.loc[
        P["country"].eq(selected_country) if selected_country != "All countries"
        else P.index == P.index,
        "site_id"
    ].dropna().unique().tolist()
    selected_site = st.selectbox("Study site", ["All sites"] + sorted(sites_available))

    selected_sex = st.selectbox("Sex", ["All", "Female", "Male"])
    selected_arm = st.selectbox(
        "Treatment group",
        ["All arms"] + sorted(P["treatment_arm"].dropna().unique().tolist())
    )

    min_date = P["enrolment_date"].min().date()
    max_date = P["enrolment_date"].max().date()
    date_range = st.date_input(
        "Enrolment date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date, end_date = min_date, max_date

    st.markdown("---")
    st.caption("TARGET Study | Kenya & Tanzania")
    st.caption("Dashboard dataset: Childhood Diarrhoea & Malnutrition Clinical Trial")

PF = filtered_participants(P)
ids = PF["participant_id"].astype(str).tolist()
VF = V[V["participant_id"].astype(str).isin(ids)].copy()
OF = O[O["participant_id"].astype(str).isin(ids)].copy()
AF = A[A["participant_id"].astype(str).isin(ids)].copy()
SF = S[
    (S["country"].isin(PF["country"].unique())) &
    (S["site_id"].isin(PF["site_id"].unique()))
].copy()

## ---------------------------------------------------------
## HEADER
## ---------------------------------------------------------
st.markdown(f"""
<div class="top-banner">
    <h1>{page.upper()}</h1>
    <p>Childhood Diarrhoea & Malnutrition | Kenya and Tanzania |
    Clinical trial monitoring and epidemiological analytics</p>
</div>
""", unsafe_allow_html=True)


## ---------------------------------------------------------
## 1. EXECUTIVE OVERVIEW
## ---------------------------------------------------------
if page == "Executive Overview":

    n = len(PF)
    target = 2800
    screened = len(SF)
    randomised = n
    progress = 100 * randomised / target if target else 0

    recovered = (OF["clinical_recovery_by_day14"] == "Yes").sum()
    hosp = (OF["hospitalised_during_followup"] == "Yes").sum()
    deaths = (OF["death_by_day28"] == "Yes").sum()
    sae = (AF["serious_adverse_event"] == "Yes").sum()

    ## Key performance indicators
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Participants enrolled", f"{n:,}")
    c2.metric("Recruitment target", f"{target:,}")
    c3.metric("Recruitment progress", fmt_pct(progress))
    c4.metric("Countries", PF["country"].nunique())

    c5, c6, c7, c8 = st.columns(4)

    c5.metric("Clinical recovery by day 14", f"{recovered:,}")
    c6.metric("Hospitalised", f"{hosp:,}")
    c7.metric("Deaths by day 28", f"{deaths:,}")
    c8.metric("Serious adverse events", f"{sae:,}")

    ## Recruitment performance
    section("Recruitment performance")

    left, right = st.columns(2)

    with left:

        by_country = (
            PF.groupby("country")
            .size()
            .reset_index(name="participants")
        )

        fig = px.bar(
            by_country,
            x="country",
            y="participants",
            color="country",
            title="Participants Enrolled by Country",
            color_discrete_sequence=[NAVY, ORANGE, TEAL],
            text_auto=True
        )

        st.plotly_chart(
            plotly_layout(fig),
            use_container_width=True
        )

    with right:

        monthly = PF.dropna(
            subset=["enrolment_date"]
        ).copy()

        monthly["month"] = (
            monthly["enrolment_date"]
            .dt.to_period("M")
            .astype(str)
        )

        monthly = (
            monthly.groupby("month")
            .size()
            .reset_index(name="enrolled")
        )

        fig = px.line(
            monthly,
            x="month",
            y="enrolled",
            markers=True,
            title="Monthly Participant Enrolment"
        )

        fig.update_traces(
            line_color=TEAL,
            line_width=3,
            marker_size=8
        )

        st.plotly_chart(
            plotly_layout(fig),
            use_container_width=True
        )

    ## Clinical outcomes at a glance
    section("Clinical outcomes at a glance")

    left, right = st.columns(2)

    with left:

        if len(OF):

            out_summary = pd.DataFrame({
                "Outcome": [
                    "Recovered by day 14",
                    "Hospitalised",
                    "Treatment failure",
                    "Death by day 28"
                ],
                "Percentage": [
                    safe_rate(OF["clinical_recovery_by_day14"]),
                    safe_rate(OF["hospitalised_during_followup"]),
                    safe_rate(OF["treatment_failure"]),
                    safe_rate(OF["death_by_day28"])
                ]
            })

            fig = px.bar(
                out_summary,
                x="Outcome",
                y="Percentage",
                title="Selected Clinical Outcomes (%)",
                text_auto=".1f"
            )

            fig.update_traces(
                marker_color=BLUE,
                textposition="outside"
            )

            st.plotly_chart(
                plotly_layout(fig),
                use_container_width=True
            )

    with right:

        arm_summary = OF.merge(
            PF[["participant_id", "treatment_arm"]],
            on="participant_id",
            how="left"
        )

        if len(arm_summary):

            arm_summary = (
                arm_summary.groupby("treatment_arm")
                .agg(
                    recovery_pct=(
                        "clinical_recovery_by_day14",
                        safe_rate
                    ),
                    hospitalisation_pct=(
                        "hospitalised_during_followup",
                        safe_rate
                    )
                )
                .reset_index()
            )

            fig = px.bar(
                arm_summary,
                x="treatment_arm",
                y=["recovery_pct", "hospitalisation_pct"],
                barmode="group",
                title="Selected Outcomes by Study Arm",
                color_discrete_sequence=[NAVY, ORANGE]
            )

            st.plotly_chart(
                plotly_layout(fig),
                use_container_width=True
            )

    ## Additional chart 1: Participant sex distribution
    section("Participant demographic profile")

    left, right = st.columns(2)

    with left:

        if "sex" in PF.columns:

            sex_summary = (
                PF.groupby("sex")
                .size()
                .reset_index(name="participants")
            )

            fig = px.pie(
                sex_summary,
                names="sex",
                values="participants",
                hole=0.45,
                title="Participant Distribution by Sex",
                color_discrete_sequence=[NAVY, ORANGE, TEAL]
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent+label"
            )

            st.plotly_chart(
                plotly_layout(fig),
                use_container_width=True
            )

    ## Additional chart 2: Age distribution
    with right:

        if "age_months" in PF.columns:

            age_data = PF.dropna(
                subset=["age_months"]
            ).copy()

            fig = px.histogram(
                age_data,
                x="age_months",
                nbins=20,
                title="Age Distribution of Participants",
                labels={
                    "age_months": "Age (months)"
                },
                color_discrete_sequence=[TEAL]
            )

            fig.update_layout(
                xaxis_title="Age (months)",
                yaxis_title="Number of participants"
            )

            st.plotly_chart(
                plotly_layout(fig),
                use_container_width=True
            )

    ## Additional chart 3: Clinical outcomes by country
    section("Geographical distribution of clinical outcomes")

    outcome_country = OF.merge(
        PF[["participant_id", "country"]],
        on="participant_id",
        how="left"
    )

    if len(outcome_country):

        country_outcomes = (
            outcome_country.groupby("country")
            .agg(
                recovered=(
                    "clinical_recovery_by_day14",
                    safe_rate
                ),
                hospitalised=(
                    "hospitalised_during_followup",
                    safe_rate
                ),
                treatment_failure=(
                    "treatment_failure",
                    safe_rate
                )
            )
            .reset_index()
        )

        fig = px.bar(
            country_outcomes,
            x="country",
            y=[
                "recovered",
                "hospitalised",
                "treatment_failure"
            ],
            barmode="group",
            title="Clinical Outcomes by Country (%)",
            color_discrete_sequence=[
                TEAL,
                ORANGE,
                NAVY
            ]
        )

        fig.update_layout(
            yaxis_title="Percentage (%)",
            xaxis_title="Country"
        )

        st.plotly_chart(
            plotly_layout(fig),
            use_container_width=True
        )

    ## Additional chart 4: Adverse events by treatment arm
    section("Safety monitoring")

    safety_data = AF.merge(
        PF[["participant_id", "treatment_arm"]],
        on="participant_id",
        how="left"
    )

    if len(safety_data):

        safety_summary = (
            safety_data.groupby("treatment_arm")
            .agg(
                serious_events=(
                    "serious_adverse_event",
                    lambda x: (x == "Yes").sum()
                ),
                total_events=("participant_id", "count")
            )
            .reset_index()
        )

        fig = px.bar(
            safety_summary,
            x="treatment_arm",
            y=[
                "serious_events",
                "total_events"
            ],
            barmode="group",
            title="Adverse Events by Treatment Arm",
            color_discrete_sequence=[
                ORANGE,
                NAVY
            ]
        )

        fig.update_layout(
            xaxis_title="Treatment arm",
            yaxis_title="Number of recorded events"
        )

        st.plotly_chart(
            plotly_layout(fig),
            use_container_width=True
        )

    ## Study site performance
    section("Study site performance")

    site_summary = PF.groupby(
        ["country", "site_id"]
    ).agg(
        enrolled=("participant_id", "nunique"),
        mean_age_months=("age_months", "mean"),
        female_pct=(
            "sex",
            lambda x: 100 * (x == "Female").mean()
        )
    ).reset_index()

    if len(site_summary):
        show_table(site_summary.round(1))

## ---------------------------------------------------------
## 2. RECRUITMENT & ENROLMENT
## ---------------------------------------------------------
elif page == "Recruitment & Enrolment":
    section("Screening and enrolment indicators")
    screened = len(SF)
    randomised_screen = (SF["screening_result"] == "Eligible and randomised").sum()
    failures = (SF["screening_result"] == "Screen failure").sum()
    eligible_rate = 100 * randomised_screen / screened if screened else 0
    a,b,c,d = st.columns(4)
    a.metric("Screening records", f"{screened:,}")
    b.metric("Randomised", f"{randomised_screen:,}")
    c.metric("Screen failures", f"{failures:,}")
    d.metric("Screen-to-randomisation", fmt_pct(eligible_rate))

    left,right = st.columns(2)
    with left:
        funnel = pd.DataFrame({"Stage":["Screened","Randomised","Screen failures"],
                               "Participants":[screened,randomised_screen,failures]})
        fig = px.funnel(funnel, x="Participants", y="Stage",
                        title="Screening disposition")
        st.plotly_chart(plotly_layout(fig), use_container_width=True)
    with right:
        reason = SF.loc[SF["screening_result"]=="Screen failure","screen_failure_reason"].value_counts().reset_index()
        reason.columns=["Reason","Count"]
        if len(reason):
            fig=px.bar(reason,x="Count",y="Reason",orientation="h",
                       title="Reasons for screening failure")
            st.plotly_chart(plotly_layout(fig),use_container_width=True)

    section("Recruitment over time")
    recruit = PF.dropna(subset=["enrolment_date"]).copy()
    recruit["month"] = recruit["enrolment_date"].dt.to_period("M").astype(str)
    trend = recruit.groupby(["month","country"]).size().reset_index(name="randomised")
    if len(trend):
        fig=px.line(trend,x="month",y="randomised",color="country",markers=True,
                    title="Monthly recruitment by country")
        st.plotly_chart(plotly_layout(fig,400),use_container_width=True)

    section("Recruitment by study site")
    site_rec = PF.groupby(["country","site_id"]).size().reset_index(name="randomised")
    if len(site_rec):
        fig=px.bar(site_rec,x="site_id",y="randomised",color="country",
                   barmode="group",title="Enrolment by study site")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)
        show_table(site_rec)
        download_csv(site_rec,"TARGET_recruitment_by_site.csv")

## ---------------------------------------------------------
## 3. PARTICIPANT DEMOGRAPHICS
## ---------------------------------------------------------
elif page == "Participant Demographics":
    section("Participant profile")
    a,b,c,d=st.columns(4)
    a.metric("Participants",f"{len(PF):,}")
    b.metric("Median age",f"{PF['age_months'].median():.0f} months" if len(PF) else "N/A")
    c.metric("Female",fmt_pct(100*(PF["sex"]=="Female").mean()) if len(PF) else "N/A")
    d.metric("Median MUAC",f"{PF['muac_cm'].median():.1f} cm" if len(PF) else "N/A")

    left,right=st.columns(2)
    with left:
        fig=px.histogram(PF,x="age_months",nbins=20,color="sex",
                         title="Age distribution (months)",barmode="overlay")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)
    with right:
        sex_df=PF["sex"].value_counts().rename_axis("sex").reset_index(name="count")
        fig=px.pie(sex_df,names="sex",values="count",hole=.48,
                   title="Participant distribution by sex")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)

    left,right=st.columns(2)
    with left:
        fig=px.histogram(PF,x="muac_cm",color="country",nbins=20,
                         title="Mid-upper arm circumference (cm)")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)
    with right:
        fig=px.box(PF,x="country",y="weight_kg",color="country",
                   title="Weight distribution by country")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)

    section("Baseline characteristics by treatment group")
    if len(PF):
        baseline=PF.groupby("treatment_arm").agg(
            participants=("participant_id","nunique"),
            age_mean_months=("age_months","mean"),
            age_sd=("age_months","std"),
            female_n=("sex",lambda x:(x=="Female").sum()),
            weight_mean_kg=("weight_kg","mean"),
            muac_mean_cm=("muac_cm","mean"),
            oedema_n=("bilateral_pitting_oedema",lambda x:(x=="Yes").sum())
        ).reset_index()
        show_table(baseline.round(2))
        download_csv(baseline,"TARGET_baseline_characteristics.csv")

## ---------------------------------------------------------
## 4. CLINICAL CHARACTERISTICS
## ---------------------------------------------------------
elif page == "Clinical Characteristics":
    section("Baseline clinical presentation")
    if len(PF):
        a,b,c,d=st.columns(4)
        a.metric("Median diarrhoea duration",f"{PF['diarrhoea_duration_days_baseline'].median():.0f} days")
        b.metric("Mean stools / 24h",f"{PF['stools_per_24h_baseline'].mean():.1f}")
        c.metric("Fever at baseline",fmt_pct(100*(PF["fever_at_baseline"]=="Yes").mean()))
        d.metric("Vomiting at baseline",fmt_pct(100*(PF["vomiting_at_baseline"]=="Yes").mean()))

    left,right=st.columns(2)
    with left:
        dd=PF["baseline_dehydration"].value_counts().rename_axis("dehydration").reset_index(name="participants")
        fig=px.bar(dd,x="dehydration",y="participants",color="dehydration",
                   title="Baseline dehydration classification")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)
    with right:
        dd=PF["bilateral_pitting_oedema"].value_counts().rename_axis("oedema").reset_index(name="participants")
        fig=px.pie(dd,names="oedema",values="participants",hole=.4,
                   title="Bilateral pitting oedema")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)

    left,right=st.columns(2)
    with left:
        fig=px.box(PF,x="baseline_dehydration",y="diarrhoea_duration_days_baseline",
                   color="baseline_dehydration",title="Diarrhoea duration by dehydration status")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)
    with right:
        fig=px.scatter(PF,x="muac_cm",y="weight_kg",color="baseline_dehydration",
                       hover_data=["age_months","country"],
                       title="MUAC and weight at baseline")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)

    section("Clinical profile summary")
    vars_to_show=["age_months","weight_kg","length_cm","muac_cm",
                  "diarrhoea_duration_days_baseline","stools_per_24h_baseline"]
    show_table(PF[vars_to_show].describe().T.reset_index().rename(columns={"index":"variable"}).round(2))

## ---------------------------------------------------------
## 5. TREATMENT ALLOCATION
## ---------------------------------------------------------
elif page == "Treatment Allocation":
    section("Randomisation distribution")
    a,b,c=st.columns(3)
    a.metric("Randomised participants",f"{len(PF):,}")
    b.metric("Treatment groups",PF["treatment_arm"].nunique())
    b2=PF["treatment_arm"].value_counts()
    c.metric("Largest group",f"{b2.max():,}" if len(b2) else "N/A")

    left,right=st.columns(2)
    with left:
        arm=PF["treatment_arm"].value_counts().rename_axis("arm").reset_index(name="participants")
        fig=px.pie(arm,names="arm",values="participants",hole=.45,
                   title="Participants by generic treatment group")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)
    with right:
        tab=PF.groupby(["country","treatment_arm"]).size().reset_index(name="participants")
        fig=px.bar(tab,x="country",y="participants",color="treatment_arm",
                   barmode="group",title="Treatment allocation by country")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)

    section("Allocation by study site")
    tab=PF.groupby(["site_id","treatment_arm"]).size().reset_index(name="participants")
    if len(tab):
        fig=px.bar(tab,x="site_id",y="participants",color="treatment_arm",
                   barmode="group",title="Randomisation distribution by site")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)
        show_table(tab)

    st.info("Arm A and Arm B are generic demonstration labels. Replace them with the actual randomised groups only after verifying the study protocol.")

## ---------------------------------------------------------
## 6. CLINICAL OUTCOMES
## ---------------------------------------------------------
elif page == "Clinical Outcomes":
    section("Outcome indicators")
    if len(OF):
        a,b,c,d=st.columns(4)
        a.metric("Recovery by day 14",fmt_pct(safe_rate(OF["clinical_recovery_by_day14"])))
        b.metric("Treatment failure",fmt_pct(safe_rate(OF["treatment_failure"])))
        c.metric("Hospitalisation",fmt_pct(safe_rate(OF["hospitalised_during_followup"])))
        d.metric("Death by day 28",fmt_pct(safe_rate(OF["death_by_day28"])))

    outcome_cols=["clinical_recovery_by_day14","treatment_failure",
                  "hospitalised_during_followup","readmitted","death_by_day28"]
    outcome_labels={
        "clinical_recovery_by_day14":"Recovery by day 14",
        "treatment_failure":"Treatment failure",
        "hospitalised_during_followup":"Hospitalisation",
        "readmitted":"Readmission",
        "death_by_day28":"Death by day 28"
    }
    arm_out=OF.merge(PF[["participant_id","treatment_arm","country"]],on="participant_id",how="left")
    rows=[]
    for arm_name,g in arm_out.groupby("treatment_arm"):
        for col in outcome_cols:
            rows.append({"Treatment group":arm_name,"Outcome":outcome_labels[col],
                         "Percentage":safe_rate(g[col])})
    outcome_summary=pd.DataFrame(rows)
    if len(outcome_summary):
        fig=px.bar(outcome_summary,x="Outcome",y="Percentage",color="Treatment group",
                   barmode="group",title="Selected clinical outcomes by generic treatment group")
        st.plotly_chart(plotly_layout(fig,420),use_container_width=True)

    section("Outcome breakdown")
    if len(OF):
        counts=[]
        for col,label in outcome_labels.items():
            yes=(OF[col]=="Yes").sum()
            no=(OF[col]=="No").sum()
            counts.extend([{"Outcome":label,"Status":"Yes","Participants":yes},
                           {"Outcome":label,"Status":"No","Participants":no}])
        fig=px.bar(pd.DataFrame(counts),x="Outcome",y="Participants",color="Status",
                   barmode="stack",title="Outcome counts")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)
        show_table(outcome_summary.round(2))
        download_csv(outcome_summary,"TARGET_clinical_outcomes_by_arm.csv")


## ---------------------------------------------------------
## 7. SURVIVAL ANALYSIS
## ---------------------------------------------------------
elif page == "Survival Analysis":

    section("Time to clinical recovery")

    ## Merge participant information using available columns only
    participant_columns = [
        col for col in [
            "participant_id",
            "treatment_arm",
            "sex",
            "country",
            "age_group",
            "age",
            "nutritional_group"
        ]
        if col in PF.columns
    ]

    participant_data = (
        PF[participant_columns]
        .drop_duplicates("participant_id")
    )

    surv = OF.merge(
        participant_data,
        on="participant_id",
        how="left"
    )

    if len(surv):

        ## Define recovery event and follow-up time
        surv["event_recovery"] = (
            surv["clinical_recovery_by_day14"]
            .astype(str)
            .str.strip()
            .str.lower()
            .eq("yes")
        ).astype(int)

        surv["time_to_recovery_days"] = pd.to_numeric(
            surv["time_to_recovery_days"],
            errors="coerce"
        )

        surv = surv.dropna(
            subset=[
                "time_to_recovery_days",
                "treatment_arm"
            ]
        ).copy()

        surv = surv[
            surv["time_to_recovery_days"] >= 0
        ].copy()

        if len(surv):

            ## Overall survival indicators
            total = surv["participant_id"].nunique()

            recovered = surv.loc[
                surv["event_recovery"] == 1,
                "participant_id"
            ].nunique()

            recovery_rate = (
                recovered / total * 100 if total > 0 else 0
            )

            median_recovery = surv.loc[
                surv["event_recovery"] == 1,
                "time_to_recovery_days"
            ].median()

            censored = total - recovered

            c1, c2, c3, c4 = st.columns(4)

            c1.metric(
                "Participants analysed",
                f"{total:,}"
            )

            c2.metric(
                "Recovered",
                f"{recovered:,}"
            )

            c3.metric(
                "Recovery rate",
                f"{recovery_rate:.1f}%"
            )

            c4.metric(
                "Median recovery time",
                f"{median_recovery:.1f} days"
                if pd.notna(median_recovery)
                else "Not reached"
            )

            st.caption(
                f"Participants without a recorded recovery event: {censored:,}"
            )

            try:

                from lifelines import KaplanMeierFitter
                from lifelines.statistics import logrank_test
                from lifelines import CoxPHFitter

                ## Kaplan-Meier analysis
                section("Kaplan–Meier survival analysis")

                fig = go.Figure()
                km_results = {}

                for arm_name, g in surv.groupby("treatment_arm"):

                    km = KaplanMeierFitter()

                    km.fit(
                        durations=g["time_to_recovery_days"],
                        event_observed=g["event_recovery"],
                        label=str(arm_name)
                    )

                    sf = km.survival_function_.reset_index()

                    fig.add_trace(
                        go.Scatter(
                            x=sf.iloc[:, 0],
                            y=sf.iloc[:, 1],
                            mode="lines",
                            name=str(arm_name),
                            line=dict(width=3),
                            hovertemplate=(
                                "Day: %{x}<br>"
                                "Probability unrecovered: %{y:.1%}"
                                "<extra>%{fullData.name}</extra>"
                            )
                        )
                    )

                    km_results[arm_name] = km

                fig.update_layout(
                    title="Kaplan–Meier: Probability of Remaining Unrecovered",
                    xaxis_title="Days since enrolment",
                    yaxis_title="Probability not yet recovered",
                    yaxis=dict(
                        range=[0, 1.05],
                        tickformat=".0%"
                    ),
                    hovermode="x unified"
                )

                st.plotly_chart(
                    plotly_layout(fig, 450),
                    use_container_width=True
                )

                ## Log-rank test
                section("Comparison of recovery between treatment arms")

                arms = surv["treatment_arm"].dropna().unique()

                if len(arms) == 2:

                    g1 = surv[
                        surv["treatment_arm"] == arms[0]
                    ]

                    g2 = surv[
                        surv["treatment_arm"] == arms[1]
                    ]

                    lr = logrank_test(
                        g1["time_to_recovery_days"],
                        g2["time_to_recovery_days"],
                        event_observed_A=g1["event_recovery"],
                        event_observed_B=g2["event_recovery"]
                    )

                    lc1, lc2 = st.columns(2)

                    lc1.metric(
                        "Log-rank test statistic",
                        f"{lr.test_statistic:.3f}"
                    )

                    lc2.metric(
                        "P-value",
                        f"{lr.p_value:.4f}"
                    )

                    if lr.p_value < 0.05:
                        st.info(
                            "The observed recovery curves differ statistically "
                            "at the 5% significance level."
                        )
                    else:
                        st.info(
                            "There is insufficient evidence of a difference "
                            "between the recovery curves at the 5% significance level."
                        )

                elif len(arms) > 2:

                    st.info(
                        "The standard log-rank comparison in this section "
                        "is configured for two treatment arms."
                    )

                ## Recovery probabilities at Day 7 and Day 14
                section("Recovery probability at selected follow-up days")

                recovery_points = []

                for arm_name, km in km_results.items():

                    row = {
                        "Treatment arm": arm_name
                    }

                    for day in [7, 14]:

                        unrecovered_probability = float(
                            km.predict(day)
                        )

                        row[f"Recovered by Day {day} (%)"] = (
                            1 - unrecovered_probability
                        ) * 100

                    row["Median recovery time (days)"] = (
                        km.median_survival_time_
                    )

                    recovery_points.append(row)

                recovery_table = pd.DataFrame(
                    recovery_points
                )

                show_table(
                    recovery_table.round(2)
                )

                ## Cox proportional hazards regression
                section("Cox proportional hazards regression")

                cox_data = surv[
                    [
                        "time_to_recovery_days",
                        "event_recovery",
                        "treatment_arm"
                    ]
                ].copy()

                cox_data["treatment_arm"] = (
                    cox_data["treatment_arm"].astype(str)
                )

                cox_data = pd.get_dummies(
                    cox_data,
                    columns=["treatment_arm"],
                    drop_first=True,
                    dtype=int
                )

                if (
                    cox_data.shape[1] > 2
                    and cox_data["event_recovery"].sum() > 0
                ):

                    cph = CoxPHFitter()

                    try:

                        cph.fit(
                            cox_data,
                            duration_col="time_to_recovery_days",
                            event_col="event_recovery"
                        )

                        cox_summary = cph.summary.reset_index()

                        show_table(
                            cox_summary.round(4)
                        )

                        ## Hazard ratio forest plot
                        hr = cph.summary.reset_index()

                        hr_col = (
                            "covariate"
                            if "covariate" in hr.columns
                            else hr.columns[0]
                        )

                        fig_hr = go.Figure()

                        fig_hr.add_trace(
                            go.Scatter(
                                x=hr["exp(coef)"],
                                y=hr[hr_col],
                                mode="markers",
                                marker=dict(
                                    color="#ff7a38",
                                    size=11
                                ),
                                error_x=dict(
                                    type="data",
                                    symmetric=False,
                                    array=(
                                        hr["exp(coef) upper 95%"]
                                        - hr["exp(coef)"]
                                    ),
                                    arrayminus=(
                                        hr["exp(coef)"]
                                        - hr["exp(coef) lower 95%"]
                                    )
                                )
                            )
                        )

                        fig_hr.add_vline(
                            x=1,
                            line_dash="dash",
                            line_color="#0d2853"
                        )

                        fig_hr.update_layout(
                            title="Hazard Ratios with 95% Confidence Intervals",
                            xaxis_title="Hazard ratio",
                            yaxis_title="Predictor",
                            height=350
                        )

                        st.plotly_chart(
                            plotly_layout(fig_hr, 350),
                            use_container_width=True
                        )

                        ## Proportional hazards diagnostics
                        st.markdown(
                            "**Proportional hazards diagnostics**"
                        )

                        try:

                            cph.check_assumptions(
                                cox_data,
                                p_value_threshold=0.05,
                                show_plots=False
                            )

                            st.success(
                                "Proportional hazards diagnostic check completed. "
                                "Review diagnostic output in the application console."
                            )

                        except Exception as diagnostic_error:

                            st.warning(
                                f"Diagnostic check could not be completed: "
                                f"{diagnostic_error}"
                            )

                    except Exception as cox_error:

                        st.warning(
                            f"Cox regression could not be estimated: {cox_error}"
                        )

                else:

                    st.info(
                        "Cox regression requires at least one treatment-arm "
                        "predictor and observed recovery events."
                    )

                ## Treatment-specific recovery summary
                section("Treatment-specific recovery summary")

                summary = surv.groupby(
                    "treatment_arm"
                ).agg(
                    participants=("participant_id", "nunique"),
                    recovered=("event_recovery", "sum"),
                    median_time_to_recovery=(
                        "time_to_recovery_days",
                        "median"
                    )
                ).reset_index()

                summary["recovery_rate_percent"] = (
                    summary["recovered"]
                    / summary["participants"] * 100
                )

                show_table(
                    summary.round(2)
                )

            except ImportError:

                st.error(
                    "Install lifelines to display survival analysis: "
                    "pip install lifelines"
                )

        else:

            st.warning(
                "No valid follow-up time records are available "
                "for survival analysis."
            )

    else:

        st.info(
            "No outcome records are available for survival analysis."
        )

## ---------------------------------------------------------
## 8. HOSPITALISATION & MORTALITY
## ---------------------------------------------------------
elif page == "Hospitalisation & Mortality":
    section("Hospitalisation and mortality indicators")
    if len(OF):
        hosp=(OF["hospitalised_during_followup"]=="Yes").sum()
        deaths=(OF["death_by_day28"]=="Yes").sum()
        readmit=(OF["readmitted"]=="Yes").sum()
        a,b,c,d=st.columns(4)
        a.metric("Hospital admissions",f"{hosp:,}")
        b.metric("Hospitalisation rate",fmt_pct(safe_rate(OF["hospitalised_during_followup"])))
        c.metric("Deaths by day 28",f"{deaths:,}")
        d.metric("Readmissions",f"{readmit:,}")

    left,right=st.columns(2)
    with left:
        h=OF.merge(PF[["participant_id","treatment_arm"]],on="participant_id")
        tab=h.groupby("treatment_arm")["hospitalised_during_followup"].apply(safe_rate).reset_index(name="hospitalisation_pct")
        fig=px.bar(tab,x="treatment_arm",y="hospitalisation_pct",
                   title="Hospitalisation rate by generic group")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)
    with right:
        los=OF.loc[OF["hospital_length_of_stay_days"]>0]
        if len(los):
            fig=px.histogram(los,x="hospital_length_of_stay_days",nbins=15,
                             title="Length of hospital stay (days)")
            st.plotly_chart(plotly_layout(fig),use_container_width=True)
        else:
            no_data("No hospitalisation records for selected filters.")

    section("Mortality by country and treatment group")
    mort=OF.merge(PF[["participant_id","country","treatment_arm"]],on="participant_id")
    if len(mort):
        tab=mort.groupby(["country","treatment_arm"])["death_by_day28"].apply(safe_rate).reset_index(name="mortality_pct")
        fig=px.bar(tab,x="country",y="mortality_pct",color="treatment_arm",
                   barmode="group",title="Death by day 28 (%)")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)
        show_table(tab.round(2))

## ---------------------------------------------------------
## 9. SAFETY & ADVERSE EVENTS
## ---------------------------------------------------------
elif page == "Safety & Adverse Events":
    section("Safety monitoring indicators")
    n_events=len(AF)
    n_affected=AF["participant_id"].nunique() if len(AF) else 0
    n_sae=(AF["serious_adverse_event"]=="Yes").sum() if len(AF) else 0
    a,b,c,d=st.columns(4)
    a.metric("Adverse event records",f"{n_events:,}")
    b.metric("Participants with events",f"{n_affected:,}")
    c.metric("Serious adverse events",f"{n_sae:,}")
    d.metric("Event types",AF["event_type"].nunique() if len(AF) else 0)

    left,right=st.columns(2)
    with left:
        if len(AF):
            typ=AF["event_type"].value_counts().reset_index()
            typ.columns=["event_type","events"]
            fig=px.bar(typ,x="events",y="event_type",orientation="h",
                       title="Adverse events by type")
            st.plotly_chart(plotly_layout(fig),use_container_width=True)
    with right:
        if len(AF):
            sev=AF["severity"].value_counts().rename_axis("severity").reset_index(name="events")
            fig=px.pie(sev,names="severity",values="events",hole=.4,
                       title="Adverse events by severity")
            st.plotly_chart(plotly_layout(fig),use_container_width=True)

    section("Adverse events by treatment group")
    if len(AF):
        af_arm=AF.merge(PF[["participant_id","treatment_arm"]],on="participant_id",how="left")
        tab=af_arm.groupby(["treatment_arm","serious_adverse_event"]).size().reset_index(name="events")
        fig=px.bar(tab,x="treatment_arm",y="events",color="serious_adverse_event",
                   barmode="group",title="Serious and non-serious event records")
        st.plotly_chart(plotly_layout(fig),use_container_width=True)
        show_table(af_arm.head(100))
        download_csv(af_arm,"TARGET_adverse_events_filtered.csv")
   

## ---------------------------------------------------------
## 10. GEOSPATIAL EPIDEMIOLOGY
## ---------------------------------------------------------
elif page == "Geospatial Epidemiology":

    section("Study site distribution")

    geo = SITE[SITE["site_id"].isin(PF["site_id"].unique())].copy()

    site_counts = (
        PF.groupby(["site_id", "country"])
        .size()
        .reset_index(name="participants")
    )

    geo = geo.merge(
        site_counts,
        on=["site_id", "country"],
        how="left"
    )

    geo["participants"] = geo["participants"].fillna(0)

    if len(geo):

        fig = px.scatter_map(
            geo,
            lat="latitude_approx",
            lon="longitude_approx",
            color="country",
            size="participants",
            hover_name="site_name",
            hover_data={
                "site_id": True,
                "participants": True,
                "latitude_approx": False,
                "longitude_approx": False
            },
            size_max=25,
            zoom=4,
            height=550,
            color_discrete_sequence=["#0d2853", "#ff7a38"],
            map_style="carto-positron",
            title="Geographical Distribution of Study Sites"
        )

        fig.update_layout(
            paper_bgcolor="white",
            plot_bgcolor="white",
            font=dict(
                family="Arial",
                color="#0d2853",
                size=12
            ),
            margin=dict(l=10, r=10, t=50, b=10),
            legend=dict(
                title="Country",
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )

        st.plotly_chart(
            plotly_layout(fig, height=550),
            use_container_width=True
        )

        show_table(
            geo[
                [
                    "site_id",
                    "country",
                    "site_name",
                    "participants",
                    "latitude_approx",
                    "longitude_approx"
                ]
            ]
        )

    else:
        st.info("No study site records are available for the selected participants.")

    section("Geographical participant distribution")

    tab = (
        PF.groupby("country")
        .size()
        .reset_index(name="participants")
    )

    fig = px.pie(
        tab,
        names="country",
        values="participants",
        hole=0.45,
        title="Participants by Country",
        color_discrete_sequence=["#0d2853", "#ff7a38"]
    )

    fig.update_layout(
        paper_bgcolor="white",
        font=dict(
            family="Arial",
            color="#0d2853",
            size=12
        )
    )

    st.plotly_chart(
        plotly_layout(fig),
        use_container_width=True
    )


## ---------------------------------------------------------
## 11. STATISTICAL MODELLING
## ---------------------------------------------------------
elif page == "Statistical Modelling":
    section("Exploratory treatment-outcome model")

    model_data=PF.merge(OF,on="participant_id",how="inner")
    model_data["recovered_binary"]=(model_data["clinical_recovery_by_day14"]=="Yes").astype(int)
    model_data["arm_b"]=(model_data["treatment_arm"]=="Arm B").astype(int)
    model_data["female"]=(model_data["sex"]=="Female").astype(int)
    model_data["severe_dehydration"]=(model_data["baseline_dehydration"]=="Severe").astype(int)
    model_data["oedema"]=(model_data["bilateral_pitting_oedema"]=="Yes").astype(int)

    st.markdown("**Outcome:** Clinical recovery by day 14 (binary)")
    covariates=st.multiselect(
        "Select explanatory variables",
        ["arm_b","age_months","female","muac_cm","severe_dehydration",
         "oedema","diarrhoea_duration_days_baseline"],
        default=["arm_b","age_months","muac_cm","severe_dehydration"]
    )

    if st.button("Run logistic regression",type="primary"):
        if not covariates:
            st.error("Select at least one explanatory variable.")
        else:
            try:
                import statsmodels.api as sm
                X=model_data[covariates].apply(pd.to_numeric,errors="coerce")
                y=model_data["recovered_binary"]
                valid=X.notna().all(axis=1)&y.notna()
                X=sm.add_constant(X.loc[valid])
                y=y.loc[valid]
                fit=sm.Logit(y,X).fit(disp=False)
                ci=fit.conf_int()
                result=pd.DataFrame({
                    "Variable":fit.params.index,
                    "Odds ratio":np.exp(fit.params.values),
                    "CI lower":np.exp(ci[0].values),
                    "CI upper":np.exp(ci[1].values),
                    "p-value":fit.pvalues.values
                })
                st.success(f"Model fitted to {int(valid.sum()):,} complete records.")
                show_table(result.round(4))
                st.write(f"Pseudo R-squared: {fit.prsquared:.4f}")
                st.write(f"Log-likelihood: {fit.llf:.2f}")
                fig=go.Figure()
                rr=result[result["Variable"]!="const"]
                fig.add_trace(go.Scatter(
                    x=rr["Odds ratio"],y=rr["Variable"],mode="markers",
                    error_x=dict(type="data",
                                 symmetric=False,
                                 array=rr["CI upper"]-rr["Odds ratio"],
                                 arrayminus=rr["Odds ratio"]-rr["CI lower"])
                ))
                fig.add_vline(x=1,line_dash="dash",line_color=ORANGE)
                fig.update_layout(title="Exploratory odds ratios with 95% confidence intervals",
                                  xaxis_title="Odds ratio",yaxis_title="Predictor")
                st.plotly_chart(plotly_layout(fig,420),use_container_width=True)
            except Exception as e:
                st.error(f"Model could not be estimated: {e}")

    section("Descriptive outcome comparisons")
    if len(model_data):
        tab=model_data.groupby("treatment_arm").agg(
            participants=("participant_id","nunique"),
            recovery_pct=("recovered_binary",lambda x:100*x.mean()),
            mean_age_months=("age_months","mean"),
            mean_muac_cm=("muac_cm","mean")
        ).reset_index()
        show_table(tab.round(2))

## ---------------------------------------------------------
## 12. DATA QUALITY & REPORTING
## ---------------------------------------------------------
elif page == "Data Quality & Reporting":
    section("Dataset completeness")
    tables={
        "Participants":P,
        "Screening":S,
        "Visits":V,
        "Outcomes":O,
        "Adverse events":A,
        "Study sites":SITE
    }
    quality=[]
    for name,df in tables.items():
        quality.append({
            "Dataset":name,
            "Rows":len(df),
            "Columns":len(df.columns),
            "Missing cells":int(df.isna().sum().sum()),
            "Missingness (%)":round(100*df.isna().sum().sum()/(df.shape[0]*df.shape[1]),2) if df.size else 0
        })
    qdf=pd.DataFrame(quality)
    show_table(qdf)
    fig=px.bar(qdf,x="Dataset",y="Missingness (%)",
               title="Missing data by dataset")
    st.plotly_chart(plotly_layout(fig),use_container_width=True)

    section("Participant-level validation checks")
    checks=[]
    checks.append(("Duplicate participant IDs",int(P["participant_id"].duplicated().sum())))
    checks.append(("Age outside 6–59 months",int((~P["age_months"].between(6,59)).sum())))
    checks.append(("MUAC outside 5–20 cm",int((~P["muac_cm"].between(5,20)).sum())))
    checks.append(("Missing enrolment date",int(P["enrolment_date"].isna().sum())))
    checks.append(("Missing treatment group",int(P["treatment_arm"].isna().sum())))
    checks_df=pd.DataFrame(checks,columns=["Validation check","Records flagged"])
    show_table(checks_df)

    section("Download filtered data")
    c1,c2=st.columns(2)
    with c1:
        download_csv(PF,"TARGET_participants_filtered.csv","Download filtered participants")
        download_csv(VF,"TARGET_visits_filtered.csv","Download filtered visits")
    with c2:
        download_csv(OF,"TARGET_outcomes_filtered.csv","Download filtered outcomes")
        download_csv(AF,"TARGET_adverse_events_filtered.csv","Download filtered adverse events")

    section("Data dictionary")
    dictionary_path=None
    folder,zip_file=locate_dataset()
    try:
        if folder is not None and (folder/"data_dictionary.xlsx").exists():
            dictionary_path=folder/"data_dictionary.xlsx"
            dictionary=pd.read_excel(dictionary_path)
            show_table(dictionary)
        elif zip_file is not None:
            with zipfile.ZipFile(zip_file) as z:
                dictionary=pd.read_excel(z.open("data_dictionary.xlsx"))
            show_table(dictionary)
    except Exception:
        st.info("Data dictionary could not be displayed. Open data_dictionary.xlsx from the dataset package.")

## ---------------------------------------------------------
## FOOTER
## ---------------------------------------------------------
st.markdown("---")
st.markdown(
    f"<div style='text-align:center;color:{MUTED};font-size:11px;'>"
    "<b>TARGET STUDY CLINICAL TRIAL INTELLIGENCE DASHBOARD</b><br>"
    "Built with Python, Streamlit, Pandas and Plotly | "
    "Simulated demonstration data — not actual study findings"
    "</div>",
    unsafe_allow_html=True
)
