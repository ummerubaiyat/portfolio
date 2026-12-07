import streamlit as st
import pandas as pd


def social_act_page():
    st.title("Mentoring, Outreach & Activities")
    st.markdown(
        "<p class='section-subtitle'>STEAM education outreach in Japan, technical mentoring, invited talks, and community service.</p>",
        unsafe_allow_html=True,
    )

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
                    <span style="color: var(--slate-muted);">{org} | {date_str}{link_part}</span>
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
