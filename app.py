import streamlit as st
from PIL import Image

@st.cache_data
def load_svg(svg_file):
    with open(svg_file, "r", encoding="utf-8") as f:
        return f.read()

icon = Image.open("assets/meat.png")
st.set_page_config(
    page_title="MeatAI",
    page_icon=icon,
    layout="wide",
    initial_sidebar_state="collapsed"
)

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

upload_icon = load_svg("assets/Icon-doc.svg")
process_icon = load_svg("assets/icon-AI.svg")
classify_icon = load_svg("assets/icon-model.svg")
result_icon = load_svg("assets/icon-hasil.svg")

st.markdown(
    """
    <div class="logo-text">MeatAI</div>
    """,
    unsafe_allow_html=True
)

col1, col2 = st.columns([1.05, 1], gap="large")

with col1:
    st.markdown(
        """
        <div class="hero-title">
            Deteksi Daging Menggunakan Artificial Intelligence
        </div>
        <div class="hero-description">
            Identifikasi khusus untuk daging Sapi dan Babi menggunakan teknologi
            Computer Vision terbaru.
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("Mulai Prediksi"):
        st.switch_page("pages/prediksi.py")

with col2:
    st.markdown('<div class="hero-image-wrapper">', unsafe_allow_html=True)
    st.image(
        "assets/image-heroo.webp",
        use_container_width=True
    )
    st.markdown('</div>', unsafe_allow_html=True)

_, center_col, _ = st.columns([1, 2, 1])
with center_col:
    st.markdown(
        """
        <div class="section-title">
            Cara Kerja
        </div>
        """,
        unsafe_allow_html=True
    )

c1, c2, c3, c4 = st.columns(4, gap="medium")

with c1:
    st.markdown(f"""
    <div class="feature-card">
        <div class="feature-icon">{upload_icon}</div>
        <div class="feature-title">1. Upload Gambar</div>
        <div class="feature-desc">Unggah foto potongan daging yang ingin dianalisis.</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="feature-card">
        <div class="feature-icon">{process_icon}</div>
        <div class="feature-title">2. AI Memproses</div>
        <div class="feature-desc">Algoritma cerdas kami memindai tekstur dan serat.</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="feature-card">
        <div class="feature-icon">{classify_icon}</div>
        <div class="feature-title">3. Klasifikasi Model</div>
        <div class="feature-desc">Model melakukan perbandingan dengan ribuan dataset Sapi dan Babi.</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="feature-card">
        <div class="feature-icon">{result_icon}</div>
        <div class="feature-title">4. Hasil Prediksi</div>
        <div class="feature-desc">Dapatkan hasil klasifikasi dan tingkat kepercayaan.</div>
    </div>
    """, unsafe_allow_html=True)