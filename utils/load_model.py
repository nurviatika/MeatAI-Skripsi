from tensorflow.keras.models import load_model
import streamlit as st
import os

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

@st.cache_resource
def get_model():
    model = load_model(
        "model/model_new_final30.keras",
        compile=False
    )
    return model