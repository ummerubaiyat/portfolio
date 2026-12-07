from datetime import datetime
import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


def exp_achievement_page():
    st.title("Experience & Honors")
    st.markdown(
        "<p class='section-subtitle'>Chronological view of professional roles, doctoral research tenure, and peer-recognized honors.</p>",
        unsafe_allow_html=True,
    )

    # --- Section 1: Experience Gantt Timeline (True Duration Encoding) ---
    st.subheader("Experience Timeline")

    roles = [
        {
            "Role": "Ph.D. Student (Intelligent Systems & Control)",
            "Organization": "Gunma University, Japan",
            "Track": "Academic Research",
            "Start": "2025-10-01",
            "End": "2026-12-07",
            "DisplayDate": "Oct 2025 – Present",
            "Summary": (
                "Conducting doctoral research on vision-centric 3D semantic occupancy prediction, "
                "evidential uncertainty quantification, and resilient machine learning under the MEXT Scholarship."
            ),
        },
        {
            "Role": "CEM Engineer",
            "Organization": "ZTE Corporation Bangladesh Ltd.",
            "Track": "Industry",
            "Start": "2025-02-01",
            "End": "2025-05-31",
            "DisplayDate": "Feb 2025 – May 2025",
            "Summary": (
                "Prepared service quality reports and reviewed KQI and QoE metrics to support ongoing "
                "performance improvements. Wrote Python scripts to assist with routine data processing "
                "and reporting, and helped present Big Data and SOC analysis summaries to clients."
            ),
        },
        {
            "Role": "System Engineer (Data Analyst)",
            "Organization": "Huawei Technologies (Bangladesh) Ltd.",
            "Track": "Industry",
            "Start": "2023-12-01",
            "End": "2024-12-31",
            "DisplayDate": "Dec 2023 – Dec 2024",
            "Summary": (
                "Connected to Hadoop environments using the fiber-beeline client to run HQL and Carbon Query "
                "XDR queries on large datasets. Assisted with data retrieval, statistical summaries, data "
                "transformations, and ETL workflows while following data security practices, and prepared "
                "Tableau views to share findings with stakeholders."
            ),
        },
        {
            "Role": "Software Developer",
            "Organization": "Radisson Digital Technologies Limited",
            "Track": "Industry",
            "Start": "2022-08-01",
            "End": "2023-02-28",
            "DisplayDate": "Aug 2022 – Feb 2023",
            "Summary": (
                "Assisted in maintaining and improving Android applications in Java by organizing dependencies "
                "and addressing performance issues. Built an image recognition prototype for an agricultural task "
                "using TensorFlow, OpenCV, and Keras, and analyzed pre- and post-training survey records for "
                "300 employees using Pandas, Matplotlib, and Seaborn."
            ),
        },
        {
            "Role": "AI Engineer",
            "Organization": "Monos Works International",
            "Track": "Industry",
            "Start": "2019-01-01",
            "End": "2020-06-30",
            "DisplayDate": "Jan 2019 – Jun 2020",
            "Summary": (
                "Worked on facial recognition and pose estimation models using OpenCV, exploring feature "
                "extraction and data augmentation steps. Conducted routine experiments and Python-based checks "
                "to study model behavior across samples."
            ),
        },
        {
            "Role": "Trainer (App Development)",
            "Organization": "Multimedia Content & Communications",
            "Track": "Industry & Teaching",
            "Start": "2018-05-01",
            "End": "2018-11-30",
            "DisplayDate": "May 2018 – Nov 2018",
            "Summary": (
                "Assisted with Android app development sessions in Java under a government-supported training "
                "program. Helped prepare introductory materials on app structure, UI/UX basics, and deployment, "
                "and introduced Firebase and TensorFlow Lite examples while supporting trainees with practical exercises."
            ),
        },
    ]

    df_roles = pd.DataFrame(roles)
    df_roles["Label"] = df_roles["Role"] + " | " + df_roles["Organization"]

    fig_gantt = px.timeline(
        df_roles,
        x_start="Start",
        x_end="End",
        y="Label",
        color="Track",
        custom_data=["Organization", "DisplayDate"],
        color_discrete_map={
            "Academic Research": "#4F6D44",
            "Industry": "#2A7B7B",
            "Industry & Teaching": "#C28538",
        },
    )
    fig_gantt.update_yaxes(autorange="reversed", title="")
    fig_gantt.update_xaxes(title="Timeline", gridcolor="rgba(148,163,184,0.2)")
    fig_gantt.update_traces(
        hovertemplate="<b>%{y}</b><br>Duration: %{customdata[1]}<extra></extra>"
    )
    fig_gantt.update_layout(
        height=370,
        margin=dict(t=20, l=10, r=20, b=40),
        legend_title_text="Track",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Georgia, serif", size=11),
    )
    st.plotly_chart(fig_gantt, use_container_width=True)

    st.subheader("Selected Industry Experience")
    for role in roles[1:]:
        st.markdown(
            f"""
            <div class="academic-card">
                <strong>{role['Role']}</strong>, {role['Organization']}
                <span style="float: right; color: #64748B; font-size: 0.9rem;">{role['DisplayDate']}</span><br>
                <div style="margin-top: 0.4rem;">{role['Summary']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # --- Section 2: Honors & Awards (Exact Chronological Dot-Timeline) ---
    st.markdown("---")
    st.subheader("Honors & Awards Timeline")

    honors = [
        ("Champion (¥100k Prize) | ISAS 2026 Challenge", "2026-10-01", "Oct 2026", "Research"),
        ("Asia Pacific Region Galloping Horse Award | Huawei", "2024-01-01", "Jan 2024", "Industry"),
        ("Data Science Scholar | Data Insight Career Program", "2021-08-01", "Aug 2021", "Scholarship"),
        ("Data Science Scholar | GreyCampus (OdinSchool)", "2021-03-01", "Mar 2021", "Scholarship"),
        ("Best Project Award | Learn IT, Girl! (4th Edition)", "2019-08-01", "Aug 2019", "Competition"),
        ("DIU Innovation Award | Daffodil ICT Carnival", "2018-12-01", "Dec 2018", "Competition"),
        ("Rising Star | Wedu Global", "2017-01-01", "Jan 2017", "Fellowship"),
        ("2nd Runner-Up | National Hackathon", "2016-10-01", "Oct 2016", "Competition"),
        ("Fellow | Wi-STEM: Women In STEM", "2016-09-01", "Sep 2016", "Fellowship"),
        ("Future Award | Electric Solar Vehicle Championship (ESVC)", "2014-06-01", "Jun 2014", "Competition"),
    ]

    # Sort chronologically oldest -> newest (newest at top of y-axis)
    honors_sorted = sorted(honors, key=lambda x: datetime.strptime(x[1], "%Y-%m-%d"))
    dates = [datetime.strptime(h[1], "%Y-%m-%d") for h in honors_sorted]
    labels = [h[0] for h in honors_sorted]
    date_strs = [h[2] for h in honors_sorted]
    categories = [h[3] for h in honors_sorted]

    cat_colors = {
        "Research": "#4F6D44",
        "Industry": "#2A7B7B",
        "Scholarship": "#C28538",
        "Competition": "#475569",
        "Fellowship": "#7C6F64",
    }

    fig, ax = plt.subplots(figsize=(10.5, 5.4), dpi=140)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    y_pos = list(range(len(honors_sorted)))
    min_date = datetime(2013, 10, 1)

    for y, d, d_str, cat in zip(y_pos, dates, date_strs, categories):
        color = cat_colors[cat]
        ax.hlines(y, min_date, d, color="#CBD5E1", linewidth=1.4, linestyle="-", zorder=1)
        ax.scatter(d, y, color=color, s=95, edgecolors="#1E293B", linewidth=0.9, zorder=3)
        ax.annotate(
            f" {d_str}",
            xy=(d, y),
            xytext=(6, 0),
            textcoords="offset points",
            va="center",
            ha="left",
            fontsize=8.8,
            color="#334155",
            fontfamily="serif",
        )

    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=9.2, fontfamily="serif", color="#1E293B")
    ax.set_xlim(min_date, datetime(2028, 3, 1))
    ax.xaxis.set_major_locator(mdates.YearLocator(2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.tick_params(axis="x", colors="#475569", labelsize=9)
    ax.tick_params(axis="y", length=0, pad=8)

    ax.grid(axis="x", linestyle="--", alpha=0.35, color="#94A3B8")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.set_xlabel("Year", fontsize=9.5, fontfamily="serif", color="#334155", labelpad=8)

    # Compact legend for category colors
    handles = [
        plt.Line2D([0], [0], marker="o", color="w", label=cat, markerfacecolor=col, markersize=7.5, markeredgecolor="#1E293B")
        for cat, col in cat_colors.items()
    ]
    ax.legend(
        handles=handles,
        loc="lower right",
        frameon=True,
        facecolor="white",
        edgecolor="#E2E8F0",
        fontsize=8.2,
        ncol=2,
    )

    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


if __name__ == "__main__":
    exp_achievement_page()
