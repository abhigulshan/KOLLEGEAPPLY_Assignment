import streamlit as st
import requests
import re
from datetime import datetime
PIPEDREAM_URL = "https://eoshni3q73szvus.m.pipedream.net/"

SAMPLE_FEES = {
    "courses": {
        "B.Tech": {"min": 40000, "max": 120000},
        "MBA": {"min": 80000, "max": 240000},
        "BBA": {"min": 30000, "max": 90000},
        "MCA": {"min": 60000, "max": 180000},
    }
}

def validate_email(email):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email))

def validate_phone(phone):
    return bool(re.fullmatch(r"[6-9]\d{9}", phone))

def post_to_pipedream(data):
    try:
        r = requests.post(PIPEDREAM_URL, json=data, timeout=8)
        if r.status_code in (200, 201, 202):
            return True, "Submitted successfully!"
        else:
            return False, f"Error: {r.status_code}"
    except Exception as e:
        return False, str(e)
st.set_page_config(page_title="University Landing Pages", layout="wide")
st.markdown(
    """
    <style>
    body {
        margin: 0;
        font-family: 'Poppins', sans-serif;
        color: white !important;
        background: linear-gradient(135deg, #141e30, #243b55);
    }
    .hero {
        position: relative;
        text-align: center;
        padding: 80px 20px;
        background-size: cover;
        background-position: center;
        border-radius: 20px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.4);
        margin-bottom: 30px;
        animation: fadeIn 1.5s ease;
    }
    .hero-overlay {
        position: absolute;
        top:0;left:0;width:100%;height:100%;
        background: rgba(0,0,0,0.55);
        border-radius: 20px;
    }
    .hero h1 {
        position: relative;
        font-size: 42px;
        z-index: 2;
    }
    .hero p {
        position: relative;
        font-size: 18px;
        z-index: 2;
    }
    .main-card {
        background: rgba(255,255,255,0.08);
        backdrop-filter: blur(15px);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        animation: fadeUp 1s ease;
    }
    @keyframes fadeIn {
        from {opacity:0; transform:translateY(-10px);}
        to {opacity:1; transform:translateY(0);}
    }
    @keyframes fadeUp {
        from {opacity:0; transform:translateY(20px);}
        to {opacity:1; transform:translateY(0);}
    }
    .cta-btn {
        display:inline-block;
        background: linear-gradient(45deg,#ff6b6b,#f06595);
        color:white !important;
        border:none;
        border-radius:12px;
        padding:10px 25px;
        font-weight:600;
        transition: all .3s ease;
        text-decoration:none;
    }
    .cta-btn:hover {
        transform: scale(1.08);
        background: linear-gradient(45deg,#f06595,#ff6b6b);
    }
    .stDownloadButton button {
        background: linear-gradient(45deg,#5f2c82,#49a09d);
        color: white;
        border-radius: 10px;
        padding: 8px 16px;
        font-weight:600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

page = st.sidebar.radio("🎯 Choose Landing Page", ["LP-1 (Engineering)", "LP-2 (Management)"])

if page.startswith("LP-1"):
    univ = {
        "name": "Global Institute of Technology",
        "overview": "A premier engineering college fostering innovation and research.",
        "courses": ["B.Tech", "M.Tech", "MCA"],
        "placements": "Average package: ₹6.5 LPA | Top: ₹28 LPA",
        "facilities": ["Modern Labs", "Hostel", "Library", "Sports Complex"],
        "image": "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?w=1200",
    }
else:
    univ = {
        "name": "Metropolitan Business School",
        "overview": "A leader in management education with top-tier corporate placements.",
        "courses": ["MBA", "BBA", "Executive MBA"],
        "placements": "Average package: ₹8.2 LPA | Top: ₹35 LPA",
        "facilities": ["Auditorium", "Incubation Centre", "Library", "Cafeteria"],
        "image": "https://images.unsplash.com/photo-1522202176988-66273c2fd55f?w=1200",
    }

st.markdown(
    f"""
    <div class='hero' style="background-image:url('{univ['image']}')">
        <div class='hero-overlay'></div>
        <h1>{univ['name']}</h1>
        <p>{univ['overview']}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("<div class='main-card'>", unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📘 Courses & Highlights")
    st.write("\n".join([f" {c}" for c in univ["courses"]]))

    st.subheader("🏫 Facilities")
    st.write(", ".join(univ["facilities"]))

    st.subheader("💼 Placements")
    st.write(univ["placements"])

    st.markdown("### 🚀 Actions")
    c1, c2, c3 = st.columns(3)

    with c1:
        if st.button("🎓 Check Course-wise Fees"):
            st.markdown("#### Course-wise Fee Range")
            for c, rng in SAMPLE_FEES["courses"].items():
                st.info(f"{c}: ₹{rng['min']:,} - ₹{rng['max']:,}")

    with c2:
        st.download_button("📘 Download Brochure", data=b"Sample Brochure", file_name="brochure.txt")

    with c3:
        st.markdown("<a href='#lead-form' class='cta-btn'>Apply Now</a>", unsafe_allow_html=True)

with col2:
    st.subheader("📝 Apply / Enquire")
    with st.form("lead-form"):
        full_name = st.text_input("Full Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone Number (10-digit)")
        state = st.selectbox("State", ["Select", "Delhi", "Karnataka", "Maharashtra", "UP", "TN", "Other"])
        course = st.selectbox("Course Interested", ["Select"] + univ["courses"])
        intake = st.selectbox("Intake Year", [str(x) for x in range(datetime.now().year, datetime.now().year + 3)])
        consent = st.checkbox("I consent to be contacted.")
        submitted = st.form_submit_button("🚀 Submit Application")

        if submitted:
            if not all([full_name.strip(), validate_email(email), validate_phone(phone), consent]) or state == "Select" or course == "Select":
                st.error("⚠️ Please fill all fields correctly.")
            else:
                payload = {
                    "name": full_name,
                    "email": email,
                    "phone": phone,
                    "state": state,
                    "course": course,
                    "intake": intake,
                    "page": page,
                }
                ok, msg = post_to_pipedream(payload)
                if ok:
                    st.success("✅ Application submitted successfully!")
                else:
                    st.error(f"❌ Failed to submit: {msg}")

st.markdown("</div>", unsafe_allow_html=True)

st.caption("Designed with ❤️ using Streamlit | Real Images | Responsive Glass UI | Secure Data via Pipedream")
