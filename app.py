import streamlit as st
import pandas as pd
import pickle
import time
from PIL import Image, ImageOps
import requests
from io import BytesIO

st.set_page_config(page_title="ML Portfolio", page_icon=":sparkles:", layout="wide")

# ---------------------------------------------------------------------------
# Global styling
# ---------------------------------------------------------------------------
st.markdown("""
<style>
    .metric-card {
        background-color: #f8f9fa;
        border-radius: 12px;
        padding: 18px 20px;
        border: 1px solid #eaecef;
    }
    .risk-card-high {
        background: linear-gradient(135deg, #ff6b6b 0%, #c0392b 100%);
        color: white;
        padding: 24px;
        border-radius: 14px;
        text-align: center;
    }
    .risk-card-low {
        background: linear-gradient(135deg, #2ecc71 0%, #16a085 100%);
        color: white;
        padding: 24px;
        border-radius: 14px;
        text-align: center;
    }
    .risk-card-high h2, .risk-card-low h2 {
        margin: 0;
        font-size: 1.6rem;
    }
    .risk-card-high p, .risk-card-low p {
        margin: 4px 0 0 0;
        opacity: 0.9;
    }
    section[data-testid="stSidebar"] {
        border-right: 1px solid #eaecef;
    }
    .species-card {
        background: linear-gradient(135deg, #6c5ce7 0%, #a29bfe 100%);
        color: white;
        padding: 24px;
        border-radius: 14px;
        text-align: center;
    }
    .species-card h2 {
        margin: 0;
        font-size: 1.6rem;
    }
    .species-card p {
        margin: 4px 0 0 0;
        opacity: 0.9;
    }
    .profile-card {
        background-color: #f8f9fa;
        border-radius: 16px;
        padding: 28px;
        border: 1px solid #eaecef;
    }
    .profile-name {
        font-size: 1.6rem;
        font-weight: 700;
        margin-bottom: 2px;
    }
    .profile-title {
        color: #6c5ce7;
        font-weight: 600;
        margin-bottom: 12px;
    }
    .skill-badge {
        display: inline-block;
        background-color: #6c5ce7;
        color: white;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.8rem;
        margin: 3px 4px 3px 0;
    }
    .social-link {
        display: inline-block;
        margin-right: 14px;
        text-decoration: none;
        font-weight: 600;
    }
    .stat-card {
        background-color: #f8f9fa;
        border-radius: 12px;
        padding: 16px;
        text-align: center;
        border: 1px solid #eaecef;
    }
    .stat-card h3 {
        margin: 0;
        font-size: 1.6rem;
        color: #6c5ce7;
    }
    .stat-card p {
        margin: 2px 0 0 0;
        color: #666;
        font-size: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)

add_selectitem = st.sidebar.selectbox("Want to open about?", ["About Me", "Heart Disease"])


def home():
    # -----------------------------------------------------------------
    # Hero section
    # -----------------------------------------------------------------
    st.title("✨ Machine Learning Portfolio Dashboard")
    st.markdown("""
    Welcome! This dashboard showcases two machine learning prediction apps:
    **Iris Species Classification** and **Heart Disease Risk Prediction**.
    Use the sidebar to explore each app.
    """)
 
    col1, col2 = st.columns(2)
    st.markdown("""
        <div class="stat-card"><h3>❤️</h3><p>Heart Disease Risk Prediction</p></div>
    """, unsafe_allow_html=True)
 
    st.write("")
    st.markdown("""
    Data obtained from the 
    [Heart Disease dataset](https://archive.ics.uci.edu/dataset/45/heart+disease) by UCIML.
    """)
 
    st.divider()
 
    # -----------------------------------------------------------------
    # Developer profile
    # -----------------------------------------------------------------
    st.subheader("👨‍💻 About the Developer")
 
    profile = {
        "name": "Muhammad Naufal",
        "title": "Data Scientist | Machine Learning Enthusiast | Data Analyst",
        "bio": (
            "Passionate about turning data into insight through machine learning. "
            "I build end-to-end ML applications — from data exploration and model "
            "training to interactive dashboards like this one."
        ),
        "avatar_url": "FILE 46.jpg",
        "skills": ["Python", "Machine Learning", "Streamlit", "Data Analysis", "SQL", "Scikit-Learn"],
        "linkedin": "https://www.linkedin.com/in/muhammad-naufal-091603uy",
        "github": "https://github.com/BelongsToMe091603",       
        "email": "mailto:muhammadnaufal091603@gmail.com",  
    }
 
    prof_col1, prof_col2 = st.columns([1, 2.5])
 
    with prof_col1:
        try:
            # Tampilkan foto dalam rasio potret 4:6 (400 x 600 piksel).
            # from PIL import Image, ImageOps

            avatar = Image.open(profile["avatar_url"])
            avatar = ImageOps.fit(avatar, (400, 600), method=Image.Resampling.LANCZOS)
            st.image(avatar, width=200)
        except Exception:
            st.info("Avatar image unavailable")
 
    with prof_col2:
        st.markdown(f"""
            <div class="profile-card">
                <div class="profile-name">{profile['name']}</div>
                <div class="profile-title">{profile['title']}</div>
                <p>{profile['bio']}</p>
                <div>
                    {''.join(f'<span class="skill-badge">{s}</span>' for s in profile['skills'])}
                </div>
                <br>
                <a class="social-link" href="{profile['linkedin']}" target="_blank">🔗 LinkedIn</a>
                <a class="social-link" href="{profile['github']}" target="_blank">💻 GitHub</a>
                <a class="social-link" href="{profile['email']}">✉️ Email</a>
            </div>
        """, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Heart Disease dashboard
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def load_and_fit_to_box(url, box_size=(300, 300), bgcolor=(255, 255, 255, 255)):
    """Download an image and fit it inside a fixed box, keeping aspect ratio."""
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    im = Image.open(BytesIO(r.content)).convert("RGBA")
    im.thumbnail(box_size, Image.LANCZOS)
    canvas = Image.new("RGBA", box_size, bgcolor)
    x = (box_size[0] - im.width) // 2
    y = (box_size[1] - im.height) // 2
    canvas.paste(im, (x, y), im if im.mode == "RGBA" else None)
    return canvas


@st.cache_resource(show_spinner=False)
def load_heart_model():
    with open('full_heart_disease_pipeline.pkl', 'rb') as file:
        return pickle.load(file)


def heart_sidebar_inputs():
    """Collects manual user input from the sidebar and returns a one-row DataFrame."""
    st.sidebar.header("Patient Data")

    with st.sidebar.form("heart_input_form"):
        st.markdown("**Demographics**")
        sex = st.radio('Sex', ('Male', 'Female'), horizontal=True)
        age = st.number_input('Age', 29, 77, 45, step=1)

        st.markdown("---")
        st.markdown("**Clinical Symptoms**")
        chest_pain_map = {
            "Typical angina": 0,
            "Atypical angina": 1,
            "Non-anginal pain": 2,
            "Asymptomatic": 3
        }
        wcp = st.selectbox("Chest Pain Type", options=list(chest_pain_map.keys()))
        cp = chest_pain_map[wcp]

        exang = st.radio('Exercise induced angina', options=['Yes', 'No'], index=1, horizontal=True,
                          help="Whether exercise induced angina is present.")
        exang = 1 if exang == 'Yes' else 0

        st.markdown("---")
        st.markdown("**Exercise Test Results**")
        thalach = st.number_input('Maximum heart rate achieved', min_value=60, max_value=220, value=150, step=1,
                                   help="The maximum heart rate achieved during exercise.")
        slope_label = st.selectbox('Slope of ST Segment', options=['upsloping', 'flat', 'downsloping'], index=0,
                                    help="The slope of the peak exercise ST segment.")
        slope = {'upsloping': 0, 'flat': 1, 'downsloping': 2}[slope_label]
        oldpeak = st.number_input('Oldpeak', min_value=0.0, max_value=6.2, value=1.0, step=0.1,
                                   help="ST depression induced by exercise relative to rest.")

        st.markdown("---")
        st.markdown("**Other Tests**")
        ca = st.selectbox('Number of major vessels colored by fluoroscopy', options=[0, 1, 2, 3], index=0)
        thal_map = {"Normal": 1, "Fixed defect": 2, "Reversible defect": 3}
        thal_label = st.selectbox('Thalassemia', options=list(thal_map.keys()), index=0)
        thal = thal_map[thal_label]

        submitted = st.form_submit_button("🔍 Predict Heart Disease Risk", use_container_width=True)

    data = {
        'sex': 1 if sex == 'Male' else 0,
        'age': age,
        'cp': cp,
        'thalach': thalach,
        'slope': slope,
        'exang': exang,
        'ca': ca,
        'thal': thal,
        'oldpeak': oldpeak,
    }
    features = pd.DataFrame(data, index=[0])
    readable = pd.DataFrame({
        'Feature': ['Sex', 'Age', 'Chest Pain Type', 'Max Heart Rate', 'ST Slope',
                    'Exercise Angina', 'Major Vessels (0-3)', 'Thalassemia', 'Oldpeak'],
        'Value': [sex, age, wcp, thalach, slope_label,
                  'Yes' if exang == 1 else 'No', ca, thal_label, oldpeak]
    })
    return features, readable, submitted


def heart():
    st.title("❤️ Heart Disease Risk Prediction")
    st.caption(
        "Predicts the likelihood of heart disease from clinical measurements. "
        "Data obtained from the [Heart Disease dataset](https://archive.ics.uci.edu/dataset/45/heart+disease) by UCIML."
    )

    tab_predict, tab_about = st.tabs(["🔎 Prediction", "ℹ️ About This Dataset"])

    with tab_about:
        col1, col2 = st.columns(2)
        try:
            URL1 = "https://tailoredmd.com/wp-content/uploads/2024/09/large-shutterstock_2284950873-1024x1024.jpg"
            URL2 = "https://drramjimehrotra.com/wp-content/uploads/2022/09/Women-Heart-Disease-min-resize.png"
            img1 = load_and_fit_to_box(URL1)
            img2 = load_and_fit_to_box(URL2)
            col1.image(img1, use_container_width=False)
            col2.image(img2, use_container_width=False)
        except Exception:
            st.info("Illustration images could not be loaded, but predictions still work normally.")

        st.markdown("""
        Heart disease remains one of the leading causes of death worldwide. This model uses
        9 clinical features — including chest pain type, maximum heart rate, and results from
        exercise stress tests — to estimate an individual's risk.

        **Disclaimer:** this tool is for educational/portfolio purposes only and is **not** a
        substitute for professional medical diagnosis.
        """)

    with tab_predict:
        st.sidebar.markdown("### Input Method")
        input_mode = st.sidebar.radio("Choose input method", ["Manual Input", "Upload CSV"], horizontal=True)

        input_df = None
        readable_df = None
        submitted = False

        if input_mode == "Upload CSV":
            uploaded_file = st.sidebar.file_uploader("Upload your input CSV file", type=["csv"])
            if uploaded_file is not None:
                input_df = pd.read_csv(uploaded_file)
                readable_df = input_df.copy()
                submitted = st.sidebar.button("🔍 Predict Heart Disease Risk", use_container_width=True)
            else:
                st.info("⬅️ Upload a CSV file from the sidebar to get started, or switch to Manual Input.")
        else:
            input_df, readable_df, submitted = heart_sidebar_inputs()

        if input_df is not None:
            st.subheader("Patient Summary")
            if input_mode == "Manual Input":
                cols = st.columns(3)
                summary_items = list(zip(readable_df['Feature'], readable_df['Value']))
                for i, (label, value) in enumerate(summary_items):
                    with cols[i % 3]:
                        st.markdown(
                            f"""<div class="metric-card"><b>{label}</b><br>{value}</div>""",
                            unsafe_allow_html=True
                        )
                        st.write("")
            else:
                st.dataframe(readable_df, use_container_width=True)

        if submitted and input_df is not None:
            try:
                model = load_heart_model()
            except FileNotFoundError:
                st.error(
                    "⚠️ Model file `full_heart_disease_pipeline.pkl` was not found. "
                    "Make sure it's in the same folder as this app."
                )
                st.stop()

            with st.spinner('Analyzing patient data...'):
                time.sleep(1.2)
                prediction_proba = model.predict_proba(input_df)
                proba_risk = float(prediction_proba[:, 1][0])
                prediction = 1 if proba_risk >= 0.5 else 0

            st.divider()
            st.subheader("Prediction Result")

            res_col, gauge_col = st.columns([1.2, 1])

            with res_col:
                if prediction == 0:
                    st.markdown(f"""
                        <div class="risk-card-low">
                            <h2>✅ No Heart Disease Risk</h2>
                            <p>Estimated risk probability: {proba_risk*100:.1f}%</p>
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                        <div class="risk-card-high">
                            <h2>⚠️ Heart Disease Risk Detected</h2>
                            <p>Estimated risk probability: {proba_risk*100:.1f}%</p>
                        </div>
                    """, unsafe_allow_html=True)
                    st.info("Please consult a healthcare professional for further evaluation and guidance.")

            with gauge_col:
                st.metric(
                    label="Risk Probability",
                    value=f"{proba_risk*100:.1f}%",
                    delta=f"{(proba_risk-0.5)*100:+.1f} pts vs. 50% threshold",
                    delta_color="inverse"
                )
                st.progress(min(max(proba_risk, 0.0), 1.0))
                st.caption("Threshold: probability ≥ 50% is classified as at-risk.")

            with st.expander("See raw input data sent to the model"):
                st.dataframe(input_df, use_container_width=True)


if add_selectitem == "About Me":
    home()
elif add_selectitem == "Heart Disease":
    heart()
