import streamlit as st
import plotly.graph_objects as go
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

# Theme-adaptive CSS (automatically harmonizes with Streamlit Light & Dark modes)
st.markdown(
    """
    <style>
    :root {
        --accent-olive: #5E8450;
        --accent-teal: #358F8F;
        --accent-amber: #CC8B3C;
        --accent-slate: #7B8FA1;
        --border-subtle: rgba(128, 142, 155, 0.28);
        --tint-olive: rgba(94, 132, 80, 0.12);
        --tint-teal: rgba(53, 143, 143, 0.12);
        --tint-amber: rgba(204, 139, 60, 0.12);
        --tint-slate: rgba(123, 143, 161, 0.12);
    }
    h1, h2, h3 {
        font-family: Georgia, "Times New Roman", serif;
        letter-spacing: -0.01em;
    }
    .academic-card {
        padding: 1.1rem 1.35rem;
        border-radius: 8px;
        border: 1px solid var(--border-subtle);
        border-left: 4px solid var(--accent-olive);
        background-color: var(--secondary-background-color);
        margin-bottom: 0.9rem;
        line-height: 1.65;
    }
    .academic-card-teal {
        padding: 1.1rem 1.35rem;
        border-radius: 8px;
        border: 1px solid var(--border-subtle);
        border-left: 4px solid var(--accent-teal);
        background-color: var(--secondary-background-color);
        margin-bottom: 0.9rem;
        line-height: 1.65;
    }
    .academic-card-amber {
        padding: 1.1rem 1.35rem;
        border-radius: 8px;
        border: 1px solid var(--border-subtle);
        border-left: 4px solid var(--accent-amber);
        background-color: var(--secondary-background-color);
        margin-bottom: 0.9rem;
        line-height: 1.65;
    }
    .muted-meta {
        color: var(--accent-slate);
        font-size: 0.9rem;
    }
    .section-subtitle {
        color: var(--accent-slate);
        font-size: 0.95rem;
        margin-top: -0.45rem;
        margin-bottom: 1.2rem;
    }
    .meta-line {
        font-size: 0.96rem;
        margin: 0.26rem 0;
        line-height: 1.5;
    }
    .bio-text {
        font-size: 1.01rem;
        line-height: 1.72;
        margin-bottom: 0;
    }
    .tag-pill {
        display: inline-block;
        padding: 0.22rem 0.65rem;
        margin: 0.18rem 0.28rem 0.18rem 0;
        border-radius: 999px;
        font-size: 0.83rem;
        background-color: var(--tint-olive);
        border: 1px solid rgba(94, 132, 80, 0.42);
    }
    .tag-pill-teal {
        display: inline-block;
        padding: 0.22rem 0.65rem;
        margin: 0.18rem 0.28rem 0.18rem 0;
        border-radius: 999px;
        font-size: 0.83rem;
        background-color: var(--tint-teal);
        border: 1px solid rgba(53, 143, 143, 0.42);
    }
    .tag-pill-amber {
        display: inline-block;
        padding: 0.22rem 0.65rem;
        margin: 0.18rem 0.28rem 0.18rem 0;
        border-radius: 999px;
        font-size: 0.83rem;
        background-color: var(--tint-amber);
        border: 1px solid rgba(204, 139, 60, 0.42);
    }
    .tag-pill-slate {
        display: inline-block;
        padding: 0.22rem 0.65rem;
        margin: 0.18rem 0.28rem 0.18rem 0;
        border-radius: 999px;
        font-size: 0.83rem;
        background-color: var(--tint-slate);
        border: 1px solid rgba(123, 143, 161, 0.42);
    }
    .snapshot-box {
        padding: 0.9rem 1.1rem;
        border-radius: 8px;
        border: 1px solid var(--border-subtle);
        background-color: var(--secondary-background-color);
        height: 100%;
    }
    .snapshot-label {
        font-size: 0.76rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: var(--accent-slate);
        margin-bottom: 0.2rem;
    }
    .snapshot-value {
        font-family: Georgia, "Times New Roman", serif;
        font-size: 1.1rem;
        font-weight: bold;
        line-height: 1.35;
    }
    .snapshot-sub {
        font-size: 0.84rem;
        color: var(--accent-slate);
        margin-top: 0.2rem;
    }
    /* Visual pathway & architecture blocks */
    .stage-box {
        padding: 1.15rem 1.25rem;
        border-radius: 8px;
        border: 1px solid var(--border-subtle);
        background-color: var(--secondary-background-color);
        height: 100%;
        line-height: 1.55;
    }
    .stage-badge {
        font-size: 0.75rem;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        margin-bottom: 0.35rem;
    }
    .stage-title {
        font-family: Georgia, "Times New Roman", serif;
        font-size: 1.06rem;
        font-weight: bold;
        margin-bottom: 0.45rem;
    }
    .stack-tier {
        padding: 0.95rem 1.2rem;
        border-radius: 8px;
        border: 1px solid var(--border-subtle);
        background-color: var(--secondary-background-color);
        margin-bottom: 0.75rem;
    }
    .stack-tier-header {
        font-family: Georgia, "Times New Roman", serif;
        font-size: 0.98rem;
        font-weight: bold;
        margin-bottom: 0.45rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def plot_career_trajectory():
    """Theme-native dual-track academic & industry trajectory (2014 to 2028, pure time axis)."""
    fig = go.Figure()

    y_acad = 1.35
    y_ind = 0.0
    bar_h = 0.24

    # Subtle horizontal track baselines (visible in both Light and Dark modes)
    for y_line in (y_acad, y_ind):
        fig.add_shape(
            type="line",
            x0=2013.6,
            x1=2029.1,
            y0=y_line,
            y1=y_line,
            line=dict(color="rgba(128, 142, 155, 0.30)", width=1.5),
            layer="below",
        )

    # Academic track spans
    academic_spans = [
        (2014.0, 2018.5, "<b>B.Sc. CSE</b><br>DIU (3.62 / 4.00)", "#358F8F", False),
        (2021.0, 2022.95, "<b>M.Sc. Applied Stat. & DS</b><br>JU (3.71 / 4.00)", "#358F8F", False),
        (2025.75, 2026.95, "<b>Ph.D. Intelligent Systems</b><br>Gunma Univ. (MEXT, Exp. Sep 2028)", "#5E8450", True),
    ]

    for start, end, label, color, ongoing in academic_spans:
        fig.add_shape(
            type="rect",
            x0=start,
            x1=end,
            y0=y_acad - bar_h / 2,
            y1=y_acad + bar_h / 2,
            fillcolor=color,
            line=dict(color="rgba(148, 163, 184, 0.55)", width=1),
        )
        if ongoing:
            # Expected Ph.D. continuation through Sep 2028
            fig.add_shape(
                type="rect",
                x0=end,
                x1=2028.75,
                y0=y_acad - bar_h / 2,
                y1=y_acad + bar_h / 2,
                fillcolor="rgba(94, 132, 80, 0.22)",
                line=dict(color="#5E8450", width=1.2, dash="dot"),
            )
            mid = (start + 2028.75) / 2
        else:
            mid = (start + end) / 2

        fig.add_annotation(
            x=mid,
            y=y_acad + 0.20,
            text=label,
            showarrow=False,
            yanchor="bottom",
            align="center",
            font=dict(family="Georgia, serif", size=11),
        )

    # Industry track spans
    industry_spans = [
        (2018.33, 2018.92, "<b>MCC</b><br>Trainer (2018)", -0.34, "top", "#CC8B3C"),
        (2019.0, 2020.5, "<b>Monos Works</b><br>AI Engineer (2019–20)", 0.32, "bottom", "#5C7388"),
        (2022.58, 2023.16, "<b>Radisson Digital</b><br>Software Dev. (2022–23)", -0.34, "top", "#5C7388"),
        (2023.92, 2024.98, "<b>Huawei</b><br>Data Analyst (2023–24)", 0.32, "bottom", "#358F8F"),
        (2025.08, 2025.42, "<b>ZTE Corp.</b><br>CEM Eng. (2025)", -0.34, "top", "#358F8F"),
    ]

    for start, end, label, y_txt, y_anch, color in industry_spans:
        x1_vis = max(end, start + 0.36)
        mid = (start + x1_vis) / 2
        fig.add_shape(
            type="rect",
            x0=start,
            x1=x1_vis,
            y0=y_ind - bar_h / 2,
            y1=y_ind + bar_h / 2,
            fillcolor=color,
            line=dict(color="rgba(148, 163, 184, 0.55)", width=1),
        )
        stem_y0 = y_ind + (bar_h / 2) if y_anch == "bottom" else y_ind - (bar_h / 2)
        stem_y1 = y_txt - 0.03 if y_anch == "bottom" else y_txt + 0.03
        fig.add_shape(
            type="line",
            x0=mid,
            x1=mid,
            y0=stem_y0,
            y1=stem_y1,
            line=dict(color="rgba(128, 142, 155, 0.45)", width=1),
        )
        fig.add_annotation(
            x=mid,
            y=y_txt,
            text=label,
            showarrow=False,
            yanchor=y_anch,
            align="center",
            font=dict(family="Georgia, serif", size=10.5),
        )

    # Key research & award milestones along the academic track
    fig.add_trace(
        go.Scatter(
            x=[2022.4, 2026.75],
            y=[y_acad - 0.18, y_acad - 0.18],
            mode="markers",
            marker=dict(
                symbol="diamond",
                size=10,
                color="#CC8B3C",
                line=dict(color="rgba(148, 163, 184, 0.8)", width=1),
            ),
            hoverinfo="skip",
            showlegend=False,
        )
    )
    fig.add_annotation(
        x=2022.4,
        y=y_acad - 0.29,
        text="<i>Taylor & Francis Chapter (2022)</i>",
        showarrow=False,
        yanchor="top",
        font=dict(family="Georgia, serif", size=10, color="#CC8B3C"),
    )
    fig.add_annotation(
        x=2026.75,
        y=y_acad - 0.29,
        text="<i>Accepted Papers & ISAS Champion (2026)</i>",
        showarrow=False,
        yanchor="top",
        font=dict(family="Georgia, serif", size=10, color="#CC8B3C"),
    )

    fig.update_layout(
        title=dict(
            text="Academic & Industry Trajectory (2014 – 2028)",
            font=dict(family="Georgia, serif", size=15),
            x=0,
        ),
        xaxis=dict(
            range=[2013.3, 2029.6],
            dtick=2,
            showgrid=True,
            gridcolor="rgba(128, 142, 155, 0.18)",
            zeroline=False,
            tickfont=dict(family="Georgia, serif", size=11),
        ),
        yaxis=dict(
            range=[-0.92, 2.22],
            tickvals=[y_ind, y_acad],
            ticktext=["<b>Industry &<br>Training</b>", "<b>Academic &<br>Research</b>"],
            showgrid=False,
            zeroline=False,
            tickfont=dict(family="Georgia, serif", size=11),
        ),
        height=390,
        margin=dict(t=48, l=10, r=15, b=30),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        dragmode=False,
    )
    return fig


def home_page():
    col_info, col_photo = st.columns([2.7, 1.0], gap="large")

    with col_info:
        st.title("Umme Rubaiyat Chowdhury")
        st.markdown(
            """
            <div class="meta-line"><strong>Ph.D. Student in Intelligent Systems and Control</strong>, Gunma University, Japan</div>
            <div class="meta-line"><em>MEXT (Monbukagakusho) Scholarship Recipient, Government of Japan</em></div>
            <div class="meta-line">📍 Kiryu, Gunma, Japan</div>
            <div class="meta-line">
                ✉️ <a href="mailto:t252b606@gunma-u.ac.jp">t252b606@gunma-u.ac.jp</a> &nbsp;&middot;&nbsp;
                <a href="mailto:ummerubaiyat.ju@gmail.com">ummerubaiyat.ju@gmail.com</a> &nbsp;&middot;&nbsp;
                <a href="https://github.com/ummerubaiyat" target="_blank">GitHub</a>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<div style='height: 0.45rem;'></div>", unsafe_allow_html=True)
        st.markdown(
            """
            <div class="academic-card">
                <p class="bio-text">
                I am a doctoral student in Intelligent Systems and Control at Gunma University, supported by the
                Government of Japan MEXT Scholarship. My research examines vision-centric 3D semantic occupancy
                prediction, statistical uncertainty quantification, and resilient machine learning under challenging
                real-world conditions. Building on academic training in Applied Statistics, Data Science, and Computer
                Science along with industry experience in data analytics and software engineering, I focus on careful,
                interpretable modeling that connects statistical rigor with practical intelligent systems.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_photo:
        st.markdown(
            """
            <div style="display: flex; justify-content: center; padding-top: 1.0rem;">
                <img src="https://i.imgur.com/4Wv0P4y.jpg"
                     alt="Umme Rubaiyat Chowdhury"
                     style="width: 205px; height: 205px; object-fit: cover; border-radius: 50%;
                            border: 3px solid #5E8450; box-shadow: 0 4px 14px rgba(0,0,0,0.12);" />
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Qualitative academic profile strip (no artificial counts)
    c1, c2, c3, c4 = st.columns(4, gap="medium")
    profile_cards = [
        ("Current Program", "Ph.D. (Ongoing)", "Gunma Univ. | Exp. Sep 2028"),
        ("Research Focus", "3D Vision & Uncertainty", "Evidential Gating & Sensor ML"),
        ("Recent Venues", "IEEE, WiML & JPCS", "Accepted 2026 Research Papers"),
        ("Recent Recognition", "ISAS 2026 Champion", "¥100k Prize | Oct 2026"),
    ]
    for col, (lbl, val, sub) in zip([c1, c2, c3, c4], profile_cards):
        with col:
            st.markdown(
                f"""
                <div class="snapshot-box">
                    <div class="snapshot-label">{lbl}</div>
                    <div class="snapshot-value">{val}</div>
                    <div class="snapshot-sub">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height: 1.0rem;'></div>", unsafe_allow_html=True)

    st.plotly_chart(
        plot_career_trajectory(),
        use_container_width=True,
        theme="streamlit",
        config={"displayModeBar": False, "scrollZoom": False},
    )

    st.markdown("---")
    st.subheader("Research Focus Areas")
    st.markdown(
        """
        <div>
            <span class="tag-pill">3D Semantic Occupancy Prediction</span>
            <span class="tag-pill">Evidential Feature Gating</span>
            <span class="tag-pill-teal">Epistemic Uncertainty Quantification</span>
            <span class="tag-pill-teal">Robust Computer Vision</span>
            <span class="tag-pill-amber">Applied Statistics &amp; Inference</span>
            <span class="tag-pill-slate">Multi-Resolution Sensor Localization</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.subheader("Selected Highlights")
    highlights = [
        ("https://i.imgur.com/IDPZTKe.jpeg", "Guest Speaker, Microsoft Global AI Bootcamp"),
        ("https://i.imgur.com/lz4VJzH.jpeg", "Developer Community & Recognition"),
        ("https://i.imgur.com/r2Gy9W0.jpeg", "Campus Leadership & Mentoring, DIU"),
        ("https://i.imgur.com/j2FSdJx.jpeg", "Technical Community Milestones"),
    ]
    cols = st.columns(4, gap="medium")
    for col, (url, caption) in zip(cols, highlights):
        with col:
            st.image(url, caption=caption, use_container_width=True)


# Sidebar navigation
with st.sidebar:
    st.markdown("### Umme Rubaiyat Chowdhury")
    st.caption("Ph.D. Student | Gunma University, Japan")
    st.markdown("---")
    page = st.radio(
        "Navigate",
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
        <div style="font-size: 0.85rem; color: var(--accent-slate); line-height: 1.65;">
            <strong>Location:</strong> Kiryu, Gunma, Japan<br>
            <strong>Scholarship:</strong> MEXT (Japan)<br><br>
            <a href="mailto:t252b606@gunma-u.ac.jp">t252b606@gunma-u.ac.jp</a><br>
            <a href="mailto:ummerubaiyat.ju@gmail.com">ummerubaiyat.ju@gmail.com</a><br>
            <a href="https://github.com/ummerubaiyat" target="_blank">github.com/ummerubaiyat</a>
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
