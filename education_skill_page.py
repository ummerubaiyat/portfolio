import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches


def plot_education_summary():
    """Two-panel academic visual: Degree Progression Ladder + Calibrated GPA Chart."""
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["DejaVu Serif", "Georgia", "Times New Roman"]

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.2, 3.4), dpi=200, gridspec_kw={"width_ratios": [1.15, 1.0]}
    )
    fig.patch.set_facecolor("#FFFFFF")
    for ax in (ax1, ax2):
        ax.set_facecolor("#FFFFFF")

    # Left panel: Degree progression ladder
    steps = [
        (0, "B.Sc. in Computer Science & Engineering", "Daffodil International University | 2014 – 2018", "#64748B"),
        (1, "M.Sc. in Applied Statistics & Data Science", "Jahangirnagar University | 2021 – 2022", "#2A7B7B"),
        (2, "Ph.D. in Intelligent Systems & Control", "Gunma University, Japan | Oct 2025 – Exp. Sep 2028 (MEXT)", "#4F6D44"),
    ]

    ax1.plot([0.12, 0.12], [0, 2], color="#CBD5E1", linewidth=2.0, zorder=1)
    for y, deg, inst, col in steps:
        ax1.scatter(0.12, y, s=160, color=col, edgecolors="#1E293B", linewidth=1.0, zorder=3)
        ax1.text(0.22, y + 0.11, deg, fontsize=9.0, fontweight="bold", color="#1E293B", va="center")
        ax1.text(0.22, y - 0.14, inst, fontsize=8.0, color="#475569", va="center")

    ax1.set_xlim(0, 2.2)
    ax1.set_ylim(-0.55, 2.55)
    ax1.axis("off")
    ax1.set_title("Academic Progression", loc="left", fontsize=10.8, fontweight="bold", color="#1E293B", pad=8)

    # Right panel: Calibrated GPA lollipop chart (0.00 to 4.00 scale)
    degrees = ["B.Sc. CSE\n(DIU, 2018)", "M.Sc. Applied Stat.\n& DS (JU, 2022)"]
    gpas = [3.62, 3.71]
    colors = ["#2A7B7B", "#4F6D44"]
    y_pos = [0, 1]

    ax2.axvline(4.0, color="#94A3B8", linestyle=":", linewidth=1.2, zorder=1)
    ax2.text(3.96, 1.38, "Scale Max (4.00)", fontsize=7.8, color="#64748B", ha="right")

    for y, gpa, col in zip(y_pos, gpas, colors):
        ax2.hlines(y, 0, gpa, color="#CBD5E1", linewidth=3.0, zorder=2)
        ax2.scatter(gpa, y, s=180, color=col, edgecolors="#1E293B", linewidth=1.0, zorder=4)
        pct = gpa / 4.0 * 100
        ax2.text(
            gpa + 0.10, y, f"{gpa:.2f} / 4.00\n({pct:.1f}%)",
            va="center", ha="left", fontsize=8.5, fontweight="bold", color="#1E293B"
        )

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(degrees, fontsize=8.8, color="#1E293B")
    ax2.set_xlim(0, 4.95)
    ax2.set_ylim(-0.55, 1.65)
    ax2.set_xticks([0, 1.0, 2.0, 3.0, 4.0])
    ax2.set_xlabel("Cumulative GPA (4.00 Scale)", fontsize=8.8, color="#334155")
    ax2.tick_params(axis="y", length=0, pad=8)
    ax2.tick_params(axis="x", labelsize=8.5, colors="#475569")
    ax2.grid(axis="x", linestyle="--", alpha=0.3, color="#94A3B8")
    for spine in ["top", "right"]:
        ax2.spines[spine].set_visible(False)
    ax2.spines["left"].set_color("#CBD5E1")
    ax2.spines["bottom"].set_color("#CBD5E1")
    ax2.set_title("Completed Degrees: Verified GPA", loc="left", fontsize=10.8, fontweight="bold", color="#1E293B", pad=8)

    plt.tight_layout()
    return fig


def plot_direct_skill_stack():
    """Zero-hover horizontal bar chart with every verified tool printed directly on canvas."""
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["DejaVu Serif", "Georgia", "Times New Roman"]

    skill_groups = [
        ("Libraries &\nFrameworks", 8, "PyTorch, OpenMMLab, TensorFlow, Keras,\nOpenCV, Pandas, Matplotlib, Seaborn", "#2A7B7B"),
        ("Applied Statistics\n& Machine Learning", 5, "Statistical Analysis, Deep Learning, Machine Learning,\nComputer Vision, Trend Analysis", "#4F6D44"),
        ("Data, Visualization\n& Cloud", 5, "ETL, Hadoop, Tableau, Huawei Cloud, Excel", "#C28538"),
        ("Research Tools &\nEnvironments", 4, "LaTeX, Docker, Linux, Shell Scripting", "#475569"),
        ("Programming\nLanguages", 3, "Python, SQL, Java", "#64748B"),
    ]

    fig, ax = plt.subplots(figsize=(11.2, 4.2), dpi=200)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    y_pos = list(range(len(skill_groups)))
    for y, (domain, count, tools, col) in zip(y_pos, skill_groups):
        ax.barh(y, count, height=0.52, color=col, edgecolor="#1E293B", linewidth=0.7, alpha=0.92, zorder=3)
        ax.text(count / 2, y, str(count), va="center", ha="center", color="#FFFFFF", fontsize=9.2, fontweight="bold", zorder=4)
        ax.text(count + 0.35, y, tools, va="center", ha="left", color="#1E293B", fontsize=8.6, linespacing=1.35)

    ax.set_yticks(y_pos)
    ax.set_yticklabels([g[0] for g in skill_groups], fontsize=9.0, fontweight="bold", color="#1E293B")
    ax.invert_yaxis()
    ax.set_xlim(0, 21.5)
    ax.set_xticks([0, 2, 4, 6, 8])
    ax.set_xlabel("Verified Competencies per Domain (Exact Stack Shown Inline)", fontsize=8.8, color="#475569")
    ax.tick_params(axis="y", length=0, pad=10)
    ax.tick_params(axis="x", labelsize=8.5, colors="#475569")
    ax.grid(axis="x", linestyle="--", alpha=0.25, color="#94A3B8")

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.set_title("Technical Stack Coverage (Verified CV Stack)", loc="left", fontsize=11.2, fontweight="bold", color="#1E293B", pad=10)

    plt.tight_layout()
    return fig


def plot_certifications_breakdown(df_courses):
    """Compact horizontal bar overview of certifications and workshops with direct labels."""
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["DejaVu Serif", "Georgia", "Times New Roman"]

    summary = [
        ("Data Science & Statistics", 5, "2020 (Coursera Specializations)", "#4F6D44"),
        ("Training & Workshops", 4, "2021 – 2024 (QWorld, Hertie, SDG AI, OdinSchool)", "#C28538"),
        ("AI & Deep Learning", 3, "2020 (DeepLearning.AI, Univ. of Washington)", "#2A7B7B"),
        ("Big Data & Programming", 3, "2020 (Cloudera, Google, Univ. of Michigan)", "#475569"),
        ("Language & Industry", 2, "2024 (IELTS Academic 6.5, Huawei IP Network)", "#64748B"),
    ]

    fig, ax = plt.subplots(figsize=(11.2, 2.85), dpi=200)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    y_pos = list(range(len(summary)))
    for y, (cat, cnt, detail, col) in zip(y_pos, summary):
        ax.barh(y, cnt, height=0.54, color=col, edgecolor="#1E293B", linewidth=0.7, alpha=0.9, zorder=3)
        ax.text(cnt + 0.18, y, f"{cnt}  |  {detail}", va="center", ha="left", fontsize=8.5, color="#1E293B")

    ax.set_yticks(y_pos)
    ax.set_yticklabels([s[0] for s in summary], fontsize=8.8, fontweight="bold", color="#1E293B")
    ax.invert_yaxis()
    ax.set_xlim(0, 12.2)
    ax.set_xticks([0, 2, 4, 6])
    ax.tick_params(axis="y", length=0, pad=8)
    ax.tick_params(axis="x", labelsize=8.5, colors="#475569")
    ax.grid(axis="x", linestyle="--", alpha=0.25, color="#94A3B8")

    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.set_title("Selected Certifications, Specializations & Workshops (17 Records)", loc="left", fontsize=11.0, fontweight="bold", color="#1E293B", pad=8)

    plt.tight_layout()
    return fig


def education_skill_page():
    st.title("Education & Skills")
    st.markdown(
        "<p class='section-subtitle'>Academic credentials, calibrated degree metrics, technical stack, and verified coursework.</p>",
        unsafe_allow_html=True,
    )

    fig_edu = plot_education_summary()
    st.pyplot(fig_edu, use_container_width=True)
    plt.close(fig_edu)

    st.markdown("---")

    fig_skills = plot_direct_skill_stack()
    st.pyplot(fig_skills, use_container_width=True)
    plt.close(fig_skills)

    st.markdown("---")

    courses = [
        ("Language & Industry", "IELTS Academic (Overall 6.5: R-6.0, W-6.0, L-6.5, S-6.5)", "IELTS", "2024", ""),
        ("Language & Industry", "Huawei Certified Specialist Associate (Presales-IP Network)", "Huawei", "2024", ""),
        ("Training & Workshops", "QBronze Using Qiskit (Quantum Computing & Programming)", "QWorld", "Feb 2024", ""),
        ("Training & Workshops", "Data Science Summer School", "Hertie School Data Science Lab", "Aug 2023", ""),
        ("Training & Workshops", "Mentee, SDG AI Lab", "SDG AI Lab", "Feb – Mar 2023", ""),
        ("Training & Workshops", "Certified Data Science Professional", "OdinSchool", "Sep 2021", "https://learn.odinschool.com/verify-certificate?serialno=CT3KN5AW"),
        ("Data Science & Statistics", "Data Mining Specialization", "University of Illinois", "2020", "https://www.coursera.org/account/accomplishments/specialization/BQAJMQRNY7PB"),
        ("Data Science & Statistics", "Data Science: Statistics and Machine Learning Specialization", "Johns Hopkins University", "2020", "https://www.coursera.org/account/accomplishments/specialization/N54CG2P3DDK5"),
        ("Data Science & Statistics", "Data Analysis and Interpretation Specialization", "Wesleyan University", "2020", "https://www.coursera.org/account/accomplishments/specialization/UNMYW8HX5Q39"),
        ("Data Science & Statistics", "Data Science Specialization", "Johns Hopkins University", "2020", "https://www.coursera.org/account/accomplishments/specialization/89JEM8LK9Y6V"),
        ("Data Science & Statistics", "Applied Data Science with Python Specialization", "University of Michigan", "2020", "https://www.coursera.org/account/accomplishments/specialization/492KKWV3XEHD"),
        ("AI & Deep Learning", "Machine Learning Specialization", "University of Washington", "2020", "https://www.coursera.org/account/accomplishments/specialization/8C9R8X27DY9E"),
        ("AI & Deep Learning", "DeepLearning.AI TensorFlow Developer Specialization", "DeepLearning.AI", "2020", "https://www.coursera.org/account/accomplishments/professional-cert/ESV6TRNUJ4PH"),
        ("AI & Deep Learning", "Deep Learning Specialization", "DeepLearning.AI", "2020", "https://www.coursera.org/account/accomplishments/specialization/XY5RU7QF9FP5"),
        ("Big Data & Programming", "Modern Big Data Analysis with SQL Specialization", "Cloudera", "2020", "https://www.coursera.org/account/accomplishments/specialization/6DU2TEHVXCRS"),
        ("Big Data & Programming", "Google IT Automation with Python Specialization", "Google", "2020", "https://www.coursera.org/account/accomplishments/professional-cert/3KACK4SUQS7R"),
        ("Big Data & Programming", "Python 3 Programming Specialization", "University of Michigan", "2020", "https://www.coursera.org/account/accomplishments/specialization/55BUEDDL4PK3"),
    ]
    df_courses = pd.DataFrame(courses, columns=["Category", "Title", "Provider", "Year", "Credential URL"])

    fig_certs = plot_certifications_breakdown(df_courses)
    st.pyplot(fig_certs, use_container_width=True)
    plt.close(fig_certs)

    st.markdown("<div style='height: 0.4rem;'></div>", unsafe_allow_html=True)
    selected_cat = st.radio(
        "Filter credentials by category",
        ["All"] + list(df_courses["Category"].unique()),
        horizontal=True,
    )
    filtered = df_courses if selected_cat == "All" else df_courses[df_courses["Category"] == selected_cat]

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Credential URL": st.column_config.LinkColumn("Verification", display_text="Verify Link")
        },
    )


if __name__ == "__main__":
    education_skill_page()
