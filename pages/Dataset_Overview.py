import streamlit as st
import pandas as pd

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("data/crop_clean.csv")

# =========================
# HEADER
# =========================
st.title("📊 Dataset Overview")

st.markdown("""
Halaman ini menampilkan informasi umum mengenai dataset
Crop Recommendation yang digunakan dalam proses klasifikasi
dan clustering.
""")

st.divider()

# =========================
# METRICS
# =========================
st.subheader("📁 Dataset Information")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Jumlah Data",
        value=df.shape[0]
    )

with col2:
    st.metric(
        label="Jumlah Fitur",
        value=df.shape[1] - 1
    )

with col3:
    st.metric(
        label="Jumlah Kelas Tanaman",
        value=df["label"].nunique()
    )

st.divider()

# =========================
# PREVIEW & INFO
# =========================
col1, col2 = st.columns([2,1])

with col1:

    st.subheader("🔍 Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

with col2:

    st.subheader("📌 Dataset Summary")

    st.info("""
    Dataset Crop Recommendation berisi data kondisi tanah
    dan lingkungan yang digunakan untuk menentukan jenis
    tanaman yang paling sesuai.

    Dataset terdiri dari:

    • 2200 data

    • 7 fitur utama

    • 22 jenis tanaman
    """)

st.divider()

# =========================
# DESCRIPTIVE STATISTICS
# =========================
st.subheader("📈 Descriptive Statistics")

st.dataframe(
    df.describe(),
    use_container_width=True
)

st.caption(
    "Statistik deskriptif digunakan untuk memahami distribusi setiap fitur."
)

st.divider()

# =========================
# VISUALIZATION
# =========================
st.subheader("📊 Exploratory Data Analysis")

# Histogram + Boxplot
col1, col2 = st.columns(2)

with col1:

    st.image(
        "assets/histogram.png",
        use_container_width=True
    )

    st.caption(
        "Distribusi nilai pada setiap fitur."
    )

with col2:

    st.image(
        "assets/boxplot.png",
        use_container_width=True
    )

    st.caption(
        "Deteksi outlier menggunakan Boxplot."
    )

st.divider()

# Heatmap
st.image(
    "assets/heatmap.png",
    use_container_width=True
)

st.caption(
    "Heatmap korelasi antar fitur numerik dalam dataset."
)

st.divider()

# =========================
# CONCLUSION
# =========================
st.subheader("📝 Dataset Conclusion")

st.success("""
Dataset Crop Recommendation memiliki kualitas data yang baik
dan terdiri dari 22 kategori tanaman.

Hasil eksplorasi menunjukkan bahwa fitur Nitrogen, Phosphorus,
Potassium, Temperature, Humidity, pH, dan Rainfall memiliki
pengaruh terhadap penentuan jenis tanaman.

Dataset ini digunakan untuk:

✅ Klasifikasi menggunakan Random Forest

✅ Clustering menggunakan K-Means

✅ Sistem rekomendasi tanaman berbasis Machine Learning
""")