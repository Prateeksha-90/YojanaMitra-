
import streamlit as st

st.set_page_config(
    page_title="YojanaMitra",
    page_icon="🌿",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #f7faf7;
    color: #173d2b;
}
.block-container {
    padding-top: 1.5rem;
    max-width: 1200px;
}
.nav-title {
    color: #167342;
    font-size: 27px;
    font-weight: 800;
}
.hero {
    background: linear-gradient(120deg, #e8f5e9, #f8fcf7);
    border: 1px solid #d8eadb;
    border-radius: 24px;
    padding: 42px 35px;
}
.hero h1 {
    font-size: 43px;
    line-height: 1.15;
    color: #164b30;
}
.hero p {
    font-size: 17px;
    color: #4e6857;
}
.tag {
    display: inline-block;
    background: #d7efdc;
    color: #17653b;
    padding: 7px 12px;
    border-radius: 30px;
    font-size: 13px;
    margin-bottom: 12px;
}
.feature {
    background: white;
    border: 1px solid #e0eae1;
    border-radius: 16px;
    padding: 20px;
    min-height: 155px;
}
.feature h3 {
    color: #17683b;
    font-size: 19px;
}
.feature p {
    color: #607264;
    font-size: 14px;
}
.scheme {
    background: white;
    border: 1px solid #e0eae1;
    border-radius: 15px;
    padding: 17px;
    min-height: 145px;
}
.stButton button {
    background: #188348;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 9px 18px;
}
.stButton button:hover {
    background: #116536;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Navigation
nav1, nav2, nav3, nav4, nav5 = st.columns([2, 1, 1, 1.5, 1.2])

with nav1:
    st.markdown('<div class="nav-title">🌿 YojanaMitra</div>',
                unsafe_allow_html=True)
with nav2:
    home = st.button("Home", use_container_width=True)
with nav3:
    schemes_btn = st.button("Schemes", use_container_width=True)
with nav4:
    eligibility_btn = st.button("Eligibility Checker",
                                use_container_width=True)
with nav5:
    assistant_btn = st.button("AI Assistant",
                              use_container_width=True)

if "page" not in st.session_state:
    st.session_state.page = "Home"

if home:
    st.session_state.page = "Home"
if schemes_btn:
    st.session_state.page = "Schemes"
if eligibility_btn:
    st.session_state.page = "Eligibility"
if assistant_btn:
    st.session_state.page = "Assistant"

st.divider()

if st.session_state.page == "Home":
    left, right = st.columns([1.35, 1], gap="large")

    with left:
        st.markdown("""
        <div class="hero">
          <div class="tag">✨ SMART GOVERNMENT SCHEME FINDER</div>
          <h1>Find the Right<br>Government Scheme<br>for You</h1>
          <p>Discover government benefits designed for you
          and your family. Simple, smart and accessible.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Explore Government Schemes →"):
            st.session_state.page = "Schemes"
            st.rerun()

    with right:
        st.markdown("""
        <div class="hero" style="text-align:center; min-height:300px;">
          <div style="font-size:100px;">👨‍👩‍👧‍👦</div>
          <h3>Benefits for Every Family</h3>
          <p>Find schemes for health, education, farming,
          savings and financial support.</p>
          <div class="tag">🌱 Empowering India</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown("## ✨ How YojanaMitra Helps You")

    c1, c2, c3, c4 = st.columns(4)
    features = [
        ("🤖 AI Assistant", "Ask questions about government schemes."),
        ("🎯 Eligibility Check", "Explore schemes based on your details."),
        ("🧠 AI + Machine Learning", "A foundation for smarter recommendations."),
        ("🛡️ Trusted Information", "Find official scheme links and details.")
    ]

    for col, item in zip([c1, c2, c3, c4], features):
        with col:
            st.markdown(
                f'<div class="feature"><h3>{item[0]}</h3>'
                f'<p>{item[1]}</p></div>',
                unsafe_allow_html=True
            )

    st.write("")
    st.markdown("## 🇮🇳 Popular Government Schemes")

    schemes = [
        ("🌾", "PM-KISAN", "Financial support for eligible farmers."),
        ("🏥", "Ayushman Bharat", "Health coverage for eligible families."),
        ("🔥", "Ujjwala Yojana", "LPG connections for eligible households."),
        ("👵", "Atal Pension Yojana", "Pension savings for eligible subscribers.")
    ]

    cols = st.columns(4)
    for col, item in zip(cols, schemes):
        with col:
            st.markdown(
                f'<div class="scheme"><h2>{item[0]}</h2>'
                f'<h3>{item[1]}</h3><p>{item[2]}</p></div>',
                unsafe_allow_html=True
            )

elif st.session_state.page == "Schemes":
    st.title("🇮🇳 Explore Government Schemes")
    search = st.text_input("Search schemes", placeholder="Try PM-KISAN...")
    schemes = [
        ("PM-KISAN", "Farmer support", "https://pmkisan.gov.in/"),
        ("Ayushman Bharat PM-JAY", "Health coverage",
         "https://pmjay.gov.in/"),
        ("Pradhan Mantri Ujjwala Yojana", "LPG connection",
         "https://www.pmuy.gov.in/"),
        ("Atal Pension Yojana", "Pension savings",
         "https://www.npscra.nsdl.co.in/"),
        ("Pradhan Mantri Jan Dhan Yojana", "Banking access",
         "https://pmjdy.gov.in/")
    ]

    for name, description, link in schemes:
        if search.lower() in name.lower():
            with st.container(border=True):
                st.subheader(name)
                st.write(description)
                st.link_button("Visit Official Website", link)

elif st.session_state.page == "Eligibility":
    st.title("🎯 Scheme Eligibility Checker")
    st.write("Enter your details to explore possible schemes.")
    age = st.number_input("Your age", min_value=1, max_value=120, value=25)
    occupation = st.selectbox(
        "Occupation",
        ["Farmer", "Student", "Salaried", "Self-employed", "Other"]
    )
    income = st.selectbox(
        "Annual family income",
        ["Below ₹1 lakh", "₹1–2.5 lakh", "₹2.5–5 lakh", "Above ₹5 lakh"]
    )

    if st.button("Find Possible Schemes"):
        st.subheader("Schemes to explore")
        if occupation == "Farmer":
            st.write("🌾 PM-KISAN — check land and other eligibility rules.")
        if age >= 18:
            st.write("🏦 Jan Dhan Yojana — check account-related details.")
        if age >= 18 and age <= 40:
            st.write("👵 Atal Pension Yojana — check current joining rules.")
        st.info(
            "These are suggestions only, not confirmed eligibility. "
            "Verify conditions on official government websites."
        )

elif st.session_state.page == "Assistant":
    st.title("🤖 YojanaMitra AI Assistant")
    st.write("Ask a question about government schemes.")
    question = st.text_input(
        "Your question",
        placeholder="Example: PM-KISAN kya hai?"
    )

    if st.button("Get Answer"):
        q = question.lower()
        if not question.strip():
            st.warning("Please enter a question.")
        elif "kisan" in q or "farmer" in q:
            st.write(
                "PM-KISAN is a government scheme for eligible farmer "
                "families. Check current eligibility and details at "
                "https://pmkisan.gov.in/"
            )
        elif "ayushman" in q or "health" in q:
            st.write(
                "Ayushman Bharat PM-JAY provides health coverage to "
                "eligible beneficiaries. Check https://pmjay.gov.in/"
            )
        elif "ujjwala" in q or "gas" in q:
            st.write(
                "Ujjwala Yojana supports eligible households with LPG "
                "connections. Check https://www.pmuy.gov.in/"
            )
        else:
            st.write(
                "I am currently a basic demo assistant. Please check "
                "the official scheme website for accurate information."
            )

st.divider()
st.caption(
    "YojanaMitra • Student project demo • Always verify scheme rules "
    "and eligibility through official government sources."
)
