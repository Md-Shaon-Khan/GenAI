
import streamlit as st
import langchain_helper

st.set_page_config(
    page_title="The Food Journal",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

.stApp {
    background-color: #faf9f6;
    color: #292722;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1000px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header, footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

.hero {
    padding: 45px 0 35px 0;
    border-bottom: 1px solid #e8e5dd;
    margin-bottom: 45px;
}

.brand {
    font-size: 14px;
    letter-spacing: 3px;
    font-weight: 700;
    color: #8b6548;
    text-transform: uppercase;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: 52px;
    font-weight: 600;
    line-height: 1.2;
    color: #292722;
    margin: 25px 0 12px 0;
}

.hero p {
    color: #77736c;
    font-size: 17px;
    max-width: 560px;
    line-height: 1.7;
}

.section-label {
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 2px;
    font-weight: 700;
    color: #8b6548;
    margin-bottom: 12px;
}

.stSelectbox label {
    color: #514d45 !important;
    font-weight: 600 !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background-color: #ffffff;
    border: 1px solid #dedbd3;
    border-radius: 8px;
    min-height: 48px;
    color: #000000
}

.stButton > button {
    background-color: #76543c;
    color: white;
    border: 1px solid #76543c;
    border-radius: 8px;
    min-height: 48px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background-color: #5e402d;
    border-color: #5e402d;
    color: white;
}

.result {
    background: #ffffff;
    border: 1px solid #e8e5dd;
    border-radius: 12px;
    padding: 35px;
    margin-top: 35px;
}

.result-label {
    font-size: 11px;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #9a765a;
    font-weight: 700;
}

.dish {
    font-family: 'Playfair Display', serif;
    font-size: 38px;
    font-weight: 600;
    color: #292722;
    margin-top: 12px;
    margin-bottom: 10px;
}

.description {
    color: #77736c;
    font-size: 15px;
    line-height: 1.7;
}

.poem-title {
    font-size: 12px;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #8b6548;
    font-weight: 700;
    margin-top: 28px;
    margin-bottom: 12px;
}

.poem {
    border-left: 3px solid #b38a68;
    padding: 5px 0 5px 20px;
    font-family: 'Playfair Display', serif;
    font-size: 21px;
    line-height: 1.7;
    color: #51463c;
}

.footer {
    border-top: 1px solid #e8e5dd;
    margin-top: 65px;
    padding-top: 22px;
    color: #99938a;
    font-size: 12px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <div class="brand">THE FOOD JOURNAL</div>
    <h1>A little inspiration<br>for your next meal.</h1>
    <p>
        Explore dishes from around the world.
        Choose a cuisine and discover something worth cooking.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- INPUT ----------------

st.markdown(
    '<div class="section-label">Explore by cuisine</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns([3, 1], vertical_alignment="bottom")

with col1:
    cuisine = st.selectbox(
        "Choose a cuisine",
        ["Bangladeshi", "Indian", "Russian", "Italian", "Chinese"],
        label_visibility="collapsed"
    )

with col2:
    generate = st.button(
        "Discover dish",
        use_container_width=True
    )


# ---------------- RESULT ----------------

if generate:

    with st.spinner("Finding something delicious..."):

        try:
            response = langchain_helper.generate_food_name_and_poem(
                cuisine
            )

            dish = response["dish"].strip()
            poem = response["poem"].strip()

            st.markdown(f"""
            <div class="result">
                <div class="result-label">{cuisine} cuisine</div>
                <div class="dish">{dish}</div>
                <div class="description">
                    A dish worth discovering, inspired by the flavours
                    and traditions of {cuisine} cuisine.
                </div>
                <div class="poem-title">A little food poetry</div>
                <div class="poem">{poem}</div>
            </div>
            """, unsafe_allow_html=True)

        except Exception as e:
            st.error(f"Unable to generate a dish: {e}")


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    THE FOOD JOURNAL &nbsp; · &nbsp; A small exploration of food and culture
</div>
""", unsafe_allow_html=True)
