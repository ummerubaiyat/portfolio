import streamlit as st
import numpy as np
import matplotlib.pyplot as plt


def plot_research_methodology_matrix():
    """Zero-hover academic matrix mapping each research study to its core methodologies."""
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["DejaVu Serif", "Georgia", "Times New Roman"]

    studies = [
        "Evidential Feature Gating for\n3D Occupancy Prediction (2026)",
        "Multi-Resolution BLE Indoor\nLocalization in Care Facilities (2026)",
        "Unsupervised ML & MPI Poverty\nClassification (M.Sc. Thesis, 2022)",
        "CV Street-Width Measurement\nfor Urban Aesthetics (2018 / 2022)",
    ]

    methods = [
        "Deep Learning &\n3D Vision",
        "Uncertainty &\nStatistical Modeling",
        "Ensembles &\nClassical ML",
        "Image / Signal\nProcessing",
        "OOD & Shift\nRobustness",
    ]

    venues = [
        "IEEE EAEEIE &\nWiML @ ICML",
        "JPCS (Accepted) &\nISAS Champion",
        "M.Sc. Thesis\n(Jahangirnagar Univ.)",
        "Taylor & Francis\nBook Chapter",
    ]

    # 2 = Primary Methodology, 1 = Supporting Component, 0 = Not Primary Scope
    matrix = np.array([
        [2, 2, 0, 1, 2],  # 3D Occupancy EFG
        [0, 1, 2, 2, 2],  # BLE Indoor Localization
        [0, 2, 2, 0, 1],  # MPI Unsupervised ML
        [0, 1, 1, 2, 0],  # Street-Width CV
    ])

    fig, ax = plt.subplots(figsize=(11.2, 4.1), dpi=200)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    n_rows, n_cols = matrix.shape

    # Alternating subtle row shading for clean horizontal reading
    for r in range(n_rows):
        if r % 2 == 0:
            ax.axhspan(r - 0.45, r + 0.45, color="#F8FAFC", zorder=0)

    for r in range(n_rows):
        for c in range(n_cols):
            val = matrix[r, c]
            if val == 2:
                ax.scatter(c, r, s=260, color="#4F6D44", edgecolors="#1E293B", linewidth=1.0, zorder=3)
            elif val == 1:
                ax.scatter(c, r, s=130, color="#93C5C5", edgecolors="#2A7B7B", linewidth=1.0, zorder=3)
            else:
                ax.scatter(c, r, s=22, color="#CBD5E1", zorder=2)

        # Direct venue badge column on the right
        ax.text(
            n_cols - 0.15,
            r,
            venues[r],
            va="center",
            ha="left",
            fontsize=8.3,
            color="#334155",
            style="italic",
        )

    ax.set_xticks(range(n_cols))
    ax.set_xticklabels(methods, fontsize=8.8, fontweight="bold", color="#1E293B")
    ax.xaxis.tick_top()

    ax.set_yticks(range(n_rows))
    ax.set_yticklabels(studies, fontsize=8.8, color="#1E293B")
    ax.invert_yaxis()

    ax.set_xlim(-0.55, n_cols + 1.25)
    ax.set_ylim(n_rows - 0.5, -0.55)
    ax.tick_params(axis="both", length=0, pad=8)

    # Column header for right-side venue labels
    ax.text(
        n_cols - 0.15,
        -0.68,
        "Venue / Output",
        va="bottom",
        ha="left",
        fontsize=8.8,
        fontweight="bold",
        color="#4F6D44",
    )

    for spine in ax.spines.values():
        spine.set_visible(False)

    # Clear inline legend at bottom
    handles = [
        plt.Line2D([0], [0], marker="o", color="w", label="Primary Methodology", markerfacecolor="#4F6D44", markeredgecolor="#1E293B", markersize=10),
        plt.Line2D([0], [0], marker="o", color="w", label="Supporting Component", markerfacecolor="#93C5C5", markeredgecolor="#2A7B7B", markersize=7.5),
    ]
    ax.legend(
        handles=handles,
        loc="upper left",
        bbox_to_anchor=(0.0, -0.02),
        ncol=2,
        frameon=False,
        fontsize=8.5,
    )

    ax.set_title(
        "Research Portfolio: Study-by-Methodology Matrix",
        loc="left",
        fontsize=11.5,
        fontweight="bold",
        color="#1E293B",
        pad=32,
    )

    plt.tight_layout()
    return fig


def projects_pub_page():
    st.title("Research & Publications")
    st.markdown(
        "<p class='section-subtitle'>Peer-reviewed publications, doctoral and graduate research, and selected engineering prototypes.</p>",
        unsafe_allow_html=True,
    )

    # Zero-hover academic methodology matrix
    fig_mat = plot_research_methodology_matrix()
    st.pyplot(fig_mat, use_container_width=True)
    plt.close(fig_mat)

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
                <div style="font-size: 0.84rem; color: #4F6D44; font-weight: bold; margin-bottom: 0.2rem;">
                    [{idx}] {pub['year']} &middot; {pub['venue']}
                </div>
                <div>{pub['citation']}</div>
                <div style="font-size: 0.88rem; color: #64748B; margin-top: 0.3rem;">{pub['note']}{link_html}</div>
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
                    <em>M.Sc. Thesis, Dept. of Statistics and Data Science, Jahangirnagar University | Jun – Dec 2022</em><br><br>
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

    with tab_proj:
        p1, p2 = st.columns(2, gap="medium")
        with p1:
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

        with p2:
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
                    <strong>Code &amp; Public Repositories</strong><br>
                    Explore additional prototypes and coursework on GitHub:<br>
                    <a href="https://github.com/ummerubaiyat" target="_blank">https://github.com/ummerubaiyat</a>
                </div>
                """,
                unsafe_allow_html=True,
            )


if __name__ == "__main__":
    projects_pub_page()
