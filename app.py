import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from datetime import datetime

# MUST be the first Streamlit command
st.set_page_config(
    page_title="Inventory Risk Prediction",
    page_icon="📦",
    layout="wide"
)

MODEL_PATH = "best_inventory_model.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

try:
    model = load_model()
except Exception as e:
    st.error(f"Could not load the saved model: {e}")
    st.stop()
