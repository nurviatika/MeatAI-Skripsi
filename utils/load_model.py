from tensorflow.keras.models import load_model
import streamlit as st
import os

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

@st.cache_resource
def get_model():
   model = load_model("model/model_terbaik30_rl0.0001.keras")
   return model