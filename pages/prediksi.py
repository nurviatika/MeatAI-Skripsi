import streamlit as st
from PIL import Image
from utils.predictor import predict_image
from utils.load_model import get_model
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

with st.spinner("Memuat model..."):
    get_model()

st.markdown(
    """
    <a href="./" target="_self" class="logo-link">
        <div class="logo-text">MeatAI</div>
    </a>
    """,
    unsafe_allow_html=True
)

left, right = st.columns([1, 2])

with left:
   st.markdown(
      '<div class="guide-card">',
      unsafe_allow_html=True
   )
   st.markdown("## Panduan Analisis")
   st.success("Gunakan gambar jelas")
   st.success("Pencahayaan cukup")
   st.success("Fokus pada objek")
   st.success("Hindari blur")
   st.success("Tanpa filter")
   st.markdown(
      '</div>',
      unsafe_allow_html=True
   )

with right:
    st.markdown("## Upload atau Gunakan Kamera")
    tab1, tab2 = st.tabs(["Upload Gambar", "Kamera"])
    image = None

    with tab1:
        uploaded_file = st.file_uploader(
            "Pilih gambar daging",
            type=["jpg", "jpeg", "png"]
        )
        if uploaded_file is not None:
            image = Image.open(uploaded_file)

    with tab2:
        camera_file = st.camera_input("Ambil foto")
        if camera_file is not None:
            image = Image.open(camera_file)

    if image is not None:
        st.markdown("---")
        st.image(image, caption="Preview Gambar", width=300)
        analyze = st.button("Analisis Sekarang", use_container_width=True)
        if analyze:
            with st.spinner("Model sedang menganalisis..."):
                label, confidence = predict_image(image)
                st.session_state["result_image"] = image
                st.session_state["result_label"] = label
                st.session_state["result_confidence"] = confidence
                st.switch_page("pages/result.py")