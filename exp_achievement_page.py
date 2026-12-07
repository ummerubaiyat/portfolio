from datetime import datetime
import streamlit as st
import pandas as pd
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

    fig, ax = plt.subplots(figsize=(11.2, 4.1), dpi=200)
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
            height=0.48,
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

    ax.set_title("Experience Timeline (2018 – Present)", loc="left", fontsize=11.2, fontweight="bold", color=txt_primary, pad=10)

    plt.tight_layout()
    return fig


def plot_honors_timeline(honors):
    """Publication-grade chronological dot-timeline for honors and awards (transparent light/dark safe)."""
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["DejaVu Serif", "Georgia", "Times New Roman"]

    txt_primary = "#7D91A3"
    grid_col = "#7D91A3"

    honors_sorted = sorted(honors, key=lambda x: datetime.strptime(x["Date"], "%Y-%m-%d"))
    dates = [datetime.strptime(h["Date"], "%Y-%m-%d") for h in honors_sorted]
    labels = [h["Label"] for h in honors_sorted]
    date_strs = [h["DateStr"] for h in honors_sorted]
    categories = [h["Category"] for h in honors_sorted]

    cat_colors = {
        "Research": "#5E8450",
        "Industry": "#358F8F",
        "Scholarship": "#CC8B3C",
        "Competition": "#5C7388",
        "Fellowship": "#8C786A",
    }

    fig, ax = plt.subplots(figsize=(11.2, 4.4), dpi=200)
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

    ax.set_title("Selected Honors & Awards (2014 – 2026)", loc="left", fontsize=11.2, fontweight="bold", color=txt_primary, pad=10)

    plt.tight_layout()
    return fig


def exp_achievement_page():
    st.title("Experience & Honors")
    st.markdown(
        "<p class='section-subtitle'>Academic and industry roles alongside selected honors.</p>",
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
            "ShortDuration": "Oct 2025 – Present",
        },
        {
            "Role": "CEM Engineer",
            "Organization": "ZTE Corporation Bangladesh Ltd.",
            "ShortOrg": "ZTE Bangladesh",
            "Track": "Data & Analytics",
            "Start": "2025-02-01",
            "End": "2025-05-31",
            "ShortDuration": "Feb – May 2025",
        },
        {
            "Role": "System Engineer (Data Analyst)",
            "Organization": "Huawei Technologies (Bangladesh) Ltd.",
            "ShortOrg": "Huawei Bangladesh",
            "Track": "Data & Analytics",
            "Start": "2023-12-01",
            "End": "2024-12-31",
            "ShortDuration": "Dec 2023 – Dec 2024",
        },
        {
            "Role": "Software Developer",
            "Organization": "Radisson Digital Technologies Limited",
            "ShortOrg": "Radisson Digital",
            "Track": "AI & Software",
            "Start": "2022-08-01",
            "End": "2023-02-28",
            "ShortDuration": "Aug 2022 – Feb 2023",
        },
        {
            "Role": "AI Engineer",
            "Organization": "Monos Works International",
            "ShortOrg": "Monos Works",
            "Track": "AI & Software",
            "Start": "2019-01-01",
            "End": "2020-06-30",
            "ShortDuration": "Jan 2019 – Jun 2020",
        },
        {
            "Role": "Trainer (App Development)",
            "Organization": "Multimedia Content & Communications",
            "ShortOrg": "MCC",
            "Track": "Training",
            "Start": "2018-05-01",
            "End": "2018-11-30",
            "ShortDuration": "May – Nov 2018",
        },
    ]

    fig_gantt = plot_experience_gantt(roles)
    st.pyplot(fig_gantt, use_container_width=True, transparent=True)
    plt.close(fig_gantt)

    st.markdown("---")

    honors = [
        {"Label": "Champion (¥100k Prize) | ISAS 2026 Challenge", "Date": "2026-10-01", "DateStr": "Oct 2026", "Category": "Research"},
        {"Label": "Asia Pacific Region Galloping Horse Award | Huawei", "Date": "2024-01-01", "DateStr": "Jan 2024", "Category": "Industry"},
        {"Label": "Data Science Scholar | Data Insight Career Program", "Date": "2021-08-01", "DateStr": "Aug 2021", "Category": "Scholarship"},
        {"Label": "Data Science Scholar | GreyCampus (OdinSchool)", "Date": "2021-03-01", "DateStr": "Mar 2021", "Category": "Scholarship"},
        {"Label": "Best Project Award | Learn IT, Girl! (4th Edition)", "Date": "2019-08-01", "DateStr": "Aug 2019", "Category": "Competition"},
        {"Label": "DIU Innovation Award | Daffodil ICT Carnival", "Date": "2018-12-01", "DateStr": "Dec 2018", "Category": "Competition"},
        {"Label": "Rising Star | Wedu Global", "Date": "2017-01-01", "DateStr": "Jan 2017", "Category": "Fellowship"},
        {"Label": "2nd Runner-Up | National Hackathon", "Date": "2016-10-01", "DateStr": "Oct 2016", "Category": "Competition"},
        {"Label": "Fellow | Wi-STEM: Women In STEM", "Date": "2016-09-01", "DateStr": "Sep 2016", "Category": "Fellowship"},
        {"Label": "Future Award | Electric Solar Vehicle Championship (ESVC)", "Date": "2014-06-01", "DateStr": "Jun 2014", "Category": "Competition"},
    ]

    fig_honors = plot_honors_timeline(honors)
    st.pyplot(fig_honors, use_container_width=True, transparent=True)
    plt.close(fig_honors)

    with st.expander("Concise Record of Honors"):
        st.dataframe(
            pd.DataFrame(honors)[["Label", "DateStr", "Category"]].rename(
                columns={"Label": "Honor / Award", "DateStr": "Date", "Category": "Domain"}
            ),
            use_container_width=True,
            hide_index=True,
        )


if __name__ == "__main__":
    exp_achievement_page()
