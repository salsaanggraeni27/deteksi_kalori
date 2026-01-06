import streamlit as st
from PIL import Image
from detect import detect_food

# =======================
# KONFIGURASI HALAMAN
# =======================
st.set_page_config(
    page_title="FoodCal - Deteksi Kalori Makanan",
    page_icon="🍽️",
    layout="wide"
)

# =======================
# HILANGKAN SIDEBAR
# =======================
st.markdown("""
<style>
[data-testid="stSidebar"] {display: none;}
</style>
""", unsafe_allow_html=True)

# =======================
# STYLE CSS
# =======================
st.markdown("""
<style>
.main-title {
    font-size: 52px;
    font-weight: bold;
    text-align: center;
    color: #FF6F00;
}
.sub-title {
    text-align: center;
    font-size: 18px;
    color: #555;
    margin-bottom: 30px;
}
.card {
    background-color: #ffffff;
    padding: 30px;
    border-radius: 18px;
    box-shadow: 0px 6px 25px rgba(0,0,0,0.1);
    text-align: center;
}
.result-value {
    font-size: 34px;
    font-weight: bold;
    color: #2E7D32;
}
</style>
""", unsafe_allow_html=True)

# =======================
# HEADER
# =======================
st.markdown("<div class='main-title'>🍽️ FoodCal</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='sub-title'>Deteksi Kalori Makanan dari Foto Menggunakan Artificial Intelligence</div>",
    unsafe_allow_html=True
)

st.divider()

# =======================
# UPLOAD GAMBAR
# =======================
uploaded_file = st.file_uploader(
    "📸 Upload Foto Makanan",
    type=["jpg", "jpeg", "png"]
)

st.divider()

# =======================
# KONTEN UTAMA
# =======================
col1, col2 = st.columns([1.4, 1])

# --------- KOLOM GAMBAR ----------
with col1:
    st.subheader("🖼️ Hasil Deteksi Bounding Box")

    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")

        with st.spinner("Mendeteksi makanan dan menghitung kalori..."):
            detected_image, detections, total_kalori = detect_food(image.copy())

        st.image(
            detected_image,
            caption="Bounding Box Hijau + Kalori per Makanan",
            use_column_width=True
        )
    else:
        st.info("Silakan upload foto makanan terlebih dahulu.")

# --------- KOLOM HASIL ----------
with col2:
    st.subheader("📊 Hasil Analisis")

    if uploaded_file:
        if st.button("🔍 Hitung Total Kalori", use_container_width=True):
            st.markdown(f"""
            <div class="card">
                <h3>Total Kalori</h3>
                <p class="result-value">{total_kalori} kkal</p>
                <p>Jumlah Objek Terdeteksi: {len(detections)}</p>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("### 📋 Detail Makanan")
            for d in detections:
                st.write(
                    f"- **{d['label'].capitalize()}** | "
                    f"Kalori: {d['calorie']} kkal | "
                    f"Confidence: {d['confidence']*100:.2f}%"
                )
    else:
        st.warning("Upload gambar terlebih dahulu.")

# =======================
# FOOTER
# =======================
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(
    "<center>© 2026 FoodCal | Project Kecerdasan Buatan</center>",
    unsafe_allow_html=True
)
