import streamlit as st

from utils.mobile_search import search_mobiles
from utils.chatbot import get_ai_response

# PAGE CONFIG
st.set_page_config(
    page_title="AI Mobile Finder",
    page_icon="📱",
    layout="wide"
)

# LOAD CSS
with open("assets/style.css") as f:

    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# HERO TITLE
st.markdown(
    """
    <div class="hero-title">
    AI Mobile Finder
    </div>
    """,
    unsafe_allow_html=True
)

# SUBTITLE
st.markdown(
    """
    <div class="hero-subtitle">
    Search Smartphones Using Generative AI
    </div>
    """,
    unsafe_allow_html=True
)

# SEARCH
search_query = st.text_input(
    "",
    placeholder="Search gaming phone under 40000..."
)

# BUTTON
search_button = st.button(
    "AI Search"
)

# SEARCH ENGINE
if search_button:

    with st.spinner("AI is thinking..."):

        mobiles = search_mobiles(
            search_query
        )

        if len(mobiles) == 0:

            st.error(
                "No smartphones found."
            )

        else:

            st.subheader(
                "📱 AI Recommended Smartphones"
            )

            for mobile in mobiles:

                st.markdown(
                    '<div class="result-card">',
                    unsafe_allow_html=True
                )

                col1, col2 = st.columns([1, 2])

                # IMAGE
                with col1:

                    st.image(
                        mobile["image"],
                        width=250
                    )

                # DETAILS
                with col2:

                    st.markdown(
                        f"""
                        <div class="phone-title">
                        {mobile['name']}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"""
                        <div class="phone-price">
                        ₹ {mobile['price']}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"""
                        <div class="spec-text">
                        • {mobile['ram']} RAM | {mobile['storage']}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"""
                        <div class="spec-text">
                        • {mobile['processor']}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"""
                        <div class="spec-text">
                        • {mobile['display']}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"""
                        <div class="spec-text">
                        • {mobile['camera']} Camera
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"""
                        <div class="spec-text">
                        • {mobile['battery']} Battery
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"""
                        <div class="spec-text">
                        • {mobile['charging']} Fast Charging
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                st.markdown(
                    "</div>",
                    unsafe_allow_html=True
                )

            # AI ANALYSIS
            st.subheader(
                "🤖 AI Recommendation Analysis"
            )

            ai_response = get_ai_response(
                search_query,
                mobiles
            )

            st.markdown(
                f"""
                <div class="ai-box">
                {ai_response}
                </div>
                """,
                unsafe_allow_html=True
            )