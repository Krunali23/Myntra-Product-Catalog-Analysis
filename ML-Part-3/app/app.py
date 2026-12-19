
import glob
import json
import os
import pickle

import joblib
import numpy as np
import pandas as pd
import streamlit as st

# ============================================================
# PAGE CONFIGURATION
# ============================================================

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "assets", "logo.png")
HAS_LOGO = os.path.exists(LOGO)

st.set_page_config(
    page_title="Myntra | MRP Predictor",
    page_icon=LOGO if HAS_LOGO else "🛍️",
    layout="centered"
)

# ============================================================
# COLORS
# ============================================================

BERRY = "#9C1054"
DEEP = "#6B0040"
PINK = "#FF15B7"
LIGHT_PINK = "#FFE3F6"
NAVY = "#282C3F"
GREY = "#6C6C74"
BORDER = "#E7E7EB"
BG = "#F7F7F9"

# ============================================================
# MODEL PERFORMANCE
# ============================================================

SCORES = {
    "SVR": (0.958, 309),
    "LinearRegression": (0.951, 332),
    "GradientBoostingRegressor": (0.949, 324),
    "RandomForestRegressor": (0.941, 346),
    "XGBRegressor": (0.941, 351),
    "KNeighborsRegressor": (0.940, 336),
    "DecisionTreeRegressor": (0.920, 378),
    "AdaBoostRegressor": (0.894, 490)
}

# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(f"""
<style>
html, body, [class*="css"] {{
    font-family: Arial, Helvetica, sans-serif;
}}

.stApp {{
    background: {BG};
}}

.block-container {{
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 950px;
}}

h1, h2, h3 {{
    color: {NAVY};
}}

/* HEADER */

.hero {{
    background: linear-gradient(120deg, {DEEP}, {BERRY});
    border-radius: 16px;
    padding: 35px;
    color: white;
    margin-bottom: 25px;
}}

.hero .eyebrow {{
    color: #FFE3F6;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}}

.hero h1 {{
    color: white;
    font-size: 2.2rem;
    margin: 12px 0;
}}

.hero p {{
    color: #FCE8F2;
    font-size: 15px;
    line-height: 1.6;
    margin-bottom: 0;
}}

/* MODEL CARD */

.model-card {{
    background: {BG};
    border: 1px solid {BORDER};
    border-left: 5px solid {BERRY};
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 28px;
}}

.model-label {{
    color: {BERRY};
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
}}

.model-name {{
    color: {NAVY};
    font-size: 21px;
    font-weight: 700;
    margin: 8px 0;
}}

.model-metrics {{
    color: {GREY};
    font-size: 14px;
}}

/* INPUT SECTION */

.section-title {{
    font-size: 19px;
    font-weight: 700;
    color: {NAVY};
    margin-bottom: 8px;
}}

/* GREY INPUT BACKGROUND */

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {{
    background-color: {BG} !important;
    border: 1px solid #D8D8DE !important;
    border-radius: 8px !important;
}}

div[data-baseweb="select"] input,
div[data-baseweb="input"] input {{
    background-color: {BG} !important;
    color: {NAVY} !important;
}}

div[data-baseweb="select"] svg {{
    color: {BERRY} !important;
}}

.stSelectbox label,
.stNumberInput label {{
    color: {NAVY} !important;
    font-weight: 600 !important;
}}

div[data-baseweb="select"] > div:focus-within,
div[data-baseweb="input"] > div:focus-within {{
    border-color: {BERRY} !important;
    box-shadow: 0 0 0 1px {BERRY} !important;
}}

/* DROPDOWN */

div[data-baseweb="popover"],
div[role="listbox"] {{
    background-color: {BG} !important;
}}

div[role="option"] {{
    background-color: {BG} !important;
    color: {NAVY} !important;
}}

div[role="option"]:hover {{
    background-color: {LIGHT_PINK} !important;
}}

/* BUTTON */

div.stButton > button,
div[data-testid="stFormSubmitButton"] button {{
    background: {BERRY};
    color: white;
    border: none;
    border-radius: 9px;
    width: 100%;
    height: 48px;
    font-size: 16px;
    font-weight: 700;
}}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] button:hover {{
    background: {DEEP};
    color: white;
    border: none;
}}

/* RESULT */

.result {{
    background: linear-gradient(120deg, {DEEP}, {BERRY});
    color: white;
    border-radius: 16px;
    padding: 32px 20px;
    text-align: center;
    margin-top: 25px;
}}

.result-label {{
    color: #FFE3F6;
    font-size: 14px;
    font-weight: 600;
    letter-spacing: 1px;
}}

.result b {{
    display: block;
    font-size: 43px;
    margin: 14px 0;
}}

.result small {{
    color: #FFE3F6;
    font-size: 13px;
}}

/* FOOTER */

.footer {{
    text-align: center;
    color: {GREY};
    font-size: 12px;
    margin-top: 45px;
    padding-top: 18px;
    border-top: 1px solid {BORDER};
}}

</style>
""", unsafe_allow_html=True)

# ============================================================
# LOAD MODEL FILES
# ============================================================

def find_file(key):
    for file in sorted(
        glob.glob(os.path.join(HERE, "**", "*.*"), recursive=True)
    ):
        if (
            file.lower().endswith((".pkl", ".joblib", ".json"))
            and key in os.path.basename(file).lower()
        ):
            return file

    return None

@st.cache_resource(show_spinner="Loading machine learning model...")
def load_all():

    output = {}

    for key in ["model", "scaler", "column", "option"]:

        file = find_file(key)
        obj = None

        if file:
            try:
                if file.lower().endswith(".json"):
                    with open(file, "r") as f:
                        obj = json.load(f)
                else:
                    try:
                        obj = joblib.load(file)
                    except Exception:
                        with open(file, "rb") as f:
                            obj = pickle.load(f)

            except Exception as e:
                st.error(
                    f"Could not load {os.path.basename(file)}: {e}"
                )

        output[key] = obj

    return output

files = load_all()

model = files["model"]
scaler = files["scaler"]
columns = files["column"]
options = files["option"]

options = options if isinstance(options, dict) else {}

# ============================================================
# HEADER - COMPACT HTML
# ============================================================

st.markdown(
    '<div class="hero">'
    '<div class="eyebrow">MYNTRA | MACHINE LEARNING PROJECT</div>'
    '<h1>MRP Prediction System</h1>'
    '<p>An intelligent machine learning application to estimate '
    'the Maximum Retail Price of fashion products based on '
    'product attributes and customer ratings.</p>'
    '</div>',
    unsafe_allow_html=True
)

# ============================================================
# MODEL VALIDATION
# ============================================================

if model is None:
    st.error(
        "Model file not found. Keep all four model files "
        "in the same folder as app.py."
    )

    st.code("""
myntra_model.pkl
myntra_scaler.pkl
myntra_columns.pkl
myntra_options.pkl
""")

    st.stop()

# ============================================================
# FEATURE INFORMATION
# ============================================================

feats = (
    list(columns)
    if columns is not None
    else list(
        getattr(
            scaler,
            "feature_names_in_",
            getattr(model, "feature_names_in_", [])
        )
    )
)

mname = type(model).__name__
r2, mae = SCORES.get(mname, (None, None))

# ============================================================
# CATEGORY MATCHING
# ============================================================

CAT_BASES = [
    "Brand",
    "Gender",
    "Category",
    "Sub_Category"
]

def normalize(value):
    return "".join(
        ch for ch in str(value).lower()
        if ch.isalnum()
    )

def match_col(key):

    k = normalize(key)

    for category in CAT_BASES:

        n = normalize(category)

        plural = (
            n[:-1] + "ies"
            if n.endswith("y")
            else n + "s"
        )

        if k in (
            n, n + "s", plural,
            n + "list", n + "options",
            "list" + n, "options" + n
        ):
            return category

    return key

from_options = {
    match_col(k): sorted(str(x) for x in v)
    for k, v in options.items()
    if isinstance(
        v,
        (list, tuple, set, np.ndarray, pd.Index)
    )
    and match_col(k) in CAT_BASES
}

# ============================================================
# FEATURE SELECTION
# ============================================================

def is_cat(feature):
    return any(
        feature.startswith(category + "_")
        for category in CAT_BASES
    )

used = [
    category
    for category in CAT_BASES
    if (
        not feats
        or any(
            feature.startswith(category + "_")
            for feature in feats
        )
    )
]

num_cols = [
    feature
    for feature in feats
    if not is_cat(feature) and feature != "MRP"
] if feats else ["Rating", "Rating_Count"]

# ============================================================
# CATEGORY OPTIONS
# ============================================================

def choices(category):

    if category in from_options:
        return from_options[category]

    return sorted({
        feature[len(category) + 1:]
        for feature in feats
        if feature.startswith(category + "_")
    })

# ============================================================
# PREDICTION FUNCTION
# ============================================================

def predict(rows):

    X = pd.DataFrame(rows)

    X = pd.get_dummies(
        X,
        columns=[
            col for col in X.columns
            if X[col].dtype == object
        ]
    )

    if feats:
        X = X.reindex(
            columns=feats,
            fill_value=0
        )

    X = X.astype(float)

    if (
        scaler is not None
        and hasattr(scaler, "feature_names_in_")
        and set(scaler.feature_names_in_) <= set(X.columns)
    ):
        sc = list(scaler.feature_names_in_)
        X[sc] = scaler.transform(X[sc])

    elif scaler is not None:
        X = pd.DataFrame(
            scaler.transform(X),
            columns=X.columns
        )

    prediction = model.predict(
        X if hasattr(model, "feature_names_in_")
        else X.values
    )

    return np.maximum(prediction, 0)

# ============================================================
# MODEL INFORMATION CARD
# ============================================================

metric_text = ""

if r2 is not None and mae is not None:
    metric_text = (
        f'<div class="model-metrics">'
        f'Test R² Score: <b>{r2:.3f}</b>'
        f' &nbsp; | &nbsp; '
        f'Mean Absolute Error: <b>₹{mae}</b>'
        f'</div>'
    )

st.markdown(
    '<div class="model-card">'
    '<div class="model-label">DEPLOYED MACHINE LEARNING MODEL</div>'
    f'<div class="model-name">{mname}</div>'
    f'{metric_text}'
    '</div>',
    unsafe_allow_html=True
)

# ============================================================
# PRODUCT INFORMATION
# ============================================================

st.markdown(
    '<div class="section-title">Product Information</div>',
    unsafe_allow_html=True
)

st.write(
    "Enter the product details below to estimate its MRP."
)

DEF = {
    "Rating": (1.0, 5.0, 0.1, 4.4),
    "Rating_Count": (0.0, 200000.0, 50.0, 1000.0)
}

# ============================================================
# INPUT FORM
# ============================================================

with st.form("mrp_prediction_form"):

    vals = {}
    cols = st.columns(2)

    # Categorical inputs

    for i, category in enumerate(used):

        category_choices = choices(category)

        with cols[i % 2]:

            if category_choices:
                vals[category] = st.selectbox(
                    category.replace("_", " "),
                    category_choices
                )
            else:
                st.error(
                    f"No options found for {category}. "
                    "Check your saved options and feature columns."
                )

    # Numerical inputs

    for i, feature in enumerate(num_cols):

        lo, hi, step, default = DEF.get(
            feature,
            (0.0, 1e6, 1.0, 0.0)
        )

        with cols[(i + len(used)) % 2]:

            vals[feature] = st.number_input(
                feature.replace("_", " "),
                min_value=lo,
                max_value=hi,
                value=default,
                step=step
            )

    st.markdown("---")

    submitted = st.form_submit_button(
        "Predict Product MRP",
        use_container_width=True
    )

# ============================================================
# PREDICTION RESULT
# ============================================================

if submitted:

    try:

        prediction = predict([vals])
        pred = float(prediction[0])

        st.markdown(
            '<div class="result">'
            '<div class="result-label">ESTIMATED PRODUCT MRP</div>'
            f'<b>₹{pred:,.0f}</b>'
            '<small>Machine Learning Prediction</small>'
            '</div>',
            unsafe_allow_html=True
        )

        if mae is not None:
            st.info(
                f"Model evaluation reference: MAE = ₹{mae}. "
                "This represents average test-set error, not a "
                "guaranteed prediction range."
            )

    except Exception as e:

        st.error(f"Prediction failed: {e}")

# ============================================================
# FOOTER
# ============================================================

st.markdown(
    '<div class="footer">'
    '<b>MYNTRA MRP PREDICTION SYSTEM</b><br><br>'
    'Machine Learning | Python | Streamlit<br>'
    'Developed as a Machine Learning Project'
    '</div>',
    unsafe_allow_html=True
)