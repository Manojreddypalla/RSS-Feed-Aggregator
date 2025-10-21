import streamlit as st
from PIL import Image

# Page config
st.set_page_config(
    page_title="Modern News Blog",
    page_icon="📰",
    layout="wide",
)

# ---- HEADER ----
st.markdown(
    """
    <style>
    .big-font { font-size:45px !important; font-weight:bold; color:#2E4053; }
    .sub-font { font-size:20px !important; color:#566573; }
    .card { padding:20px; margin:10px; border-radius:15px; background-color:#F8F9F9; }
    </style>
    """, unsafe_allow_html=True
)
st.markdown('<p class="big-font">Daily Tech News</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-font">Stay updated with the latest news in tech and innovation</p>', unsafe_allow_html=True)

# ---- SAMPLE NEWS DATA ----
news_data = [
    {
        "title": "AI Achieves Human-Level Performance",
        "description": "A breakthrough in AI allows machines to reason like humans in specific domains.",
        "image": "https://source.unsplash.com/400x200/?ai,technology",
        "link": "https://example.com/news1"
    },
    {
        "title": "New Electric Car Revolutionizes Transport",
        "description": "Innovative design and battery technology redefine sustainable transportation.",
        "image": "https://source.unsplash.com/400x200/?electric-car,technology",
        "link": "https://example.com/news2"
    },
    {
        "title": "SpaceX Launches Next-Gen Satellite",
        "description": "High-speed internet coverage is expanding worldwide with new satellite constellations.",
        "image": "https://source.unsplash.com/400x200/?spacex,satellite",
        "link": "https://example.com/news3"
    }
]

# ---- DISPLAY NEWS CARDS ----
cols = st.columns(3)
for idx, news in enumerate(news_data):
    with cols[idx % 3]:
        st.markdown(f'<div class="card">', unsafe_allow_html=True)
        st.image(news["image"], use_column_width=True)
        st.markdown(f"### {news['title']}")
        st.markdown(news["description"])
        st.markdown(f"[Read more]({news['link']})")
        st.markdown("</div>", unsafe_allow_html=True)

# ---- FOOTER ----
st.markdown("---")
st.markdown("<p style='text-align:center;color:#ABB2B9;'>© 2025 Modern News Blog</p>", unsafe_allow_html=True)
