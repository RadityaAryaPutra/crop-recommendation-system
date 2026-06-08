import streamlit as st

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Crop Recommendation System",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

/* Hilangkan jarak atas */
.block-container {
    padding-top: 2rem;
}

/* Judul */
h1 {
    color: #2E7D32;
    font-weight: bold;
}

/* Metric Card */
[data-testid="metric-container"] {
    background-color: #F8F9FA;
    border: 1px solid #E0E0E0;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
}

/* Tombol */
.stButton > button {
    width: 100%;
    height: 50px;
    border-radius: 10px;
    border: none;
    background-color: #2E7D32;
    color: white;
    font-size: 16px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #1B5E20;
    color: white;
}

/* Success Box */
.stSuccess {
    border-radius: 10px;
}

/* Info Box */
.stInfo {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("🌾 Crop Recommendation")

st.sidebar.markdown("""
### Data Mining Project

**Classification**
- Random Forest

**Clustering**
- K-Means

---

**Dataset Information**
- 2200 Records
- 7 Features
- 22 Crop Types

---

**Team**
- Muhammad Raditya Arya Putra
- Isnaini Safitri Nurkartika Putri
""")

# ==================================================
# HOME PAGE
# ==================================================

st.title("🌾 Crop Recommendation System")

st.markdown("""
### Smart Agriculture Using Machine Learning

Sistem rekomendasi tanaman berbasis **Machine Learning**
untuk membantu menentukan jenis tanaman yang paling sesuai
berdasarkan kondisi tanah dan lingkungan.
""")

st.divider()

# ==================================================
# METRICS
# ==================================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="📂 Dataset",
        value="2200"
    )

with col2:
    st.metric(
        label="🌱 Crop Types",
        value="22"
    )

with col3:
    st.metric(
        label="🎯 Accuracy",
        value="99.32%"
    )

with col4:
    st.metric(
        label="📊 Clusters",
        value="22"
    )

st.divider()

# ==================================================
# PROJECT DESCRIPTION
# ==================================================

col1, col2 = st.columns([2, 1])

with col1:

    st.subheader("📌 Project Description")

    st.write("""
    Proyek ini menggunakan dataset Crop Recommendation untuk
    memberikan rekomendasi tanaman berdasarkan:

    - Nitrogen (N)
    - Phosphorus (P)
    - Potassium (K)
    - Temperature
    - Humidity
    - pH
    - Rainfall

    Dua metode Data Mining yang digunakan:

    **1. Random Forest**
    
    Digunakan untuk memprediksi tanaman yang paling sesuai.

    **2. K-Means Clustering**
    
    Digunakan untuk mengelompokkan data berdasarkan karakteristik yang mirip.
    """)

with col2:

    st.subheader("👥 Team Members")

    st.info("""
    Muhammad Raditya Arya Putra
    
    Isnaini Safitri Nurkartika Putri
    """)

st.divider()

# ==================================================
# PROJECT SUMMARY
# ==================================================

st.subheader("📈 Project Summary")

st.success("""
Random Forest berhasil mencapai akurasi sebesar 99.32%
dalam memprediksi jenis tanaman yang sesuai.

K-Means menghasilkan 22 cluster dengan Silhouette Score
0.3873 dan Davies-Bouldin Index 0.9889.
""")

st.caption("Data Mining Project - Crop Recommendation System")