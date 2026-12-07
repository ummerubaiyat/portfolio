import streamlit as st


def render_research_evolution():
    """Calm 3-stage visual pathway showing how B.Sc., M.Sc., and Ph.D. research connect."""
    st.subheader("Research Evolution")
    st.markdown(
        "<p class='section-subtitle'>How foundational computer vision and statistical modeling converge into current doctoral research.</p>",
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        st.markdown(
            """
            <div class="stage-box" style="border-top: 4px solid var(--accent-slate);">
                <div class="stage-badge" style="color: var(--accent-slate);">Stage 01 &middot; 2017 – 2018 (B.Sc.)</div>
                <div class="stage-title">2D Computer Vision Foundations</div>
                <div style="font-size: 0.92rem; margin-bottom: 0.6rem;">
                    Geometric measurement from street imagery using OpenCV edge detection, morphological filtering,
                    and reference-object calibration.
                </div>
                <div class="muted-meta"><em>Output:</em> Taylor &amp; Francis Book Chapter (2022)</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="stage-box" style="border-top: 4px solid var(--accent-teal);">
                <div class="stage-badge" style="color: var(--accent-teal);">Stage 02 &middot; 2022 (M.Sc.)</div>
                <div class="stage-title">Applied Statistics &amp; Unsupervised ML</div>
                <div style="font-size: 0.92rem; margin-bottom: 0.6rem;">
                    Collinearity diagnostics (VIF, PCA), regularized regression, Weighted Least Squares, and
                    multi-method clustering (K-Means, DBSCAN, GMM) on socio-economic data.
                </div>
                <div class="muted-meta"><em>Output:</em> M.Sc. Thesis, Jahangirnagar University</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
            <div class="stage-box" style="border-top: 4px solid var(--accent-olive);">
                <div class="stage-badge" style="color: var(--accent-olive);">Stage 03 &middot; 2025 – Present (Ph.D.)</div>
                <div class="stage-title">Resilient 3D Perception &amp; Uncertainty</div>
                <div style="font-size: 0.92rem; margin-bottom: 0.6rem;">
                    Evidential Feature Gating for robust 3D semantic occupancy under adverse conditions, alongside
                    multi-resolution sensor localization under signal loss and temporal shift.
                </div>
                <div class="muted-meta"><em>Outputs:</em> IEEE EAEEIE, WiML @ ICML &amp; JPCS (2026)</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def projects_pub_page():
    st.title("Research & Publications")
    st.markdown(
        "<p class='section-subtitle'>Peer-reviewed publications, doctoral and graduate research, and selected engineering prototypes.</p>",
        unsafe_allow_html=True,
    )

    render_research_evolution()

    st.markdown("---")
    st.subheader("Publications")

    publications = [
        {
            "year": "2026",
            "venue": "Journal of Physics: Conference Series (Accepted)",
            "citation": (
                "Chowdhury, U. R., Roy, M., Kamal, M. A. S., &amp; Yamada, K. (2026). "
                "<em>Multi-Resolution BLE Indoor Localization for Nursing Care under Signal Loss, "
                "Class Imbalance, and Temporal Shift</em>. In <em>Journal of Physics: Conference Series</em> (Accepted)."
            ),
            "note": "ISAS 2026 Challenge study (Champion).",
            "link": None,
        },
        {
            "year": "2026",
            "venue": "IEEE EAEEIE 2026 & WiML Symposium @ ICML 2026 (Accepted)",
            "citation": (
                "Chowdhury, U. R., Roy, M., Bakibillah, A. S. M., Kamal, M. A. S., &amp; Yamada, K. (2026). "
                "<em>Spatio-Temporal Paradox of 2D Priors: Evidential Feature Gating for Robust 3D Occupancy Prediction</em>. "
                "In <em>IEEE EAEEIE 2026 &amp; WiML Symposium @ ICML 2026</em> (Accepted)."
            ),
            "note": "Vision-centric 3D semantic occupancy prediction under weather and motion degradation.",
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
            "note": "Peer-reviewed book chapter based on B.Sc. research.",
            "link": "https://www.taylorfrancis.com/chapters/edit/10.1201/9781003156789-5/computer-vision-based-street-width-measurement-urban-aesthetics-identification-umme-rubaiyat-chowdhury-manoj-roy-md-hasanuzzaman-shakik-mahmud-mohammad-farhan-ferdous",
        },
    ]

    for idx, pub in enumerate(publications, start=1):
        link_html = (
            f" &middot; <a href='{pub['link']}' target='_blank'>Publisher Link &rarr;</a>"
            if pub["link"]
            else ""
        )
        st.markdown(
            f"""
            <div class="academic-card">
                <div style="font-size: 0.84rem; color: var(--accent-olive); font-weight: bold; margin-bottom: 0.2rem;">
                    [{idx}] {pub['year']} &middot; {pub['venue']}
                </div>
                <div>{pub['citation']}</div>
                <div class="muted-meta" style="margin-top: 0.3rem;">{pub['note']}{link_html}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")
    tab_res, tab_proj = st.tabs(["Research Experience", "Selected Projects & Demos"])

    with tab_res:
        r1, r2 = st.columns(2, gap="medium")
        with r1:
            st.markdown(
                """
                <div class="academic-card-teal">
                    <strong>Multi-Resolution BLE Indoor Localization for Nursing Care under Signal Loss, Class Imbalance, and Temporal Shift</strong><br>
                    <span class="muted-meta"><em>Accepted at Journal of Physics: Conference Series (ISAS 2026 Challenge) | 2026</em></span><br><br>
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
                    <span class="muted-meta"><em>M.Sc. Thesis, Dept. of Statistics and Data Science, Jahangirnagar University | Jun – Dec 2022</em></span><br><br>
                    Studied socio-economic and health indicators alongside the Multidimensional Poverty Index (MPI)
                    to examine regional disparities. Used VIF and condition number checks to address collinearity,
                    explored PCA along with Ridge and Lasso regularization, applied Weighted Least Squares (WLS)
                    where heteroscedasticity appeared, and compared K-Means, DBSCAN, and GMM to note recurring country groupings.
                </div>
                """,
                unsafe_allow_html=True,
            )

        with r2:
            st.markdown(
                """
                <div class="academic-card-teal">
                    <strong>Spatio-Temporal Paradox of 2D Priors: Evidential Feature Gating for Robust 3D Occupancy Prediction</strong><br>
                    <span class="muted-meta"><em>Accepted at IEEE EAEEIE 2026 &amp; WiML Symposium @ ICML 2026 | 2026</em></span><br><br>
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
                    <span class="muted-meta"><em>B.Sc. Thesis, Dept. of CSE, Daffodil International University | Nov 2017 – Jul 2018</em></span><br><br>
                    Used OpenCV image processing steps, including grayscale conversion, Canny edge detection, and
                    morphological operations, to estimate road widths from 2D images of streets in Dhaka. Mapped pixel
                    distances using a reference object and examined simple threshold-based road categories with Naive Bayes.
                </div>
                """,
                unsafe_allow_html=True,
            )

    with tab_proj:
        p1, p2 = st.columns(2, gap="medium")
        with p1:
            st.video("https://www.youtube.com/watch?v=Cqcx3R3xZxs")
            st.markdown(
                """
                <div class="academic-card">
                    <strong>JustTune.AI | AI-Driven Music Generation, Spectrogram Analysis, and MIDI Conversion</strong><br>
                    <span class="muted-meta"><em>Oct 2023 | Tools: MusicGen, librosa, aubio, mido, Python</em></span><br><br>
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
                    <span class="muted-meta"><em>Apr 2016 | 2nd Runner-Up, National Hackathon | Tools: Java, Retrofit, TensorFlow, OpenCV, SQLite</em></span><br><br>
                    Collaborated on an Android prototype aimed at supporting farmers with agricultural information,
                    survey forms, and voice prompts. Worked on a TensorFlow and OpenCV plant-leaf image classifier and
                    helped prepare survey questionnaires.
                </div>
                """,
                unsafe_allow_html=True,
            )

        with p2:
            st.video("https://www.youtube.com/watch?v=OCxz-BOBHQ8")
            st.markdown(
                """
                <div class="academic-card">
                    <strong>Arannya Bengali Web Browser</strong><br>
                    <span class="muted-meta"><em>Aug 2017 – Feb 2018 | DIU Innovation Award, Daffodil ICT Carnival</em><br>
                    <em>Tools: VB.NET, Chromium Browser Engine, Microsoft SAPI, CMUSphinx</em></span><br><br>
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
                    <strong>Code &amp; Public Repositories</strong><br>
                    Additional prototypes and coursework are available on GitHub:<br>
                    <a href="https://github.com/ummerubaiyat" target="_blank">https://github.com/ummerubaiyat</a>
                </div>
                """,
                unsafe_allow_html=True,
            )


if __name__ == "__main__":
    projects_pub_page()
