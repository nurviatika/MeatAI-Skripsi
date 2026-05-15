import streamlit as st
from PIL import Image

icon = Image.open("assets/meat.png")
st.set_page_config(
    page_title="MeatAI",
    page_icon=icon,
    layout="wide",
    initial_sidebar_state="collapsed"
)

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.markdown(
    """
    <a href="./" target="_self" class="logo-link">
        <div class="logo-text">MeatAI</div>
    </a>
    """,
    unsafe_allow_html=True
)

image = st.session_state.get("result_image")
label = st.session_state.get("result_label")
confidence = st.session_state.get("result_confidence")

if image is None:
    st.warning("Belum ada gambar yang dianalisis.")
    st.stop()

st.markdown("# Hasil Klasifikasi")
col1, col2 = st.columns([1, 2])

with col1:
    st.image(image, width=300)
    
with col2:
    st.success(f"Kategori: **{label}**")
    st.metric(
        "Akurasi",
        f"{confidence:.2f}%"
    )
    st.progress(min(int(confidence), 100))
    if st.button(
        "Analisis Lagi",
        use_container_width=True
    ):
        st.switch_page("pages/prediksi.py")