import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px


def education_skill_page():
    st.title("Education & Skills")
    st.markdown(
        "<p class='section-subtitle'>Academic credentials, verified technical stack, and selected specializations.</p>",
        unsafe_allow_html=True,
    )

    # --- Section 1: Education ---
    st.subheader("Educational Background")

    st.markdown(
        """
        <div class="academic-card">
            <strong>Ph.D. in Intelligent Systems and Control</strong>, Gunma University, Japan
            <span style="float: right; color: #4F6D44; font-weight: bold;">Oct 2025 – Present (Expected Sep 2028)</span><br>
            <em>MEXT (Monbukagakusho) Scholarship Recipient, Government of Japan</em>
        </div>
        """,
        unsafe_allow_html=True,
    )

    df_education = pd.DataFrame(
        {
            "Degree": [
                "B.Sc. in Computer Science & Engineering\n(Daffodil International University, 2014–2018)",
                "M.Sc. in Applied Statistics & Data Science\n(Jahangirnagar University, 2021–2022)",
            ],
            "ShortLabel": [
                "B.Sc. in CSE (DIU, 2018)",
                "M.Sc. in Applied Statistics & DS (JU, 2022)",
            ],
            "CGPA": [3.62, 3.71],
            "Percentage": [3.62 / 4.0 * 100, 3.71 / 4.0 * 100],
            "Period": ["2014 – 2018", "2021 – 2022"],
        }
    )

    # Statistically calibrated horizontal lollipop chart against a true 0-4.00 scale
    fig_edu = go.Figure()

    for _, row in df_education.iterrows():
        fig_edu.add_trace(
            go.Scatter(
                x=[0, row["CGPA"]],
                y=[row["ShortLabel"], row["ShortLabel"]],
                mode="lines",
                line=dict(color="#94A3B8", width=3),
                showlegend=False,
                hoverinfo="skip",
            )
        )

    fig_edu.add_trace(
        go.Scatter(
            x=df_education["CGPA"],
            y=df_education["ShortLabel"],
            mode="markers+text",
            marker=dict(size=18, color=["#2A7B7B", "#4F6D44"], line=dict(color="#1E293B", width=1.2)),
            text=[f"  {c:.2f} / 4.00 ({p:.1f}%)" for c, p in zip(df_education["CGPA"], df_education["Percentage"])],
            textposition="middle right",
            textfont=dict(size=12, family="Georgia, serif"),
            hovertemplate=(
                "<b>%{y}</b><br>"
                "CGPA: %{x:.2f} / 4.00<extra></extra>"
            ),
            showlegend=False,
        )
    )

    fig_edu.add_vline(
        x=4.0,
        line_dash="dot",
        line_color="#94A3B8",
        annotation_text="Scale Max (4.00)",
        annotation_position="top left",
    )

    fig_edu.update_layout(
        title=dict(text="Completed Degrees: Cumulative GPA (4.00 Scale)", font=dict(family="Georgia, serif", size=15)),
        xaxis=dict(title="CGPA (out of 4.00)", range=[0, 4.65], dtick=0.5, gridcolor="rgba(148,163,184,0.2)"),
        yaxis=dict(title="", automargin=True),
        height=270,
        margin=dict(t=45, l=10, r=20, b=40),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig_edu, use_container_width=True)

    # --- Section 2: Technical Skills (Factual CV-Derived Coverage) ---
    st.markdown("---")
    st.subheader("Technical Skills")

    skill_groups = [
        (
            "Applied Statistics & Machine Learning",
            ["Statistical Analysis", "Deep Learning", "Machine Learning", "Computer Vision", "Trend Analysis"],
            "#4F6D44",
        ),
        (
            "Libraries & Frameworks",
            ["PyTorch", "OpenMMLab", "TensorFlow", "Keras", "OpenCV", "Pandas", "Matplotlib", "Seaborn"],
            "#2A7B7B",
        ),
        (
            "Data, Visualization & Cloud",
            ["ETL", "Hadoop", "Tableau", "Huawei Cloud", "Excel"],
            "#C28538",
        ),
        (
            "Research Tools & Environments",
            ["LaTeX", "Docker", "Linux", "Shell Scripting"],
            "#475569",
        ),
        (
            "Programming Languages",
            ["Python", "SQL", "Java"],
            "#64748B",
        ),
    ]

    df_skills = pd.DataFrame(
        [
            {
                "Domain": domain,
                "Count": len(items),
                "Tools": ", ".join(items),
                "Color": color,
            }
            for domain, items, color in skill_groups
        ]
    ).sort_values("Count", ascending=True)

    fig_skills = go.Figure(
        go.Bar(
            x=df_skills["Count"],
            y=df_skills["Domain"],
            orientation="h",
            marker_color=df_skills["Color"],
            text=[f" {c} core competencies" for c in df_skills["Count"]],
            textposition="outside",
            customdata=df_skills["Tools"],
            hovertemplate="<b>%{y}</b><br>Stack: %{customdata}<extra></extra>",
        )
    )
    fig_skills.update_layout(
        title=dict(
            text="Skill Breadth by Technical Domain (Verified CV Stack)",
            font=dict(family="Georgia, serif", size=15),
        ),
        xaxis=dict(
            title="Number of Listed Tools & Competencies",
            range=[0, max(df_skills["Count"]) + 3],
            dtick=2,
            gridcolor="rgba(148,163,184,0.2)",
        ),
        yaxis=dict(title="", automargin=True),
        height=310,
        margin=dict(t=45, l=10, r=20, b=40),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig_skills, use_container_width=True)

    for domain, items, _ in skill_groups:
        pills = "".join(f"<span class='tag-pill'>{item}</span>" for item in items)
        st.markdown(f"**{domain}:** {pills}", unsafe_allow_html=True)

    # --- Section 3: Certifications, Specializations & Workshops ---
    st.markdown("---")
    st.subheader("Certifications, Specializations & Training")

    courses = [
        ("Language & Industry", "IELTS Academic (Overall 6.5: R-6.0, W-6.0, L-6.5, S-6.5)", "British Council / IDP", "2024", ""),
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
    df_courses["Label"] = df_courses["Title"] + "<br>" + df_courses["Provider"] + " (" + df_courses["Year"] + ")"

    fig_tree = px.treemap(
        df_courses,
        path=["Category", "Label"],
        values=[1] * len(df_courses),
        color="Category",
        color_discrete_map={
            "Data Science & Statistics": "#4F6D44",
            "AI & Deep Learning": "#2A7B7B",
            "Big Data & Programming": "#64748B",
            "Training & Workshops": "#C28538",
            "Language & Industry": "#7C6F64",
        },
        custom_data=["Provider", "Year"],
    )
    fig_tree.update_traces(
        hovertemplate="<b>%{label}</b><br>Provider: %{customdata[0]}<br>Year: %{customdata[1]}<extra></extra>"
    )
    fig_tree.update_layout(
        height=540,
        margin=dict(t=20, l=5, r=5, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig_tree, use_container_width=True)

    with st.expander("View Complete Verification List & Credential Links"):
        st.dataframe(
            df_courses[["Category", "Title", "Provider", "Year", "Credential URL"]],
            use_container_width=True,
            hide_index=True,
            column_config={
                "Credential URL": st.column_config.LinkColumn("Verification Link", display_text="Verify")
            },
        )


if __name__ == "__main__":
    education_skill_page()
