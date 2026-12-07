import streamlit as st
import pandas as pd
import plotly.express as px


def plot_outreach_continuity():
    """Theme-native calendar continuity timeline (2008 to 2026) without artificial event counting."""
    spans = [
        {
            "Theme": "Japan STEAM & English Exchange",
            "Region": "Japan",
            "Start": "2025-11-01",
            "End": "2026-12-15",
            "Label": "  Gunma Elem., Takasaki HS, Yotsuba Gakuen (2025–2026)",
        },
        {
            "Theme": "Invited Academic & Tech Talks",
            "Region": "Bangladesh",
            "Start": "2017-04-01",
            "End": "2025-02-01",
            "Label": "  WTM (2017), Microsoft AI (2019), DIU (2025)",
        },
        {
            "Theme": "Women in Tech Mentoring & SDG AI Lab",
            "Region": "Bangladesh",
            "Start": "2023-01-01",
            "End": "2023-12-31",
            "Label": "  Huawei / UNESCO & SDG AI Lab (2023)",
        },
        {
            "Theme": "Campus Ambassadors & Tech Communities",
            "Region": "Bangladesh",
            "Start": "2016-01-01",
            "End": "2020-12-01",
            "Label": "  GDG, WEDU, Wi-STEM, UNICEF, BRAC (2016–2020)",
        },
        {
            "Theme": "Early Service & IEEE Volunteering",
            "Region": "Bangladesh",
            "Start": "2008-01-01",
            "End": "2015-01-01",
            "Label": "  Girl Guides, Pothokoli, 17th ICCIT (2008–2014)",
        },
    ]

    df = pd.DataFrame(spans)
    fig = px.timeline(
        df,
        x_start="Start",
        x_end="End",
        y="Theme",
        color="Region",
        text="Label",
        color_discrete_map={
            "Japan": "#5E8450",
            "Bangladesh": "#358F8F",
        },
    )
    fig.update_yaxes(autorange="reversed", title="", tickfont=dict(family="Georgia, serif", size=11))
    fig.update_xaxes(
        title="",
        range=["2007-06-01", "2036-06-01"],
        dtick="M36",
        tickformat="%Y",
        showgrid=True,
        gridcolor="rgba(128, 142, 155, 0.18)",
        tickfont=dict(family="Georgia, serif", size=11),
    )
    fig.update_traces(
        textposition="outside",
        cliponaxis=False,
        textfont=dict(family="Georgia, serif", size=10.5),
        marker_line_color="rgba(148, 163, 184, 0.55)",
        marker_line_width=1,
        hoverinfo="skip",
    )
    fig.update_layout(
        title=dict(
            text="Continuity of Outreach, Mentoring & Community Service (2008 – 2026)",
            font=dict(family="Georgia, serif", size=15),
            x=0,
        ),
        height=340,
        margin=dict(t=48, l=10, r=20, b=35),
        legend=dict(
            title="",
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="right",
            x=1.0,
            font=dict(family="Georgia, serif", size=11),
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        dragmode=False,
    )
    return fig


def social_act_page():
    st.title("Mentoring, Outreach & Activities")
    st.markdown(
        "<p class='section-subtitle'>STEAM education outreach in Japan, technical mentoring, invited talks, and community service.</p>",
        unsafe_allow_html=True,
    )

    st.plotly_chart(
        plot_outreach_continuity(),
        use_container_width=True,
        theme="streamlit",
        config={"displayModeBar": False, "scrollZoom": False},
    )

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
                    <span class="muted-meta">{org} | {date_str}{link_part}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.subheader("Mentoring")
        st.markdown(
            """
            <div class="academic-card-teal">
                <strong>Mentor, Women in Tech</strong><br>
                <span class="muted-meta"><em>Huawei Technologies (Bangladesh) Ltd. (Huawei South Asia &amp; UNESCO) | 2023</em></span><br><br>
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
                    <span class="muted-meta"><em>{meta}</em></span><br>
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
