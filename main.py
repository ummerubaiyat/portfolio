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

# Unified academic styling (light & dark theme safe)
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
        padding: 1.1rem 1.35rem;
        border-radius: 8px;
        border: 1px solid rgba(100, 116, 139, 0.24);
        border-left: 4px solid var(--accent-olive);
        background-color: var(--secondary-background-color);
        margin-bottom: 0.9rem;
        line-height: 1.65;
    }
    .academic-card-teal {
        padding: 1.1rem 1.35rem;
        border-radius: 8px;
        border: 1px solid rgba(100, 116, 139, 0.24);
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
        background-color: rgba(79, 109, 68, 0.12);
        border: 1px solid rgba(79, 109, 68, 0.35);
    }
    .section-subtitle {
        color: var(--slate-muted);
        font-size: 0.95rem;
        margin-top: -0.45rem;
        margin-bottom: 1.2rem;
    }
    .kpi-box {
        padding: 0.9rem 1.1rem;
        border-radius: 8px;
        border: 1px solid rgba(100, 116, 139, 0.22);
        background-color: var(--secondary-background-color);
        text-align: left;
    }
    .kpi-label {
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: var(--slate-muted);
        margin-bottom: 0.2rem;
    }
    .kpi-value {
        font-family: Georgia, "Times New Roman", serif;
        font-size: 1.25rem;
        font-weight: bold;
        line-height: 1.3;
    }
    .kpi-sub {
        font-size: 0.84rem;
        color: var(--slate-muted);
        margin-top: 0.15rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def plot_career_trajectory():
    """Single-glance dual-track academic and industry trajectory (2014 to 2028)."""
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["DejaVu Serif", "Georgia", "Times New Roman"]

    fig, ax = plt.subplots(figsize=(11.5, 4.3), dpi=200)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    y_acad = 1.35
    y_ind = 0.0

    # Subtle track guidelines
    ax.axhline(y_acad, color="#E2E8F0", linewidth=1.2, zorder=1)
    ax.axhline(y_ind, color="#E2E8F0", linewidth=1.2, zorder=1)

    # Academic track segments: (start, end, label, color, is_ongoing)
    academic_segments = [
        (2014.0, 2018.5, "B.Sc. CSE\nDIU (3.62/4.00)", "#2A7B7B", False),
        (2021.0, 2022.95, "M.Sc. Applied Stat. & DS\nJU (3.71/4.00)", "#2A7B7B", False),
        (2025.75, 2026.95, "Ph.D. Intelligent Systems\nGunma Univ. (MEXT)", "#4F6D44", True),
    ]

    for start, end, label, color, ongoing in academic_segments:
        bar_h = 0.22
        rect = patches.FancyBboxPatch(
            (start, y_acad - bar_h / 2),
            end - start,
            bar_h,
            boxstyle="round,pad=0.02,rounding_size=0.06",
            facecolor=color,
            edgecolor="#1E293B",
            linewidth=0.8,
            zorder=3,
        )
        ax.add_patch(rect)

        if ongoing:
            # Projected Ph.D. period through Sep 2028
            proj = patches.FancyBboxPatch(
                (end, y_acad - bar_h / 2),
                2028.75 - end,
                bar_h,
                boxstyle="round,pad=0.02,rounding_size=0.06",
                facecolor="#DCE7D6",
                edgecolor="#4F6D44",
                linestyle="--",
                linewidth=1.0,
                zorder=2,
            )
            ax.add_patch(proj)
            mid = (start + 2028.75) / 2
            ax.text(
                mid, y_acad + 0.24, label + "\n(Oct 2025 – Exp. Sep 2028)",
                ha="center", va="bottom", fontsize=8.4, color="#1E293B", fontweight="bold"
            )
        else:
            mid = (start + end) / 2
            ax.text(
                mid, y_acad + 0.24, label,
                ha="center", va="bottom", fontsize=8.4, color="#1E293B", fontweight="bold"
            )

    # Industry track segments: (start, end, label, y_text, va, color)
    industry_segments = [
        (2018.33, 2018.92, "MCC\nTrainer (2018)", -0.34, "top", "#C28538"),
        (2019.0, 2020.5, "Monos Works\nAI Engineer (2019–20)", 0.30, "bottom", "#475569"),
        (2022.58, 2023.16, "Radisson Digital\nSoftware Dev. (2022–23)", -0.34, "top", "#475569"),
        (2023.92, 2024.98, "Huawei\nData Analyst (2023–24)", 0.30, "bottom", "#334155"),
        (2025.08, 2025.42, "ZTE Corp.\nCEM Eng. (2025)", -0.34, "top", "#334155"),
    ]

    for start, end, label, y_txt, va, color in industry_segments:
        bar_h = 0.22
        rect = patches.FancyBboxPatch(
            (start, y_ind - bar_h / 2),
            max(end - start, 0.35),
            bar_h,
            boxstyle="round,pad=0.02,rounding_size=0.06",
            facecolor=color,
            edgecolor="#1E293B",
            linewidth=0.8,
            zorder=3,
        )
        ax.add_patch(rect)
        mid = start + max(end - start, 0.35) / 2
        # Subtle connector tick
        y_edge = y_ind + (bar_h / 2 + 0.03) if va == "bottom" else y_ind - (bar_h / 2 + 0.03)
        ax.plot([mid, mid], [y_edge, y_txt - (0.04 if va == "bottom" else -0.04)], color="#94A3B8", linewidth=0.9, zorder=2)
        ax.text(mid, y_txt, label, ha="center", va=va, fontsize=8.0, color="#1E293B")

    # Key research & award milestone diamonds on the academic line
    milestones = [
        (2022.4, "Taylor & Francis\nBook Chapter (2022)", 0.88),
        (2026.75, "2 Accepted Papers &\nISAS 2026 Champion", 0.88),
    ]
    for mx, mlabel, my_txt in milestones:
        ax.scatter(mx, y_acad - 0.14, marker="D", s=52, color="#C28538", edgecolors="#1E293B", linewidth=0.8, zorder=5)
        ax.plot([mx, mx], [y_acad - 0.18, my_txt + 0.13], color="#C28538", linewidth=0.9, linestyle=":", zorder=2)
        ax.text(mx, my_txt, mlabel, ha="center", va="top", fontsize=7.8, color="#8A5A1B", style="italic")

    ax.set_yticks([y_ind, y_acad])
    ax.set_yticklabels(["Industry &\nTraining", "Academic &\nResearch"], fontsize=9.5, fontweight="bold", color="#334155")
    ax.set_xlim(2013.4, 2029.3)
    ax.set_ylim(-0.88, 2.15)
    ax.set_xticks(range(2014, 2029, 2))
    ax.tick_params(axis="x", colors="#475569", labelsize=9)
    ax.tick_params(axis="y", length=0, pad=10)
    ax.grid(axis="x", linestyle="--", alpha=0.32, color="#94A3B8")

    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color("#CBD5E1")

    ax.set_title(
        "Academic & Industry Trajectory (2014 – 2028)",
        loc="left",
        fontsize=11.5,
        fontweight="bold",
        color="#1E293B",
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
                            border: 3px solid #4F6D44; box-shadow: 0 4px 14px rgba(0,0,0,0.08);" />
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Compact Academic Snapshot Strip
    k1, k2, k3, k4 = st.columns(4, gap="medium")
    kpis = [
        ("Current Program", "Ph.D. (Ongoing)", "Gunma Univ. | Exp. Sep 2028"),
        ("Publications", "3 Peer-Reviewed", "IEEE, WiML @ ICML, JPCS, T&F"),
        ("Industry Tenure", "4+ Years", "ZTE, Huawei, Radisson, Monos"),
        ("Recent Honor", "ISAS 2026 Champion", "¥100k Prize | Oct 2026"),
    ]
    for col, (lbl, val, sub) in zip([k1, k2, k3, k4], kpis):
        with col:
            st.markdown(
                f"""
                <div class="kpi-box">
                    <div class="kpi-label">{lbl}</div>
                    <div class="kpi-value">{val}</div>
                    <div class="kpi-sub">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height: 1.1rem;'></div>", unsafe_allow_html=True)

    # Signature visual: zero-hover complete profile trajectory
    fig_traj = plot_career_trajectory()
    st.pyplot(fig_traj, use_container_width=True)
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
        <div style="font-size: 0.85rem; color: #64748B; line-height: 1.65;">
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
