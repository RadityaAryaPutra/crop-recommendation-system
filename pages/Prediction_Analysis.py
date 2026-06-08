import streamlit as st
import pandas as pd
import pickle

# =========================
# LOAD MODEL
# =========================

with open("models/rf_model.pkl", "rb") as f:
    rf_model = pickle.load(f)

with open("models/kmeans_model.pkl", "rb") as f:
    kmeans_model = pickle.load(f)

with open("models/scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

with open("models/label_encoder.pkl", "rb") as f:
    label_encoder = pickle.load(f)

# =========================
# HEADER
# =========================

st.title("🌱 Prediction & Analysis")

st.markdown("""
Masukkan kondisi tanah dan lingkungan untuk mendapatkan:

✅ Rekomendasi tanaman menggunakan Random Forest

✅ Hasil clustering menggunakan K-Means
""")

st.divider()

# =========================
# INPUT
# =========================

st.subheader("📥 Input Parameters")

col1, col2 = st.columns(2)

with col1:
    N = st.number_input(
        "Nitrogen (N)",
        min_value=0.0,
        format="%.6f"
    )

    P = st.number_input(
        "Phosphorus (P)",
        min_value=0.0,
        format="%.6f"
    )

    K = st.number_input(
        "Potassium (K)",
        min_value=0.0,
        format="%.6f"
    )

    temperature = st.number_input(
        "Temperature (°C)",
        min_value=0.0,
        format="%.6f"
    )

with col2:

    humidity = st.number_input(
        "Humidity (%)",
        min_value=0.0,
        format="%.6f"
    )

    ph = st.number_input(
        "pH",
        min_value=0.0,
        format="%.6f"
    )

    rainfall = st.number_input(
        "Rainfall (mm)",
        min_value=0.0,
        format="%.6f"
    )

st.divider()

# =========================
# PREDICTION
# =========================

if st.button("🔍 Analisis"):

    input_data = pd.DataFrame(
        [[
            N,
            P,
            K,
            temperature,
            humidity,
            ph,
            rainfall
        ]],
        columns=[
            "N",
            "P",
            "K",
            "temperature",
            "humidity",
            "ph",
            "rainfall"
        ]
    )

    # Scaling
    scaled_input = scaler.transform(input_data)

    # Random Forest
    prediction = rf_model.predict(scaled_input)

    crop_name = label_encoder.inverse_transform(
        prediction
    )[0]

    # K-Means
    cluster = kmeans_model.predict(
        scaled_input
    )

    st.subheader("🎯 Analysis Result")

    result_col1, result_col2 = st.columns(2)

    with result_col1:

        st.success(
            f"🌾 Recommended Crop\n\n### {crop_name.title()}"
        )

    with result_col2:

        st.info(
            f"📊 Cluster\n\n### {cluster[0]}"
        )

    st.divider()

    # =========================
    # INPUT SUMMARY
    # =========================

    st.subheader("📋 Input Summary")

    summary_col1, summary_col2 = st.columns(2)

    with summary_col1:

        st.metric("Nitrogen", N)
        st.metric("Phosphorus", P)
        st.metric("Potassium", K)
        st.metric("Temperature", temperature)

    with summary_col2:

        st.metric("Humidity", humidity)
        st.metric("pH", ph)
        st.metric("Rainfall", rainfall)

    st.divider()

    st.subheader("🗂 Raw Input Data")

    st.dataframe(
        input_data,
        use_container_width=True
    )