import streamlit as st
from education_skill_page import education_skill_page
from exp_achievement_page import exp_achievement_page
from projects_pub_page import projects_pub_page
from social_act_page import social_act_page

st.set_page_config(
    page_title="Umme Rubaiyat Chowdhury | Academic Portfolio",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Shared academic styling aligned with CV palette (Olive Green, Slate Gray, Muted Teal)
st.markdown(
    """
    <style>
    :root {
        --accent-olive: #4F6D44;
        --accent-teal: #2A7B7B;
        --accent-amber: #C28538;
        --slate-muted: #64748B;
    }
    h1, h2, h3 {
        font-family: Georgia, "Times New Roman", serif;
        letter-spacing: -0.01em;
    }
    .academic-card {
        padding: 1.15rem 1.35rem;
        border-radius: 8px;
        border: 1px solid rgba(100, 116, 139, 0.25);
        border-left: 4px solid var(--accent-olive);
        background-color: var(--secondary-background-color);
        margin-bottom: 1rem;
        line-height: 1.65;
    }
    .academic-card-teal {
        padding: 1.15rem 1.35rem;
        border-radius: 8px;
        border: 1px solid rgba(100, 116, 139, 0.25);
        border-left: 4px solid var(--accent-teal);
        background-color: var(--secondary-background-color);
        margin-bottom: 1rem;
        line-height: 1.65;
    }
    .bio-text {
        font-size: 1.03rem;
        line-height: 1.75;
        text-align: left;
    }
    .meta-line {
        font-size: 0.96rem;
        margin: 0.28rem 0;
        line-height: 1.5;
    }
    .tag-pill {
        display: inline-block;
        padding: 0.2rem 0.6rem;
        margin: 0.15rem 0.25rem 0.15rem 0;
        border-radius: 999px;
        font-size: 0.82rem;
        background-color: rgba(79, 109, 68, 0.12);
        border: 1px solid rgba(79, 109, 68, 0.35);
    }
    .section-subtitle {
        color: var(--slate-muted);
        font-size: 0.95rem;
        margin-top: -0.5rem;
        margin-bottom: 1.25rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def home_page():
    col_info, col_photo = st.columns([2.6, 1.0], gap="large")

    with col_info:
        st.title("Umme Rubaiyat Chowdhury")
        st.markdown(
            """
            <div class="meta-line"><strong>Ph.D. Student in Intelligent Systems and Control</strong>, Gunma University, Japan</div>
            <div class="meta-line"><em>MEXT (Monbukagakusho) Scholarship Recipient, Government of Japan</em></div>
            <div class="meta-line">📍 Kiryu, Gunma, Japan</div>
            <div class="meta-line">
                ✉️ <a href="mailto:t252b606@gunma-u.ac.jp">t252b606@gunma-u.ac.jp</a> &nbsp;|&nbsp;
                <a href="mailto:ummerubaiyat.ju@gmail.com">ummerubaiyat.ju@gmail.com</a>
            </div>
            <div class="meta-line">
                💻 <a href="https://github.com/ummerubaiyat" target="_blank">github.com/ummerubaiyat</a>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<div style='height: 0.6rem;'></div>", unsafe_allow_html=True)
        st.markdown(
            """
            <div class="academic-card">
                <p class="bio-text" style="margin-bottom: 0;">
                I am a doctoral student in Intelligent Systems and Control at Gunma University, supported by the
                Government of Japan MEXT Scholarship. My research focuses on vision-centric 3D semantic occupancy
                prediction, statistical uncertainty quantification, and resilient machine learning under challenging
                real-world conditions. With academic training in Applied Statistics, Data Science, and Computer Science,
                alongside prior industry experience in data analytics and software development, I enjoy studying careful,
                interpretable methods that help bridge statistical rigor and practical intelligent systems.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_photo:
        st.markdown(
            """
            <div style="display: flex; justify-content: center; padding-top: 1.2rem;">
                <img src="https://i.imgur.com/4Wv0P4y.jpg"
                     alt="Umme Rubaiyat Chowdhury"
                     style="width: 215px; height: 215px; object-fit: cover; border-radius: 50%;
                            border: 3px solid #4F6D44; box-shadow: 0 4px 14px rgba(0,0,0,0.08);" />
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")
    st.subheader("At a Glance")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Current Degree", "Ph.D. (Ongoing)", "Gunma University, Japan")
    m2.metric("Peer-Reviewed Papers", "3 Accepted / Published", "IEEE, WiML @ ICML, JPCS, T&F")
    m3.metric("Industry Experience", "4+ Years", "ZTE, Huawei, Radisson, Monos")
    m4.metric("Recent Recognition", "Champion (¥100k)", "ISAS 2026 Challenge")

    st.markdown("---")
    st.subheader("Core Research Focus")
    st.markdown(
        """
        <div>
            <span class="tag-pill">3D Semantic Occupancy Prediction</span>
            <span class="tag-pill">Evidential Deep Learning</span>
            <span class="tag-pill">Epistemic Uncertainty Quantification</span>
            <span class="tag-pill">Robust Computer Vision</span>
            <span class="tag-pill">Applied Statistics &amp; Inference</span>
            <span class="tag-pill">Multi-Resolution Sensor Modeling</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.subheader("Selected Highlights")
    highlights = [
        ("https://i.imgur.com/IDPZTKe.jpeg", "Guest Speaker, Microsoft Global AI Bootcamp"),
        ("https://i.imgur.com/lz4VJzH.jpeg", "Developer Community & Technical Recognition"),
        ("https://i.imgur.com/r2Gy9W0.jpeg", "Academic & Campus Leadership, DIU"),
        ("https://i.imgur.com/j2FSdJx.jpeg", "Community & Research Milestones"),
    ]
    cols = st.columns(4)
    for col, (url, caption) in zip(cols, highlights):
        with col:
            st.image(url, caption=caption, use_container_width=True)


# Sidebar navigation
with st.sidebar:
    st.markdown("### Navigation")
    page = st.radio(
        "Select a section",
        [
            "Home",
            "Research & Publications",
            "Education & Skills",
            "Experience & Honors",
            "Outreach & Activities",
        ],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown(
        """
        <div style="font-size: 0.85rem; color: #64748B; line-height: 1.6;">
            <strong>Umme Rubaiyat Chowdhury</strong><br>
            Ph.D. Student, Gunma University<br>
            Kiryu, Gunma, Japan<br><br>
            <a href="mailto:t252b606@gunma-u.ac.jp">University Email</a> &middot;
            <a href="mailto:ummerubaiyat.ju@gmail.com">Personal Email</a><br>
            <a href="https://github.com/ummerubaiyat" target="_blank">GitHub Profile</a>
        </div>
        """,
        unsafe_allow_html=True,
    )


if page == "Home":
    home_page()
elif page == "Research & Publications":
    projects_pub_page()
elif page == "Education & Skills":
    education_skill_page()
elif page == "Experience & Honors":
    exp_achievement_page()
else:
    social_act_page()
