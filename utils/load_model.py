from tensorflow.keras.models import load_model
import streamlit as st
import os

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

@st.cache_resource
def get_model():
    try:
        model = load_model(
            "model/model_terbaik.keras",
            compile=False
        )
        return model
    except Exception as e:
        st.error(str(e))
        raise