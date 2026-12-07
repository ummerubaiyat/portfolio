from datetime import datetime
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


def plot_experience_gantt(roles):
    """True-scale horizontal Gantt chart with direct duration labels (transparent light/dark safe)."""
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["DejaVu Serif", "Georgia", "Times New Roman"]

    txt_primary = "#7D91A3"
    grid_col = "#7D91A3"

    track_colors = {
        "Academic Research": "#5E8450",
        "Data & Analytics": "#358F8F",
        "AI & Software": "#5C7388",
        "Training": "#CC8B3C",
    }

    fig, ax = plt.subplots(figsize=(11.2, 4.3), dpi=200)
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    y_pos = list(range(len(roles)))

    for y, role in zip(y_pos, roles):
        start_dt = datetime.strptime(role["Start"], "%Y-%m-%d")
        end_dt = datetime.strptime(role["End"], "%Y-%m-%d")
        width_days = max((end_dt - start_dt).days, 90)
        col = track_colors[role["Track"]]

        ax.barh(
            y,
            width_days,
            left=mdates.date2num(start_dt),
            height=0.50,
            color=col,
            edgecolor=grid_col,
            linewidth=0.75,
            alpha=0.92,
            zorder=3,
        )
        ax.text(
            mdates.date2num(end_dt) + 45,
            y,
            role["ShortDuration"],
            va="center",
            ha="left",
            fontsize=8.3,
            color=txt_primary,
        )

    ax.set_yticks(y_pos)
    ax.set_yticklabels(
        [f"{r['Role']}\n({r['ShortOrg']})" for r in roles],
        fontsize=8.6,
        color=txt_primary,
    )
    ax.invert_yaxis()

    ax.set_xlim(mdates.date2num(datetime(2017, 11, 1)), mdates.date2num(datetime(2028, 7, 1)))
    ax.xaxis.set_major_locator(mdates.YearLocator(1))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.tick_params(axis="x", labelsize=8.6, colors=txt_primary)
    ax.tick_params(axis="y", length=0, pad=8)
    ax.grid(axis="x", linestyle="--", alpha=0.25, color=grid_col)

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color(grid_col)
    ax.spines["left"].set_alpha(0.4)
    ax.spines["bottom"].set_color(grid_col)
    ax.spines["bottom"].set_alpha(0.4)

    handles = [
        plt.Rectangle((0, 0), 1, 1, facecolor=col, edgecolor=grid_col, linewidth=0.7, label=lbl)
        for lbl, col in track_colors.items()
    ]
    leg = ax.legend(handles=handles, loc="lower left", ncol=4, frameon=False, fontsize=8.2)
    for text in leg.get_texts():
        text.set_color(txt_primary)

    ax.set_title("Academic & Industry Experience Duration (2018 – Present)", loc="left", fontsize=11.2, fontweight="bold", color=txt_primary, pad=10)

    plt.tight_layout()
    return fig


def plot_honors_timeline():
    """Publication-grade chronological dot-timeline for honors and awards (transparent light/dark safe)."""
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["DejaVu Serif", "Georgia", "Times New Roman"]

    txt_primary = "#7D91A3"
    grid_col = "#7D91A3"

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

    honors_sorted = sorted(honors, key=lambda x: datetime.strptime(x[1], "%Y-%m-%d"))
    dates = [datetime.strptime(h[1], "%Y-%m-%d") for h in honors_sorted]
    labels = [h[0] for h in honors_sorted]
    date_strs = [h[2] for h in honors_sorted]
    categories = [h[3] for h in honors_sorted]

    cat_colors = {
        "Research": "#5E8450",
        "Industry": "#358F8F",
        "Scholarship": "#CC8B3C",
        "Competition": "#5C7388",
        "Fellowship": "#8C786A",
    }

    fig, ax = plt.subplots(figsize=(11.2, 5.2), dpi=200)
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    y_pos = list(range(len(honors_sorted)))
    min_date = datetime(2013, 10, 1)

    for y, d, d_str, cat in zip(y_pos, dates, date_strs, categories):
        col = cat_colors[cat]
        ax.hlines(y, min_date, d, color=grid_col, alpha=0.45, linewidth=1.4, zorder=1)
        ax.scatter(d, y, color=col, s=110, edgecolors=grid_col, linewidth=0.9, zorder=3)
        ax.annotate(
            f" {d_str}",
            xy=(d, y),
            xytext=(6, 0),
            textcoords="offset points",
            va="center",
            ha="left",
            fontsize=8.6,
            color=txt_primary,
        )

    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=8.8, color=txt_primary)
    ax.set_xlim(min_date, datetime(2028, 6, 1))
    ax.xaxis.set_major_locator(mdates.YearLocator(2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.tick_params(axis="x", colors=txt_primary, labelsize=8.8)
    ax.tick_params(axis="y", length=0, pad=8)

    ax.grid(axis="x", linestyle="--", alpha=0.25, color=grid_col)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color(grid_col)
    ax.spines["left"].set_alpha(0.4)
    ax.spines["bottom"].set_color(grid_col)
    ax.spines["bottom"].set_alpha(0.4)
    ax.set_xlabel("Year", fontsize=9.0, color=txt_primary, labelpad=6)

    handles = [
        plt.Line2D([0], [0], marker="o", color="none", label=cat, markerfacecolor=col, markersize=7.5, markeredgecolor=grid_col)
        for cat, col in cat_colors.items()
    ]
    leg = ax.legend(handles=handles, loc="lower right", frameon=False, fontsize=8.2, ncol=2)
    for text in leg.get_texts():
        text.set_color(txt_primary)

    ax.set_title("Honors & Awards Chronology (2014 – 2026)", loc="left", fontsize=11.2, fontweight="bold", color=txt_primary, pad=10)

    plt.tight_layout()
    return fig


def exp_achievement_page():
    st.title("Experience & Honors")
    st.markdown(
        "<p class='section-subtitle'>Professional roles, doctoral research tenure, and peer-recognized awards.</p>",
        unsafe_allow_html=True,
    )

    roles = [
        {
            "Role": "Ph.D. Student (Intelligent Systems & Control)",
            "Organization": "Gunma University, Japan",
            "ShortOrg": "Gunma University",
            "Track": "Academic Research",
            "Start": "2025-10-01",
            "End": "2026-12-07",
            "DisplayDate": "Oct 2025 – Present",
            "ShortDuration": "Oct 2025 – Present (Ongoing)",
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
            "ShortDuration": "Feb – May 2025 (4 mos)",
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
            "ShortDuration": "Dec 2023 – Dec 2024 (13 mos)",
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
            "ShortDuration": "Aug 2022 – Feb 2023 (7 mos)",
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
            "ShortDuration": "Jan 2019 – Jun 2020 (18 mos)",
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
            "ShortDuration": "May – Nov 2018 (7 mos)",
            "Summary": (
                "Assisted with Android app development sessions in Java under a government-supported training "
                "program. Helped prepare introductory materials on app structure, UI/UX basics, and deployment, "
                "and introduced Firebase and TensorFlow Lite examples while supporting trainees with practical exercises."
            ),
        },
    ]

    fig_gantt = plot_experience_gantt(roles)
    st.pyplot(fig_gantt, use_container_width=True, transparent=True)
    plt.close(fig_gantt)

    st.subheader("Selected Industry Experience")
    for role in roles[1:]:
        st.markdown(
            f"""
            <div class="academic-card">
                <strong>{role['Role']}</strong>, {role['Organization']}
                <span style="float: right; color: var(--slate-muted); font-size: 0.88rem;">{role['DisplayDate']}</span><br>
                <div style="margin-top: 0.35rem;">{role['Summary']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")
    fig_honors = plot_honors_timeline()
    st.pyplot(fig_honors, use_container_width=True, transparent=True)
    plt.close(fig_honors)


if __name__ == "__main__":
    exp_achievement_page()
