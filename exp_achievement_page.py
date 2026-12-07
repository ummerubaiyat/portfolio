from datetime import datetime
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


def plot_honors_timeline(honors):
    """Understated chronological dot-timeline for honors and awards (transparent light/dark safe)."""
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["DejaVu Serif", "Georgia", "Times New Roman"]

    txt_primary = "#7D91A3"
    grid_col = "#7D91A3"
    dot_col = "#5E8450"

    honors_sorted = sorted(honors, key=lambda x: datetime.strptime(x["Date"], "%Y-%m-%d"))
    dates = [datetime.strptime(h["Date"], "%Y-%m-%d") for h in honors_sorted]
    labels = [h["Label"] for h in honors_sorted]
    date_strs = [h["DateStr"] for h in honors_sorted]

    fig, ax = plt.subplots(figsize=(11.2, 4.3), dpi=200)
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    y_pos = list(range(len(honors_sorted)))
    min_date = datetime(2013, 10, 1)

    for y, d, d_str in zip(y_pos, dates, date_strs):
        ax.hlines(y, min_date, d, color=grid_col, alpha=0.42, linewidth=1.3, zorder=1)
        ax.scatter(d, y, color=dot_col, s=95, edgecolors=grid_col, linewidth=0.9, zorder=3)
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

    ax.set_title(
        "Honors & Awards (2014 – 2026)",
        loc="left",
        fontsize=11.2,
        fontweight="bold",
        color=txt_primary,
        pad=10,
    )

    plt.tight_layout()
    return fig


def exp_achievement_page():
    st.title("Professional Background")
    st.markdown(
        "<p class='section-subtitle'>Prior industry roles and honors received over the course of study and work.</p>",
        unsafe_allow_html=True,
    )

    st.subheader("Experience")

    roles = [
        {
            "Role": "CEM Engineer",
            "Organization": "ZTE Corporation Bangladesh Ltd.",
            "Period": "Feb 2025 – May 2025",
            "Description": (
                "Prepared service quality reports and reviewed KQI and QoE metrics to support ongoing "
                "performance improvements. Wrote Python scripts to assist with routine data processing "
                "and reporting, and helped present Big Data and SOC analysis summaries to clients."
            ),
        },
        {
            "Role": "System Engineer (Data Analyst)",
            "Organization": "Huawei Technologies (Bangladesh) Ltd.",
            "Period": "Dec 2023 – Dec 2024",
            "Description": (
                "Connected to Hadoop environments using the fiber-beeline client to run HQL and Carbon Query "
                "XDR queries on large datasets. Assisted with data retrieval, statistical summaries, data "
                "transformations, and ETL workflows while following data security practices, and prepared "
                "Tableau views to share findings with stakeholders."
            ),
        },
        {
            "Role": "Software Developer",
            "Organization": "Radisson Digital Technologies Limited",
            "Period": "Aug 2022 – Feb 2023",
            "Description": (
                "Assisted in maintaining and improving Android applications in Java by organizing dependencies "
                "and addressing performance issues. Built an image recognition prototype for an agricultural task "
                "using TensorFlow, OpenCV, and Keras, and analyzed pre- and post-training survey records for "
                "300 employees using Pandas, Matplotlib, and Seaborn."
            ),
        },
        {
            "Role": "AI Engineer",
            "Organization": "Monos Works International",
            "Period": "Jan 2019 – Jun 2020",
            "Description": (
                "Worked on facial recognition and pose estimation models using OpenCV, exploring feature "
                "extraction and data augmentation steps. Conducted routine experiments and Python-based checks "
                "to study model behavior across samples."
            ),
        },
        {
            "Role": "Trainer (App Development)",
            "Organization": "Multimedia Content & Communications",
            "Period": "May 2018 – Nov 2018",
            "Description": (
                "Assisted with Android app development sessions in Java under a government-supported training "
                "program. Helped prepare introductory materials on app structure, UI/UX basics, and deployment, "
                "and introduced Firebase and TensorFlow Lite examples while supporting trainees with practical exercises."
            ),
        },
    ]

    for role in roles:
        st.markdown(
            f"""
            <div class="academic-card">
                <strong>{role['Role']}</strong>, {role['Organization']}
                <span style="float: right; color: var(--slate-muted); font-size: 0.88rem;">{role['Period']}</span><br>
                <div style="margin-top: 0.35rem;">{role['Description']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")

    honors = [
        {"Label": "Champion (¥100k Prize) | ISAS 2026 Challenge", "Date": "2026-10-01", "DateStr": "Oct 2026"},
        {"Label": "Asia Pacific Region Galloping Horse Award | Huawei", "Date": "2024-01-01", "DateStr": "Jan 2024"},
        {"Label": "Data Science Scholar | Data Insight Career Program", "Date": "2021-08-01", "DateStr": "Aug 2021"},
        {"Label": "Data Science Scholar | GreyCampus (OdinSchool)", "Date": "2021-03-01", "DateStr": "Mar 2021"},
        {"Label": "Best Project Award | Learn IT, Girl! (4th Edition)", "Date": "2019-08-01", "DateStr": "Aug 2019"},
        {"Label": "DIU Innovation Award | Daffodil ICT Carnival", "Date": "2018-12-01", "DateStr": "Dec 2018"},
        {"Label": "Rising Star | Wedu Global", "Date": "2017-01-01", "DateStr": "Jan 2017"},
        {"Label": "2nd Runner-Up | National Hackathon", "Date": "2016-10-01", "DateStr": "Oct 2016"},
        {"Label": "Fellow | Wi-STEM: Women In STEM", "Date": "2016-09-01", "DateStr": "Sep 2016"},
        {"Label": "Future Award | Electric Solar Vehicle Championship (ESVC)", "Date": "2014-06-01", "DateStr": "Jun 2014"},
    ]

    fig_honors = plot_honors_timeline(honors)
    st.pyplot(fig_honors, use_container_width=True, transparent=True)
    plt.close(fig_honors)


if __name__ == "__main__":
    exp_achievement_page()
