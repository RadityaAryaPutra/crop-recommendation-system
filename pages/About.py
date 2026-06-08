import streamlit as st

# ==================================================
# HEADER
# ==================================================

st.title("ℹ️ About Project")

st.markdown("""
Halaman ini berisi informasi mengenai metode yang digunakan,
dataset, serta detail proyek Data Mining yang telah dikembangkan.
""")

st.divider()

# ==================================================
# PROJECT INFORMATION
# ==================================================

st.header("📌 Project Overview")

st.info("""
**Crop Recommendation System** merupakan aplikasi berbasis
Machine Learning yang digunakan untuk memberikan rekomendasi
jenis tanaman berdasarkan kondisi tanah dan lingkungan.

Sistem ini mengimplementasikan metode klasifikasi dan clustering
untuk membantu proses pengambilan keputusan dalam sektor pertanian.
""")

st.divider()

# ==================================================
# METHODS
# ==================================================

st.header("⚙️ Methods Used")

col1, col2 = st.columns(2)

with col1:

    st.subheader("🌾 Random Forest")

    st.write("""
    Random Forest digunakan sebagai metode klasifikasi
    untuk memprediksi jenis tanaman yang paling sesuai.

    Metode ini bekerja dengan menggabungkan banyak
    Decision Tree sehingga menghasilkan prediksi yang
    lebih akurat dan stabil.
    """)

with col2:

    st.subheader("📊 K-Means Clustering")

    st.write("""
    K-Means digunakan untuk mengelompokkan data
    berdasarkan karakteristik yang mirip.

    Clustering membantu memahami pola dan struktur
    yang terdapat pada dataset.
    """)

st.divider()

# ==================================================
# DATASET
# ==================================================

st.header("📂 Dataset Information")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Jumlah Data",
        "2200"
    )

with col2:
    st.metric(
        "Jumlah Fitur",
        "7"
    )

with col3:
    st.metric(
        "Jumlah Kelas",
        "22"
    )

st.write("""
Dataset Crop Recommendation terdiri dari beberapa fitur utama:

- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- pH
- Rainfall

Target yang diprediksi adalah jenis tanaman yang paling sesuai
untuk ditanam berdasarkan kondisi lingkungan tersebut.
""")

st.divider()

# ==================================================
# MODEL PERFORMANCE
# ==================================================

st.header("🎯 Model Performance")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Accuracy",
        "99.32%"
    )

with col2:
    st.metric(
        "Silhouette Score",
        "0.3873"
    )

with col3:
    st.metric(
        "Davies-Bouldin",
        "0.9889"
    )

st.success("""
Hasil evaluasi menunjukkan bahwa model Random Forest
memiliki performa yang sangat baik untuk melakukan
rekomendasi tanaman.

Sementara itu, metode K-Means berhasil menghasilkan
22 cluster yang dapat digunakan untuk analisis pola data.
""")

st.divider()

# ==================================================
# TEAM
# ==================================================

st.header("👥 Project Team")

col1, col2 = st.columns(2)

with col1:
    st.info("""
    **Muhammad Raditya Arya Putra**
    """)

with col2:
    st.info("""
    **Isnaini Safitri Nurkartika Putri**
    """)

st.divider()

# ==================================================
# FOOTER
# ==================================================

st.caption(
    "Data Mining Project | Universitas Negeri Surabaya | 2026"
)