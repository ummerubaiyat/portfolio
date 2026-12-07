import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


def plot_education_summary():
    """Two-panel academic visual: Degree Progression Ladder + Calibrated GPA Chart (transparent theme-safe)."""
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["DejaVu Serif", "Georgia", "Times New Roman"]

    txt_primary = "#7D91A3"
    grid_col = "#7D91A3"

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.2, 3.4), dpi=200, gridspec_kw={"width_ratios": [1.15, 1.0]}
    )
    fig.patch.set_alpha(0.0)
    for ax in (ax1, ax2):
        ax.patch.set_alpha(0.0)

    # Left panel: Degree progression ladder
    steps = [
        (0, "B.Sc. in Computer Science & Engineering", "Daffodil International University | 2014 – 2018", "#5C7388"),
        (1, "M.Sc. in Applied Statistics & Data Science", "Jahangirnagar University | 2021 – 2022", "#358F8F"),
        (2, "Ph.D. in Intelligent Systems & Control", "Gunma University, Japan | Oct 2025 – Exp. Sep 2028 (MEXT)", "#5E8450"),
    ]

    ax1.plot([0.12, 0.12], [0, 2], color=grid_col, alpha=0.45, linewidth=2.0, zorder=1)
    for y, deg, inst, col in steps:
        ax1.scatter(0.12, y, s=160, color=col, edgecolors=grid_col, linewidth=1.0, zorder=3)
        ax1.text(0.22, y + 0.11, deg, fontsize=9.0, fontweight="bold", color=txt_primary, va="center")
        ax1.text(0.22, y - 0.14, inst, fontsize=8.0, color=txt_primary, alpha=0.85, va="center")

    ax1.set_xlim(0, 2.2)
    ax1.set_ylim(-0.55, 2.55)
    ax1.axis("off")
    ax1.set_title("Academic Progression", loc="left", fontsize=10.8, fontweight="bold", color=txt_primary, pad=8)

    # Right panel: Calibrated GPA lollipop chart (0.00 to 4.00 scale)
    degrees = ["B.Sc. CSE\n(DIU, 2018)", "M.Sc. Applied Stat.\n& DS (JU, 2022)"]
    gpas = [3.62, 3.71]
    colors = ["#358F8F", "#5E8450"]
    y_pos = [0, 1]

    ax2.axvline(4.0, color=grid_col, alpha=0.55, linestyle=":", linewidth=1.2, zorder=1)
    ax2.text(3.96, 1.38, "Scale Max (4.00)", fontsize=7.8, color=txt_primary, ha="right")

    for y, gpa, col in zip(y_pos, gpas, colors):
        ax2.hlines(y, 0, gpa, color=grid_col, alpha=0.45, linewidth=3.0, zorder=2)
        ax2.scatter(gpa, y, s=180, color=col, edgecolors=grid_col, linewidth=1.0, zorder=4)
        pct = gpa / 4.0 * 100
        ax2.text(
            gpa + 0.10, y, f"{gpa:.2f} / 4.00\n({pct:.1f}%)",
            va="center", ha="left", fontsize=8.5, fontweight="bold", color=txt_primary
        )

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(degrees, fontsize=8.8, color=txt_primary)
    ax2.set_xlim(0, 4.95)
    ax2.set_ylim(-0.55, 1.65)
    ax2.set_xticks([0, 1.0, 2.0, 3.0, 4.0])
    ax2.set_xlabel("Cumulative GPA (4.00 Scale)", fontsize=8.8, color=txt_primary)
    ax2.tick_params(axis="y", length=0, pad=8)
    ax2.tick_params(axis="x", labelsize=8.5, colors=txt_primary)
    ax2.grid(axis="x", linestyle="--", alpha=0.25, color=grid_col)
    for spine in ["top", "right"]:
        ax2.spines[spine].set_visible(False)
    ax2.spines["left"].set_color(grid_col)
    ax2.spines["left"].set_alpha(0.4)
    ax2.spines["bottom"].set_color(grid_col)
    ax2.spines["bottom"].set_alpha(0.4)
    ax2.set_title("Completed Degrees: Verified GPA", loc="left", fontsize=10.8, fontweight="bold", color=txt_primary, pad=8)

    plt.tight_layout()
    return fig


def education_skill_page():
    st.title("Education & Skills")
    st.markdown(
        "<p class='section-subtitle'>Academic credentials, calibrated degree metrics, technical stack, and verified coursework.</p>",
        unsafe_allow_html=True,
    )

    fig_edu = plot_education_summary()
    st.pyplot(fig_edu, use_container_width=True, transparent=True)
    plt.close(fig_edu)

    st.markdown("---")
    st.subheader("Technical Skills")

    skill_groups = [
        ("Applied Statistics & Machine Learning", ["Statistical Analysis", "Deep Learning", "Machine Learning", "Computer Vision", "Trend Analysis"], "var(--accent-olive)"),
        ("Libraries & Frameworks", ["PyTorch", "OpenMMLab", "TensorFlow", "Keras", "OpenCV", "Pandas", "Matplotlib", "Seaborn"], "var(--accent-teal)"),
        ("Data, Visualization & Cloud", ["ETL", "Hadoop", "Tableau", "Huawei Cloud", "Excel"], "var(--accent-amber)"),
        ("Research Tools & Environments", ["LaTeX", "Docker", "Linux", "Shell Scripting"], "var(--slate-muted)"),
        ("Programming Languages", ["Python", "SQL", "Java"], "var(--slate-muted)"),
    ]

    c1, c2 = st.columns(2, gap="medium")
    for idx, (domain, items, border_col) in enumerate(skill_groups):
        target_col = c1 if idx % 2 == 0 else c2
        pills = "".join(f"<span class='tag-pill'>{item}</span>" for item in items)
        with target_col:
            st.markdown(
                f"""
                <div class="academic-card" style="border-left-color: {border_col};">
                    <strong>{domain}</strong><br>
                    <div style="margin-top: 0.35rem;">{pills}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("---")
    st.subheader("Certifications, Specializations & Workshops")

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
