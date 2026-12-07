import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def plot_experience_gantt(roles):
    """Theme-native horizontal Gantt chart with direct duration labels (pure calendar time)."""
    df = pd.DataFrame(roles)
    df["YLabel"] = df["Role"] + "<br><i>" + df["ShortOrg"] + "</i>"

    fig = px.timeline(
        df,
        x_start="Start",
        x_end="End",
        y="YLabel",
        color="Track",
        text="ShortDuration",
        color_discrete_map={
            "Academic Research": "#5E8450",
            "Data & Analytics": "#358F8F",
            "AI & Software": "#5C7388",
            "Training": "#CC8B3C",
        },
    )
    fig.update_yaxes(autorange="reversed", title="", tickfont=dict(family="Georgia, serif", size=11))
    fig.update_xaxes(
        title="",
        range=["2017-10-01", "2029-09-01"],
        dtick="M12",
        tickformat="%Y",
        showgrid=True,
        gridcolor="rgba(128, 142, 155, 0.18)",
        tickfont=dict(family="Georgia, serif", size=11),
    )
    fig.update_traces(
        textposition="outside",
        cliponaxis=False,
        textfont=dict(family="Georgia, serif", size=11),
        marker_line_color="rgba(148, 163, 184, 0.55)",
        marker_line_width=1,
        hoverinfo="skip",
    )
    fig.update_layout(
        title=dict(
            text="Academic & Industry Experience Timeline (2018 – Present)",
            font=dict(family="Georgia, serif", size=15),
            x=0,
        ),
        height=410,
        margin=dict(t=48, l=10, r=20, b=35),
        legend=dict(
            title="",
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="right",
            x=1.0,
            font=dict(family="Georgia, serif", size=11),
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        dragmode=False,
    )
    return fig


def plot_honors_timeline():
    """Theme-native chronological dot-timeline on a true calendar axis (zero arbitrary counts)."""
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

    df_h = pd.DataFrame(honors, columns=["Label", "Date", "DateStr", "Category"])
    df_h["DateDT"] = pd.to_datetime(df_h["Date"])
    df_h = df_h.sort_values("DateDT", ascending=True).reset_index(drop=True)

    cat_colors = {
        "Research": "#5E8450",
        "Industry": "#358F8F",
        "Scholarship": "#CC8B3C",
        "Competition": "#5C7388",
        "Fellowship": "#8C786A",
    }

    fig = go.Figure()
    min_date = "2013-09-01"

    # Horizontal stems
    for _, row in df_h.iterrows():
        fig.add_trace(
            go.Scatter(
                x=[min_date, row["Date"]],
                y=[row["Label"], row["Label"]],
                mode="lines",
                line=dict(color="rgba(128, 142, 155, 0.35)", width=1.8),
                showlegend=False,
                hoverinfo="skip",
            )
        )

    # Category markers with direct date labels
    for cat, color in cat_colors.items():
        sub = df_h[df_h["Category"] == cat]
        if sub.empty:
            continue
        fig.add_trace(
            go.Scatter(
                x=sub["Date"],
                y=sub["Label"],
                mode="markers+text",
                name=cat,
                marker=dict(
                    size=12,
                    color=color,
                    line=dict(color="rgba(148, 163, 184, 0.75)", width=1),
                ),
                text=["  " + d for d in sub["DateStr"]],
                textposition="middle right",
                textfont=dict(family="Georgia, serif", size=11),
                hoverinfo="skip",
            )
        )

    fig.update_layout(
        title=dict(
            text="Honors & Awards Chronology (2014 – 2026)",
            font=dict(family="Georgia, serif", size=15),
            x=0,
        ),
        xaxis=dict(
            title="",
            range=[min_date, "2029-04-01"],
            dtick="M24",
            tickformat="%Y",
            showgrid=True,
            gridcolor="rgba(128, 142, 155, 0.18)",
            zeroline=False,
            tickfont=dict(family="Georgia, serif", size=11),
        ),
        yaxis=dict(
            title="",
            categoryorder="array",
            categoryarray=df_h["Label"].tolist(),
            showgrid=False,
            tickfont=dict(family="Georgia, serif", size=11),
        ),
        height=470,
        margin=dict(t=52, l=10, r=20, b=35),
        legend=dict(
            title="",
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="right",
            x=1.0,
            font=dict(family="Georgia, serif", size=11),
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        dragmode=False,
    )
    return fig


def exp_achievement_page():
    st.title("Experience & Honors")
    st.markdown(
        "<p class='section-subtitle'>Professional roles, doctoral research tenure, and peer-recognized awards.</p>",
        unsafe_allow_html=True,
    )

    roles = [
        {
            "Role": "Ph.D. Student (Intelligent Systems)",
            "Organization": "Gunma University, Japan",
            "ShortOrg": "Gunma University",
            "Track": "Academic Research",
            "Start": "2025-10-01",
            "End": "2026-12-07",
            "DisplayDate": "Oct 2025 – Present",
            "ShortDuration": "  Oct 2025 – Present",
            "Summary": (
                "Conducting doctoral research on vision-centric 3D semantic occupancy prediction, "
                "evidential uncertainty quantification, and resilient machine learning under the MEXT Scholarship."
            ),
        },
        {
            "Role": "CEM Engineer",
            "Organization": "ZTE Corporation Bangladesh Ltd.",
            "ShortOrg": "ZTE Bangladesh",
            "Track": "Data & Analytics",
            "Start": "2025-02-01",
            "End": "2025-05-31",
            "DisplayDate": "Feb 2025 – May 2025",
            "ShortDuration": "  Feb – May 2025",
            "Summary": (
                "Prepared service quality reports and reviewed KQI and QoE metrics to support ongoing "
                "performance improvements. Wrote Python scripts to assist with routine data processing "
                "and reporting, and helped present Big Data and SOC analysis summaries to clients."
            ),
        },
        {
            "Role": "System Engineer (Data Analyst)",
            "Organization": "Huawei Technologies (Bangladesh) Ltd.",
            "ShortOrg": "Huawei Bangladesh",
            "Track": "Data & Analytics",
            "Start": "2023-12-01",
            "End": "2024-12-31",
            "DisplayDate": "Dec 2023 – Dec 2024",
            "ShortDuration": "  Dec 2023 – Dec 2024",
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
            "ShortOrg": "Radisson Digital",
            "Track": "AI & Software",
            "Start": "2022-08-01",
            "End": "2023-02-28",
            "DisplayDate": "Aug 2022 – Feb 2023",
            "ShortDuration": "  Aug 2022 – Feb 2023",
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
            "ShortOrg": "Monos Works",
            "Track": "AI & Software",
            "Start": "2019-01-01",
            "End": "2020-06-30",
            "DisplayDate": "Jan 2019 – Jun 2020",
            "ShortDuration": "  Jan 2019 – Jun 2020",
            "Summary": (
                "Worked on facial recognition and pose estimation models using OpenCV, exploring feature "
                "extraction and data augmentation steps. Conducted routine experiments and Python-based checks "
                "to study model behavior across samples."
            ),
        },
        {
            "Role": "Trainer (App Development)",
            "Organization": "Multimedia Content & Communications",
            "ShortOrg": "MCC",
            "Track": "Training",
            "Start": "2018-05-01",
            "End": "2018-11-30",
            "DisplayDate": "May 2018 – Nov 2018",
            "ShortDuration": "  May – Nov 2018",
            "Summary": (
                "Assisted with Android app development sessions in Java under a government-supported training "
                "program. Helped prepare introductory materials on app structure, UI/UX basics, and deployment, "
                "and introduced Firebase and TensorFlow Lite examples while supporting trainees with practical exercises."
            ),
        },
    ]

    st.plotly_chart(
        plot_experience_gantt(roles),
        use_container_width=True,
        theme="streamlit",
        config={"displayModeBar": False, "scrollZoom": False},
    )

    st.subheader("Selected Industry Experience")
    for role in roles[1:]:
        st.markdown(
            f"""
            <div class="academic-card">
                <strong>{role['Role']}</strong>, {role['Organization']}
                <span class="muted-meta" style="float: right;">{role['DisplayDate']}</span><br>
                <div style="margin-top: 0.35rem;">{role['Summary']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.plotly_chart(
        plot_honors_timeline(),
        use_container_width=True,
        theme="streamlit",
        config={"displayModeBar": False, "scrollZoom": False},
    )


if __name__ == "__main__":
    exp_achievement_page()
