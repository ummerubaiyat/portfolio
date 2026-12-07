import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


def plot_outreach_footprint():
    """Two-panel visual of community engagement categories and continuity across Bangladesh & Japan."""
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["DejaVu Serif", "Georgia", "Times New Roman"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 3.2), dpi=200, gridspec_kw={"width_ratios": [1.15, 1.0]})
    fig.patch.set_facecolor("#FFFFFF")
    for ax in (ax1, ax2):
        ax.set_facecolor("#FFFFFF")

    # Left: Engagement by type
    cats = [
        "Community Volunteering",
        "Japan STEAM & Language Outreach",
        "Campus Leadership",
        "Invited Talks",
        "Technical Mentoring",
    ]
    counts = [10, 3, 3, 3, 1]
    colors = ["#475569", "#4F6D44", "#2A7B7B", "#C28538", "#64748B"]

    y_pos = list(range(len(cats)))
    ax1.barh(y_pos, counts, height=0.54, color=colors, edgecolor="#1E293B", linewidth=0.7, alpha=0.92, zorder=3)
    for y, c in zip(y_pos, counts):
        ax1.text(c + 0.25, y, str(c), va="center", ha="left", fontsize=8.8, fontweight="bold", color="#1E293B")

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(cats, fontsize=8.5, color="#1E293B")
    ax1.invert_yaxis()
    ax1.set_xlim(0, 12.2)
    ax1.set_xticks([0, 3, 6, 9, 12])
    ax1.set_xlabel("Number of Roles / Sessions", fontsize=8.5, color="#475569")
    ax1.tick_params(axis="y", length=0, pad=8)
    ax1.tick_params(axis="x", labelsize=8.3, colors="#475569")
    ax1.grid(axis="x", linestyle="--", alpha=0.25, color="#94A3B8")
    for spine in ["top", "right"]:
        ax1.spines[spine].set_visible(False)
    ax1.spines["left"].set_color("#CBD5E1")
    ax1.spines["bottom"].set_color("#CBD5E1")
    ax1.set_title("Contributions by Category", loc="left", fontsize=10.5, fontweight="bold", color="#1E293B", pad=8)

    # Right: Continuity by era & geography
    eras = ["2008–2015\n(Early Service)", "2016–2019\n(Univ. & Tech)", "2020–2024\n(Mentoring & AI)", "2025–2026\n(Japan & DIU)"]
    era_counts = [3, 10, 3, 4]
    era_cols = ["#94A3B8", "#2A7B7B", "#C28538", "#4F6D44"]

    x_pos = list(range(len(eras)))
    ax2.bar(x_pos, era_counts, width=0.52, color=era_cols, edgecolor="#1E293B", linewidth=0.7, alpha=0.92, zorder=3)
    for x, c in zip(x_pos, era_counts):
        ax2.text(x, c + 0.3, str(c), ha="center", va="bottom", fontsize=8.8, fontweight="bold", color="#1E293B")

    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(eras, fontsize=8.0, color="#1E293B")
    ax2.set_ylim(0, 12.2)
    ax2.set_yticks([0, 4, 8, 12])
    ax2.set_ylabel("Engagements", fontsize=8.5, color="#475569")
    ax2.tick_params(axis="x", length=0, pad=6)
    ax2.tick_params(axis="y", labelsize=8.3, colors="#475569")
    ax2.grid(axis="y", linestyle="--", alpha=0.25, color="#94A3B8")
    for spine in ["top", "right"]:
        ax2.spines[spine].set_visible(False)
    ax2.spines["left"].set_color("#CBD5E1")
    ax2.spines["bottom"].set_color("#CBD5E1")
    ax2.set_title("Community Continuity (2008 – 2026)", loc="left", fontsize=10.5, fontweight="bold", color="#1E293B", pad=8)

    plt.tight_layout()
    return fig


def social_act_page():
    st.title("Mentoring, Outreach & Activities")
    st.markdown(
        "<p class='section-subtitle'>STEAM education outreach in Japan, technical mentoring, invited talks, and community service.</p>",
        unsafe_allow_html=True,
    )

    fig_outreach = plot_outreach_footprint()
    st.pyplot(fig_outreach, use_container_width=True)
    plt.close(fig_outreach)

    st.markdown("---")
    col_left, col_right = st.columns(2, gap="medium")

    with col_left:
        st.subheader("Recent Japan Outreach & Volunteering")
        recent_items = [
            ("English Exchange Facilitator", "Gunma University Elementary School, Japan", "May & Dec 2026", None),
            ("Volunteer Instructor, STEAM Robotics Workshop", "Takasaki High School, Japan (Featured in Jomo News)", "2026", "https://www.jomo-news.co.jp/articles/-/861242"),
            ("English Exchange Facilitator (Global Studies)", "Isezaki Municipal Yotsuba Gakuen Secondary School, Japan", "Dec 2025", None),
            ("Volunteer", "SDG AI Lab", "2023", None),
        ]
        for role, org, date_str, url in recent_items:
            link_part = f" &middot; <a href='{url}' target='_blank'>News Feature &rarr;</a>" if url else ""
            st.markdown(
                f"""
                <div class="academic-card">
                    <strong>{role}</strong><br>
                    <span style="color: #64748B;">{org} | {date_str}{link_part}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.subheader("Mentoring")
        st.markdown(
            """
            <div class="academic-card-teal">
                <strong>Mentor, Women in Tech</strong><br>
                <em>Huawei Technologies (Bangladesh) Ltd. (Huawei South Asia &amp; UNESCO) | 2023</em><br><br>
                Supported participants in exploring topics such as 5G, AI, and cloud computing within
                an inclusive learning environment.
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_right:
        st.subheader("Invited Talks")
        talks = [
            (
                "Guest Speaker, Spring Orientation Program",
                "Daffodil International University (DIU) | Jan 2025",
                "Spoke as an alumna sharing reflections and encouragement with incoming students.",
            ),
            (
                "Guest Speaker, Global AI Bootcamp",
                "Microsoft Bangladesh | Dec 2019",
                "Shared an introductory session on Creating Applications that can See, Hear, Speak and Understand Using Azure Cognitive Services.",
            ),
            (
                "Speaker, Women Techmakers Bangladesh",
                "Apr 2017",
                "Participated in the Telling Our Story session, sharing experiences from early technical work.",
            ),
        ]
        for title, meta, desc in talks:
            st.markdown(
                f"""
                <div class="academic-card">
                    <strong>{title}</strong><br>
                    <em>{meta}</em><br>
                    <div style="margin-top: 0.3rem;">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("---")
    st.subheader("Earlier Leadership & Community Volunteering")
    earlier_items = [
        ("Campus Ambassador (DIU)", "Google Developer Group Sonargaon", "Apr – Dec 2018"),
        ("Campus Ambassador (DIU)", "Take Back the Tech Bangladesh", "2017 – 2018"),
        ("Campus Ambassador (DIU)", "BRAC Urban Innovation Challenge, Dhaka", "2016"),
        ("Anchor", "Safe Net For Children, UNICEF", "2018"),
        ("Facilitator / Volunteer", "WEDU Global", "2017 – 2020"),
        ("Volunteer", "GDG Sonargaon, Google Developer Groups", "2016 – 2019"),
        ("Volunteer", "DIU Higher Study Society", "2016 – 2018"),
        ("Volunteer", "Wi-STEM: Women In STEM", "2016 – 2017"),
        ("Volunteer", "BRAC Urban Innovation Challenge, Dhaka", "2016"),
        ("Volunteer", "17th ICCIT, IEEE", "2014"),
        ("Volunteer", "Pothokoli Foundation", "2012 – 2014"),
        ("Volunteer", "Bangladesh Girl Guides Association", "2008"),
    ]
    st.dataframe(
        pd.DataFrame(earlier_items, columns=["Role", "Organization", "Period"]),
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("---")
    st.subheader("Activity Gallery")
    gallery = [
        ("https://i.imgur.com/hbcMHOt.jpeg", "KolpoKoushol: AI Music & Sequence Modeling"),
        ("https://i.imgur.com/SupTGWZ.jpeg", "Huawei Team Recognition"),
        ("https://i.imgur.com/Mh5vrhi.jpeg", "Women Techmakers Bangladesh"),
        ("https://i.imgur.com/cS2UoJf.jpeg", "National Hackathon 2016 (2nd Runner-Up)"),
        ("https://i.imgur.com/pZJoHpN.jpeg", "Electric Solar Vehicle Championship (ESVC)"),
        ("https://i.imgur.com/IDPZTKe.jpeg", "Microsoft Global AI Bootcamp Session"),
        ("https://i.imgur.com/PtNfpDU.jpeg", "Microsoft Bangladesh Guest Speaking"),
        ("https://i.imgur.com/0A9dNx3.jpeg", "DIU Innovation Award 2018 (Arannya Browser)"),
        ("https://i.imgur.com/r2Gy9W0.jpeg", "DIU Campus Leadership & Community"),
        ("https://i.imgur.com/pUm7xLF.jpeg", "National Hackathon Prize Giving Ceremony"),
        ("https://i.imgur.com/lz4VJzH.jpeg", "Developer Community Recognition"),
        ("https://i.imgur.com/y8DcH5e.jpeg", "Daffodil ICT Carnival 2018"),
    ]

    for i in range(0, len(gallery), 3):
        cols = st.columns(3, gap="medium")
        for col, (img_url, caption) in zip(cols, gallery[i : i + 3]):
            with col:
                st.image(img_url, caption=caption, use_container_width=True)

    st.markdown("---")
    st.markdown("**Other Interests:** Dramatic Arts, Public Speaking, Bibliography, Painting, Wanderlust")


if __name__ == "__main__":
    social_act_page()
