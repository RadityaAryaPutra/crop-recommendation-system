import streamlit as st

# ==================================================
# HEADER
# ==================================================

st.title("📊 Visualization & Analysis Results")

st.markdown("""
Halaman ini menampilkan hasil Exploratory Data Analysis (EDA),
evaluasi model Random Forest, serta hasil clustering menggunakan K-Means.
""")

st.divider()

# ==================================================
# DATASET VISUALIZATION
# ==================================================

st.header("📈 Dataset Visualization")

col1, col2 = st.columns(2)

with col1:

    st.image(
        "assets/histogram.png",
        use_container_width=True
    )

    st.caption(
        "Histogram distribusi nilai pada setiap fitur dataset."
    )

with col2:

    st.image(
        "assets/boxplot.png",
        use_container_width=True
    )

    st.caption(
        "Boxplot untuk mendeteksi outlier pada data."
    )

st.divider()

st.image(
    "assets/heatmap.png",
    use_container_width=True
)

st.caption(
    "Heatmap korelasi antar fitur numerik dalam dataset."
)

st.divider()

# ==================================================
# RANDOM FOREST
# ==================================================

st.header("🌾 Random Forest Classification")

col1, col2 = st.columns(2)

with col1:

    st.image(
        "assets/confusion_matrix.png",
        use_container_width=True
    )

    st.caption(
        "Confusion Matrix untuk mengevaluasi performa model klasifikasi."
    )

with col2:

    st.image(
        "assets/feature_importance.png",
        use_container_width=True
    )

    st.caption(
        "Feature Importance menunjukkan fitur yang paling berpengaruh."
    )

st.divider()

st.success("""
Random Forest menghasilkan akurasi sebesar **99.32%**
dalam memprediksi jenis tanaman berdasarkan kondisi tanah
dan lingkungan.
""")

st.divider()

# ==================================================
# K-MEANS
# ==================================================

st.header("📊 K-Means Clustering")

col1, col2 = st.columns(2)

with col1:

    st.image(
        "assets/elbow_method.png",
        use_container_width=True
    )

    st.caption(
        "Elbow Method digunakan untuk menentukan jumlah cluster optimal."
    )

with col2:

    st.image(
        "assets/cluster_visualization.png",
        use_container_width=True
    )

    st.caption(
        "Visualisasi hasil pengelompokan data menggunakan K-Means."
    )

st.divider()

st.info("""
K-Means menghasilkan **22 cluster**
dengan:

• Silhouette Score : 0.3873

• Davies-Bouldin Index : 0.9889
""")

st.divider()

# ==================================================
# CONCLUSION
# ==================================================

st.header("📌 Conclusion")

st.success("""
Berdasarkan hasil analisis:

- Dataset memiliki pola yang jelas untuk proses klasifikasi.

- Random Forest memberikan performa yang sangat tinggi
dengan akurasi 99.32%.

- K-Means berhasil mengelompokkan data menjadi 22 cluster
berdasarkan karakteristik yang serupa.

- Model yang dibangun dapat digunakan sebagai sistem
rekomendasi tanaman berbasis Machine Learning.
""")