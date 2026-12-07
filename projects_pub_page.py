import streamlit as st
import pandas as pd
import plotly.express as px


def projects_pub_page():
    st.title("Research & Publications")
    st.markdown(
        "<p class='section-subtitle'>Peer-reviewed publications, doctoral and graduate research studies, and selected technical prototypes.</p>",
        unsafe_allow_html=True,
    )

    # Quantitative Research Architecture Map (replaces unweighted word cloud)
    st.subheader("Research Pillars & Methodology Map")
    research_map = pd.DataFrame(
        [
            {"Pillar": "3D Vision & Uncertainty", "Method": "Evidential Feature Gating (Dirichlet Logic)", "Focus": "Robust 3D Occupancy", "Weight": 1},
            {"Pillar": "3D Vision & Uncertainty", "Method": "2D Prior Vulnerability Analysis", "Focus": "OOD Weather & Blur", "Weight": 1},
            {"Pillar": "3D Vision & Uncertainty", "Method": "Epistemic Uncertainty Quantification", "Focus": "Autonomous Perception", "Weight": 1},
            {"Pillar": "Sensor & Temporal Analytics", "Method": "Multi-Resolution Ensemble Fusion", "Focus": "BLE Indoor Localization", "Weight": 1},
            {"Pillar": "Sensor & Temporal Analytics", "Method": "Fold-Local Pattern Augmentation", "Focus": "Class Imbalance & Shift", "Weight": 1},
            {"Pillar": "Applied Statistics", "Method": "VIF, PCA, Ridge & Lasso Regularization", "Focus": "Collinearity Control", "Weight": 1},
            {"Pillar": "Applied Statistics", "Method": "WLS, K-Means, DBSCAN & GMM", "Focus": "Socio-Economic Clustering", "Weight": 1},
            {"Pillar": "Classical Computer Vision", "Method": "Canny Edge & Morphological Calibration", "Focus": "Urban Road Measurement", "Weight": 1},
            {"Pillar": "Classical Computer Vision", "Method": "Naive Bayes Threshold Classification", "Focus": "Urban Aesthetics Analysis", "Weight": 1},
        ]
    )

    fig_sunburst = px.sunburst(
        research_map,
        path=["Pillar", "Method", "Focus"],
        values="Weight",
        color="Pillar",
        color_discrete_map={
            "3D Vision & Uncertainty": "#4F6D44",
            "Sensor & Temporal Analytics": "#2A7B7B",
            "Applied Statistics": "#C28538",
            "Classical Computer Vision": "#64748B",
        },
    )
    fig_sunburst.update_traces(
        textinfo="label",
        hovertemplate="<b>%{label}</b><br>Parent: %{parent}<extra></extra>",
    )
    fig_sunburst.update_layout(
        margin=dict(t=15, l=10, r=10, b=15),
        height=470,
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Georgia, serif", size=12),
    )
    st.plotly_chart(fig_sunburst, use_container_width=True)

    # Publications Section (strictly matching latest CV accepted/published works)
    st.markdown("---")
    st.subheader("Publications")

    publications = [
        {
            "year": "2026",
            "venue": "Journal of Physics: Conference Series (Accepted)",
            "citation": (
                "Chowdhury, U. R., Roy, M., Kamal, M. A. S., & Yamada, K. (2026). "
                "<em>Multi-Resolution BLE Indoor Localization for Nursing Care under Signal Loss, "
                "Class Imbalance, and Temporal Shift</em>. In <em>Journal of Physics: Conference Series</em> (Accepted)."
            ),
            "note": "Associated with the ISAS 2026 Challenge (Champion).",
            "link": None,
        },
        {
            "year": "2026",
            "venue": "IEEE EAEEIE 2026 & WiML Symposium @ ICML 2026 (Accepted)",
            "citation": (
                "Chowdhury, U. R., Roy, M., Bakibillah, A. S. M., Kamal, M. A. S., & Yamada, K. (2026). "
                "<em>Spatio-Temporal Paradox of 2D Priors: Evidential Feature Gating for Robust 3D Occupancy Prediction</em>. "
                "In <em>IEEE EAEEIE 2026 &amp; WiML Symposium @ ICML 2026</em> (Accepted)."
            ),
            "note": "Vision-centric 3D semantic occupancy prediction under adverse weather and motion degradation.",
            "link": None,
        },
        {
            "year": "2022",
            "venue": "Taylor & Francis (Book Chapter)",
            "citation": (
                "Chowdhury, U. R., Roy, M., Hasanuzzaman, M., Mahmud, S., &amp; Ferdous, M. F. (2022). "
                "<em>Computer Vision-based Street-width Measurement for Urban Aesthetics Identification</em>. "
                "In <em>Vehicular Ad Hoc Networks</em>. Taylor &amp; Francis."
            ),
            "note": "Peer-reviewed book chapter based on B.Sc. research conducted at Daffodil International University.",
            "link": "https://www.taylorfrancis.com/chapters/edit/10.1201/9781003156789-5/computer-vision-based-street-width-measurement-urban-aesthetics-identification-umme-rubaiyat-chowdhury-manoj-roy-md-hasanuzzaman-shakik-mahmud-mohammad-farhan-ferdous",
        },
    ]

    for pub in publications:
        link_html = (
            f"<br><a href='{pub['link']}' target='_blank'>View Publisher Record &rarr;</a>"
            if pub["link"]
            else ""
        )
        st.markdown(
            f"""
            <div class="academic-card">
                <div style="font-size: 0.85rem; color: #4F6D44; font-weight: bold; margin-bottom: 0.25rem;">
                    {pub['year']} &middot; {pub['venue']}
                </div>
                <div>{pub['citation']}</div>
                <div style="font-size: 0.9rem; color: #64748B; margin-top: 0.35rem;">{pub['note']}{link_html}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Research Experience Section
    st.markdown("---")
    st.subheader("Research Experience")

    r_col1, r_col2 = st.columns(2, gap="medium")

    with r_col1:
        st.markdown(
            """
            <div class="academic-card-teal">
                <strong>Multi-Resolution BLE Indoor Localization for Nursing Care under Signal Loss, Class Imbalance, and Temporal Shift</strong><br>
                <em>Accepted at Journal of Physics: Conference Series (ISAS 2026 Challenge) | 2026</em><br><br>
                Explored a multi-resolution framework using Random Forest and XGBoost to study BLE signal loss,
                class imbalance, and temporal shift in a care facility setting. Tested fold-local signal-pattern
                augmentation and probability fusion to support minority-class recovery and forward-protocol evaluation.
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="academic-card-teal">
                <strong>Identifying Economically Backward Countries in accordance with the Multi-Dimensional Poverty Index using Unsupervised Machine Learning</strong><br>
                <em>M.Sc. Thesis, Dept. of Statistics and Data Science, Jahangirnagar University | Jun 2022 – Dec 2022</em><br><br>
                Studied socio-economic and health indicators alongside the Multidimensional Poverty Index (MPI)
                to examine regional disparities. Used VIF and condition number checks to address collinearity,
                explored PCA along with Ridge and Lasso regularization, applied Weighted Least Squares (WLS)
                where heteroscedasticity appeared, and compared K-Means, DBSCAN, and GMM to note recurring country groupings.
            </div>
            """,
            unsafe_allow_html=True,
        )

    with r_col2:
        st.markdown(
            """
            <div class="academic-card-teal">
                <strong>Spatio-Temporal Paradox of 2D Priors: Evidential Feature Gating for Robust 3D Occupancy Prediction</strong><br>
                <em>Accepted at IEEE EAEEIE 2026 &amp; WiML Symposium @ ICML 2026 | 2026</em><br><br>
                Studied structural limitations of 2D convolutional backbones in vision-centric 3D semantic occupancy
                prediction under challenging conditions such as motion blur and snow. Contributed to an Evidential
                Feature Gate (EFG) based on Dirichlet subjective logic to help quantify epistemic uncertainty and
                attenuate corrupted spatial features while keeping clean-weather performance steady.
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.video("https://www.youtube.com/watch?v=Ds8k-aPHVKk")
        st.markdown(
            """
            <div class="academic-card-teal">
                <strong>Computer Vision-based Street-width Measurement for Urban Aesthetics Identification</strong><br>
                <em>B.Sc. Thesis, Dept. of CSE, Daffodil International University | Nov 2017 – Jul 2018</em><br><br>
                Used OpenCV image processing steps, including grayscale conversion, Canny edge detection, and
                morphological operations, to estimate road widths from 2D images of streets in Dhaka. Mapped pixel
                distances using a reference object and examined simple threshold-based road categories with Naive Bayes.
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Selected Technical Projects
    st.markdown("---")
    st.subheader("Selected Projects")

    p_col1, p_col2 = st.columns(2, gap="medium")

    with p_col1:
        st.video("https://www.youtube.com/watch?v=Cqcx3R3xZxs")
        st.markdown(
            """
            <div class="academic-card">
                <strong>JustTune.AI | AI-Driven Music Generation, Spectrogram Analysis, and MIDI Conversion</strong><br>
                <em>Oct 2023 | Tools: MusicGen, librosa, aubio, mido, Python</em><br><br>
                Built a prototype workflow using MusicGen to generate audio from text prompts while adjusting
                sampling temperature and CFG values. Examined spectrograms via librosa STFT and used aubio and
                mido to estimate pitch and export MIDI files.
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="academic-card">
                <strong>Sonar Bangla | Krishok Bondhu</strong><br>
                <em>Apr 2016 | 2nd Runner-Up, National Hackathon | Tools: Java, Retrofit, TensorFlow, OpenCV, SQLite</em><br><br>
                Collaborated on an Android prototype aimed at supporting farmers with agricultural information,
                survey forms, and voice prompts. Worked on a TensorFlow and OpenCV plant-leaf image classifier and
                helped prepare survey questionnaires.
            </div>
            """,
            unsafe_allow_html=True,
        )

    with p_col2:
        st.video("https://www.youtube.com/watch?v=OCxz-BOBHQ8")
        st.markdown(
            """
            <div class="academic-card">
                <strong>Arannya Bengali Web Browser</strong><br>
                <em>Aug 2017 – Feb 2018 | DIU Innovation Award, Daffodil ICT Carnival</em><br>
                <em>Tools: VB.NET, Chromium Browser Engine, Microsoft SAPI, CMUSphinx</em><br><br>
                Developed a prototype Bengali voice-enabled browser in VB.NET, replacing the initial WebBrowser
                control with the Chromium engine for modern web rendering. Experimented with Microsoft SAPI and
                CMUSphinx acoustic modeling to recognize spoken Bengali commands.
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="academic-card">
                <strong>Open-Source Repositories</strong><br>
                Additional coursework, experiments, and code prototypes are available on GitHub:<br>
                <a href="https://github.com/ummerubaiyat" target="_blank">https://github.com/ummerubaiyat</a>
            </div>
            """,
            unsafe_allow_html=True,
        )


if __name__ == "__main__":
    projects_pub_page()
