import streamlit as st
import pandas as pd
import plotly.graph_objects as go


def plot_gpa_lollipop():
    """Theme-native calibrated horizontal lollipop chart on a true 0.00 to 4.00 scale."""
    degrees = ["B.Sc. in CSE<br>(DIU, 2018)", "M.Sc. Applied Stat.<br>& DS (JU, 2022)"]
    gpas = [3.62, 3.71]
    colors = ["#358F8F", "#5E8450"]

    fig = go.Figure()

    for deg, gpa in zip(degrees, gpas):
        fig.add_trace(
            go.Scatter(
                x=[0, gpa],
                y=[deg, deg],
                mode="lines",
                line=dict(color="rgba(128, 142, 155, 0.45)", width=3.5),
                showlegend=False,
                hoverinfo="skip",
            )
        )

    fig.add_trace(
        go.Scatter(
            x=gpas,
            y=degrees,
            mode="markers+text",
            marker=dict(
                size=16,
                color=colors,
                line=dict(color="rgba(148, 163, 184, 0.7)", width=1.2),
            ),
            text=[f"  <b>{g:.2f} / 4.00</b> ({g / 4.0 * 100:.1f}%)" for g in gpas],
            textposition="middle right",
            textfont=dict(family="Georgia, serif", size=12),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    fig.add_vline(
        x=4.0,
        line_dash="dot",
        line_color="rgba(128, 142, 155, 0.55)",
        annotation_text="Scale Max (4.00)",
        annotation_position="top left",
        annotation_font=dict(family="Georgia, serif", size=10.5),
    )

    fig.update_layout(
        title=dict(
            text="Completed Degrees: Calibrated GPA",
            font=dict(family="Georgia, serif", size=14.5),
            x=0,
        ),
        xaxis=dict(
            title="Cumulative GPA (4.00 Scale)",
            range=[0, 5.15],
            tickvals=[0, 1, 2, 3, 4],
            showgrid=True,
            gridcolor="rgba(128, 142, 155, 0.18)",
            zeroline=False,
            tickfont=dict(family="Georgia, serif", size=11),
        ),
        yaxis=dict(
            title="",
            showgrid=False,
            tickfont=dict(family="Georgia, serif", size=11),
        ),
        height=275,
        margin=dict(t=45, l=10, r=15, b=40),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        dragmode=False,
    )
    return fig


def render_skill_architecture():
    """Layered visual architecture of verified technical tools (no arbitrary item counting)."""
    st.subheader("Technical Stack Architecture")
    st.markdown(
        "<p class='section-subtitle'>Organized by functional layer across statistical modeling, deep learning, data systems, and research environments.</p>",
        unsafe_allow_html=True,
    )

    tiers = [
        (
            "Modeling & Statistical Methods",
            "var(--accent-olive)",
            "tag-pill",
            ["Statistical Analysis", "Machine Learning", "Deep Learning", "Computer Vision", "Trend Analysis"],
        ),
        (
            "Scientific & Deep Learning Frameworks",
            "var(--accent-teal)",
            "tag-pill-teal",
            ["PyTorch", "OpenMMLab", "TensorFlow", "Keras", "OpenCV", "Pandas", "Matplotlib", "Seaborn"],
        ),
        (
            "Programming, Data Systems & Visualization",
            "var(--accent-amber)",
            "tag-pill-amber",
            ["Python", "SQL", "Java", "ETL", "Hadoop", "Tableau", "Huawei Cloud", "Excel"],
        ),
        (
            "Reproducible Research & Compute Environments",
            "var(--accent-slate)",
            "tag-pill-slate",
            ["LaTeX", "Docker", "Linux", "Shell Scripting"],
        ),
    ]

    for title, border_col, pill_cls, items in tiers:
        pills_html = "".join(f"<span class='{pill_cls}'>{item}</span>" for item in items)
        st.markdown(
            f"""
            <div class="stack-tier" style="border-left: 4px solid {border_col};">
                <div class="stack-tier-header">{title}</div>
                <div>{pills_html}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def education_skill_page():
    st.title("Education & Skills")
    st.markdown(
        "<p class='section-subtitle'>Academic credentials, calibrated degree metrics, technical stack architecture, and verified coursework.</p>",
        unsafe_allow_html=True,
    )

    # Side-by-side: Degree Progression (left) + Calibrated GPA Chart (right)
    col_deg, col_gpa = st.columns([1.15, 1.0], gap="large")

    with col_deg:
        st.subheader("Academic Progression")
        st.markdown(
            """
            <div class="academic-card">
                <strong>Ph.D. in Intelligent Systems and Control</strong><br>
                Gunma University, Japan &middot; <span class="muted-meta">Oct 2025 – Present (Expected Sep 2028)</span><br>
                <em>MEXT (Monbukagakusho) Scholarship Recipient, Government of Japan</em>
            </div>
            <div class="academic-card-teal">
                <strong>M.Sc. in Applied Statistics and Data Science</strong><br>
                Jahangirnagar University &middot; <span class="muted-meta">2021 – 2022 &middot; CGPA 3.71 / 4.00</span>
            </div>
            <div class="academic-card-teal" style="border-left-color: var(--accent-slate);">
                <strong>B.Sc. in Computer Science and Engineering</strong><br>
                Daffodil International University &middot; <span class="muted-meta">2014 – 2018 &middot; CGPA 3.62 / 4.00</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_gpa:
        st.markdown("<div style='height: 0.45rem;'></div>", unsafe_allow_html=True)
        st.plotly_chart(
            plot_gpa_lollipop(),
            use_container_width=True,
            theme="streamlit",
            config={"displayModeBar": False, "scrollZoom": False},
        )

    st.markdown("---")
    render_skill_architecture()

    st.markdown("---")
    st.subheader("Certifications, Specializations & Workshops")

    # Clean chronological learning progression (replaces counting bar chart)
    p1, p2, p3 = st.columns(3, gap="medium")
    with p1:
        st.markdown(
            """
            <div class="stage-box" style="border-top: 3px solid var(--accent-teal);">
                <div class="stage-badge" style="color: var(--accent-teal);">2020 &middot; Core Foundations</div>
                <div class="stage-title">Data Science, ML &amp; Big Data</div>
                <div style="font-size: 0.9rem;">
                    University specializations across Statistics, Data Mining, Deep Learning, TensorFlow,
                    Python Automation, and SQL Big Data (Johns Hopkins, Michigan, Illinois, Washington,
                    Wesleyan, DeepLearning.AI, Cloudera, Google).
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with p2:
        st.markdown(
            """
            <div class="stage-box" style="border-top: 3px solid var(--accent-amber);">
                <div class="stage-badge" style="color: var(--accent-amber);">2021 – 2023 &middot; Applied Training</div>
                <div class="stage-title">Summer Schools &amp; Labs</div>
                <div style="font-size: 0.9rem;">
                    Hertie School Data Science Summer School, SDG AI Lab Mentorship, and
                    OdinSchool Certified Data Science Professional program.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with p3:
        st.markdown(
            """
            <div class="stage-box" style="border-top: 3px solid var(--accent-olive);">
                <div class="stage-badge" style="color: var(--accent-olive);">2024 &middot; Emerging Tech &amp; Language</div>
                <div class="stage-title">Quantum, Cloud &amp; IELTS</div>
                <div style="font-size: 0.9rem;">
                    QWorld QBronze Quantum Computing with Qiskit, Huawei Certified Specialist Associate
                    (Presales-IP Network), and IELTS Academic (Overall 6.5).
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height: 0.85rem;'></div>", unsafe_allow_html=True)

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
        "Filter verified credentials by domain",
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
