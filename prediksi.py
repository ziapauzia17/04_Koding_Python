# =========================================================
# File Utama: prediksi.py (Versi Bersih)
# File ini menjalankan seluruh aplikasi Streamlit.
# =========================================================

import streamlit as st
import os

# Mengimpor modul dan halaman
from modules import ui
from app_pages import upload, data_analysis, modeling_evaluation, deployment

# --- Konfigurasi Awal Streamlit ---
st.set_page_config(
    page_title="Prediksi Penumpang KA",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Inisialisasi State Aplikasi ---
if 'df_training' not in st.session_state:
    st.session_state.df_training = None
if 'df_testing' not in st.session_state:
    st.session_state.df_testing = None
if 'page' not in st.session_state:
    st.session_state.page = 'upload'
if 'model_results' not in st.session_state:
    st.session_state.model_results = None

# --- Main App Logic ---
ui.create_header()
ui.create_sidebar_menu()

with st.container():
    if st.session_state.page == 'upload':
        upload.show()
    elif st.session_state.page == 'data_analysis':
        data_analysis.show()
    elif st.session_state.page == 'modeling_evaluation':
        modeling_evaluation.show()
    elif st.session_state.page == 'deployment':
        deployment.show()
    else:
        upload.show()

ui.create_footer()
