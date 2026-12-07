import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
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

# Theme-adaptive academic styling (harmonizes with both Light & Dark modes)
st.markdown(
    """
    <style>
    :root {
        --accent-olive: #5E8450;
        --accent-teal: #358F8F;
        --accent-amber: #CC8B3C;
        --slate-muted: #7B8FA1;
        --border-subtle: rgba(128, 142, 155, 0.28);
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
    .meta-line {
        font-size: 0.96rem;
        margin: 0.25rem 0;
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
        background-color: rgba(94, 132, 80, 0.14);
        border: 1px solid rgba(94, 132, 80, 0.42);
    }
    .section-subtitle {
        color: var(--slate-muted);
        font-size: 0.95rem;
        margin-top: -0.45rem;
        margin-bottom: 1.2rem;
    }
    .role-highlight-card {
        padding: 0.95rem 1.15rem;
        border-radius: 8px;
        border: 1px solid var(--border-subtle);
        border-top: 3px solid var(--accent-teal);
        background-color: var(--secondary-background-color);
        height: 100%;
        line-height: 1.55;
    }
    .role-highlight-title {
        font-family: Georgia, "Times New Roman", serif;
        font-size: 1.02rem;
        font-weight: bold;
        line-height: 1.35;
    }
    .role-highlight-org {
        font-size: 0.9rem;
        margin-top: 0.2rem;
    }
    .role-highlight-period {
        font-size: 0.82rem;
        color: var(--slate-muted);
        margin-top: 0.25rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def plot_career_trajectory():
    """Single-glance dual-track academic and industry trajectory (transparent light/dark safe)."""
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["DejaVu Serif", "Georgia", "Times New Roman"]

    txt_primary = "#7D91A3"
    txt_accent = "#CC8B3C"
    grid_col = "#7D91A3"

    fig, ax = plt.subplots(figsize=(11.5, 4.3), dpi=200)
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    y_acad = 1.35
    y_ind = 0.0

    ax.axhline(y_acad, color=grid_col, alpha=0.35, linewidth=1.2, zorder=1)
    ax.axhline(y_ind, color=grid_col, alpha=0.35, linewidth=1.2, zorder=1)

    academic_segments = [
        (2014.0, 2018.5, "B.Sc. CSE\nDIU (3.62/4.00)", "#358F8F", False),
        (2021.0, 2022.95, "M.Sc. Applied Stat. & DS\nJU (3.71/4.00)", "#358F8F", False),
        (2025.75, 2026.95, "Ph.D. Intelligent Systems\nGunma Univ. (MEXT)", "#5E8450", True),
    ]

    for start, end, label, color, ongoing in academic_segments:
        bar_h = 0.22
        rect = patches.FancyBboxPatch(
            (start, y_acad - bar_h / 2),
            end - start,
            bar_h,
            boxstyle="round,pad=0.02,rounding_size=0.06",
            facecolor=color,
            edgecolor=grid_col,
            linewidth=0.8,
            zorder=3,
        )
        ax.add_patch(rect)

        if ongoing:
            proj = patches.FancyBboxPatch(
                (end, y_acad - bar_h / 2),
                2028.75 - end,
                bar_h,
                boxstyle="round,pad=0.02,rounding_size=0.06",
                facecolor=(94 / 255, 132 / 255, 80 / 255, 0.25),
                edgecolor="#5E8450",
                linestyle="--",
                linewidth=1.0,
                zorder=2,
            )
            ax.add_patch(proj)
            mid = (start + 2028.75) / 2
            ax.text(
                mid, y_acad + 0.24, label + "\n(Oct 2025 – Exp. Sep 2028)",
                ha="center", va="bottom", fontsize=8.4, color=txt_primary, fontweight="bold"
            )
        else:
            mid = (start + end) / 2
            ax.text(
                mid, y_acad + 0.24, label,
                ha="center", va="bottom", fontsize=8.4, color=txt_primary, fontweight="bold"
            )

    industry_segments = [
        (2018.33, 2018.92, "MCC\nTrainer (2018)", -0.34, "top", "#CC8B3C"),
        (2019.0, 2020.5, "Monos Works\nAI Engineer (2019–20)", 0.30, "bottom", "#5C7388"),
        (2022.58, 2023.16, "Radisson Digital\nSoftware Dev. (2022–23)", -0.34, "top", "#5C7388"),
        (2023.92, 2024.98, "Huawei\nData Analyst (2023–24)", 0.30, "bottom", "#4E687E"),
        (2025.08, 2025.42, "ZTE Corp.\nCEM Eng. (2025)", -0.34, "top", "#4E687E"),
    ]

    for start, end, label, y_txt, va, color in industry_segments:
        bar_h = 0.22
        rect = patches.FancyBboxPatch(
            (start, y_ind - bar_h / 2),
            max(end - start, 0.35),
            bar_h,
            boxstyle="round,pad=0.02,rounding_size=0.06",
            facecolor=color,
            edgecolor=grid_col,
            linewidth=0.8,
            zorder=3,
        )
        ax.add_patch(rect)
        mid = start + max(end - start, 0.35) / 2
        y_edge = y_ind + (bar_h / 2 + 0.03) if va == "bottom" else y_ind - (bar_h / 2 + 0.03)
        ax.plot([mid, mid], [y_edge, y_txt - (0.04 if va == "bottom" else -0.04)], color=grid_col, alpha=0.6, linewidth=0.9, zorder=2)
        ax.text(mid, y_txt, label, ha="center", va=va, fontsize=8.0, color=txt_primary)

    milestones = [
        (2022.4, "Taylor & Francis\nBook Chapter (2022)", 0.88),
        (2026.75, "2026 Accepted Papers &\nISAS Champion", 0.88),
    ]
    for mx, mlabel, my_txt in milestones:
        ax.scatter(mx, y_acad - 0.14, marker="D", s=52, color="#CC8B3C", edgecolors=grid_col, linewidth=0.8, zorder=5)
        ax.plot([mx, mx], [y_acad - 0.18, my_txt + 0.13], color="#CC8B3C", linewidth=0.9, linestyle=":", zorder=2)
        ax.text(mx, my_txt, mlabel, ha="center", va="top", fontsize=7.8, color=txt_accent, style="italic")

    ax.set_yticks([y_ind, y_acad])
    ax.set_yticklabels(["Industry &\nTraining", "Academic &\nResearch"], fontsize=9.5, fontweight="bold", color=txt_primary)
    ax.set_xlim(2013.4, 2029.3)
    ax.set_ylim(-0.88, 2.15)
    ax.set_xticks(range(2014, 2029, 2))
    ax.tick_params(axis="x", colors=txt_primary, labelsize=9)
    ax.tick_params(axis="y", length=0, pad=10)
    ax.grid(axis="x", linestyle="--", alpha=0.25, color=grid_col)

    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color(grid_col)
    ax.spines["bottom"].set_alpha(0.4)

    ax.set_title(
        "Academic & Industry Trajectory (2014 – 2028)",
        loc="left",
        fontsize=11.5,
        fontweight="bold",
        color=txt_primary,
        pad=10,
    )

    plt.tight_layout()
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
                Science along with industry work in data analytics, customer experience, and software engineering, I
                focus on careful, grounded modeling that connects statistical methods with practical systems.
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

    # Calm role & research cards (CEM Engineer, Data Analyst, AI Engineer)
    r1, r2, r3 = st.columns(3, gap="medium")
    role_highlights = [
        (
            "CEM Engineer",
            "ZTE Corporation Bangladesh Ltd.",
            "Feb 2025 – May 2025",
            "var(--accent-olive)",
        ),
        (
            "System Engineer (Data Analyst)",
            "Huawei Technologies (Bangladesh) Ltd.",
            "Dec 2023 – Dec 2024",
            "var(--accent-teal)",
        ),
        (
            "AI Engineer",
            "Monos Works International",
            "Jan 2019 – Jun 2020",
            "var(--accent-amber)",
        ),
    ]
    for col, (role_title, org_name, period, border_col) in zip([r1, r2, r3], role_highlights):
        with col:
            st.markdown(
                f"""
                <div class="role-highlight-card" style="border-top-color: {border_col};">
                    <div class="role-highlight-title">{role_title}</div>
                    <div class="role-highlight-org">{org_name}</div>
                    <div class="role-highlight-period">{period}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height: 1.1rem;'></div>", unsafe_allow_html=True)

    fig_traj = plot_career_trajectory()
    st.pyplot(fig_traj, use_container_width=True, transparent=True)
    plt.close(fig_traj)

    st.markdown("---")
    st.subheader("Research Focus Areas")
    st.markdown(
        """
        <div>
            <span class="tag-pill">3D Semantic Occupancy Prediction</span>
            <span class="tag-pill">Evidential Feature Gating</span>
            <span class="tag-pill">Epistemic Uncertainty Quantification</span>
            <span class="tag-pill">Robust Computer Vision</span>
            <span class="tag-pill">Applied Statistics &amp; Inference</span>
            <span class="tag-pill">Multi-Resolution Sensor Localization</span>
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
            "Professional Background",
            "Outreach & Activities",
        ],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown(
        """
        <div style="font-size: 0.85rem; color: var(--slate-muted); line-height: 1.65;">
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
elif page == "Professional Background":
    exp_achievement_page()
else:
    social_act_page()
