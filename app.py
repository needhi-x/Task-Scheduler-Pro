import streamlit as st
import pandas as pd
from src.scheduler import TaskScheduler
from visuals.gantt import draw_gantt

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Task Scheduler Pro",
    layout="wide",
    page_icon="🚀"
)

# =========================
# UI STYLE
# =========================
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}

.big-title {
    font-size: 42px;
    font-weight: 900;
    text-align: center;
    color: #00ffd5;
}

.card {
    background: rgba(255,255,255,0.08);
    padding: 15px;
    border-radius: 12px;
    text-align:center;
    box-shadow: 0px 0px 10px rgba(0,255,213,0.4);
}
</style>
""", unsafe_allow_html=True)

# =========================
# TITLE
# =========================
st.markdown('<div class="big-title">🚀 TASK SCHEDULER PRO</div>', unsafe_allow_html=True)

# =========================
# FILE UPLOAD
# =========================
file = st.file_uploader("📂 Upload Task CSV", type=["csv"])

if file:

    df = pd.read_csv(file)

    st.subheader("📊 Raw Dataset")
    st.dataframe(df, use_container_width=True)

    if st.button("⚙️ RUN OPTIMIZATION ENGINE"):

        scheduler = TaskScheduler(df)
        schedule, missed, profit, timeline_df = scheduler.run_premium()

        # =========================
        # ✅ STATUS FIX (NO PENDING CONFUSION)
        # =========================
        completed_ids = [str(t["task_id"]) for t in schedule]

        timeline_df["task_id"] = timeline_df["task_id"].astype(str)

        timeline_df["Status"] = timeline_df["task_id"].apply(
            lambda x: "Done" if x in completed_ids else "Missed"
        )

        # =========================
        # ✅ CORRECT PROJECT SPAN (FROM SCHEDULE)
        # =========================
        if schedule:
            project_span = max(t["end"] for t in schedule)
        else:
            project_span = 0

        # safe delay
        total_delay = timeline_df["Delay"].sum() if "Delay" in timeline_df.columns else 0

        utilization = round((len(schedule) / len(df)) * 100, 2)

        # =========================
        # KPI
        # =========================
        st.subheader("📈 KPI Dashboard")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("💰 Profit", profit)
        c2.metric("✅ Completed", len(schedule))
        c3.metric("❌ Missed", len(missed))
        c4.metric("⏱ Project Span", project_span)

        # =========================
        # INSIGHTS
        # =========================
        st.markdown("### 🔥 Insights")

        k1, k2 = st.columns(2)

        k1.markdown(f'<div class="card">Total Delay<br><b>{total_delay}</b></div>', unsafe_allow_html=True)
        k2.markdown(f'<div class="card">Utilization<br><b>{utilization}%</b></div>', unsafe_allow_html=True)

        # =========================
        # TABLE
        # =========================
        st.subheader("📋 Execution Report")

        timeline_df.rename(columns={
            "Start": "Start HR",
            "End": "End HR",
            "Delay": "Delay Duration"
        }, inplace=True, errors="ignore")

        def color_status(val):
            if val == "Done":
                return "color: green; font-weight: bold"
            elif val == "Missed":
                return "color: red; font-weight: bold"
            return ""

        styled_df = timeline_df.style.applymap(color_status, subset=["Status"])

        st.dataframe(styled_df, use_container_width=True)

        # =========================
        # GANTT
        # =========================
        st.subheader("📊 Gantt Chart")
        draw_gantt(schedule)
        st.image("outputs/gantt.png", use_container_width=True)

        # =========================
        # DOWNLOAD
        # =========================
        st.subheader("📥 Download Report")

        csv = timeline_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download CSV",
            data=csv,
            file_name="report.csv",
            mime="text/csv"
        )

else:
    st.info("⬆️ Upload CSV to start")