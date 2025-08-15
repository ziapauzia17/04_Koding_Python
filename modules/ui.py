# =========================================================
# File: modules/ui.py (Versi Bersih)
# Berisi komponen antarmuka pengguna yang dapat digunakan kembali.
# =========================================================

import streamlit as st

def create_header():
    """Membuat header aplikasi."""
    st.markdown(
        """
        <div style="background-color:#e0e0e0; padding:10px; border-radius:10px; text-align:center; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);">
            <h1 style="color:#007acc; font-family: 'Segoe UI', sans-serif; font-weight: bold; font-size: 28px;">
                🚆 Aplikasi Prediksi Jumlah Penumpang Kereta Api dengan Algoritma Regresi Linier Sederhana
            </h1>
        </div>
        """,
        unsafe_allow_html=True
    )

def create_footer():
    """Membuat footer aplikasi."""
    st.markdown(
        """
        <style>
        .footer {
            position: fixed;
            left: 0;
            bottom: 0;
            width: 100%;
            background-color: #e0e0e0;
            color: #444;
            text-align: center;
            padding: 8px;
            font-family: 'Segoe UI', sans-serif;
            font-size: 12px;
            border-top: 1px solid #c0c0c0;
            box-shadow: 0 -4px 6px rgba(0, 0, 0, 0.1);
            z-index: 999;
        }
        </style>
        <div class="footer">
            <p>© 2025 - Skripsi Zia Pauzia. All Rights Reserved. Versi 1.0</p>
        </div>
        """,
        unsafe_allow_html=True
    )

def create_sidebar_menu():
    """Membuat menu navigasi sidebar secara manual."""
    st.sidebar.markdown(
        """
        <div style="background-color:#d0d0d0; padding:15px; border-radius:10px; text-align:center;">
            <h2 style="color:#333; font-size:18px; font-weight:bold;">Navigasi Tahapan</h2>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.sidebar.markdown("---")
    
    data_uploaded = st.session_state.df_training is not None and st.session_state.df_testing is not None
    if not data_uploaded:
        st.sidebar.info("Mohon unggah file data untuk memulai.")
    else:
        st.sidebar.success("✅ Data berhasil dimuat.")

    if st.sidebar.button("📁 Unggah Data CSV", key="btn_upload", disabled=False):
        st.session_state.page = 'upload'
    if st.sidebar.button("📊 Analisis Data", key="btn_analysis", disabled=not data_uploaded):
        st.session_state.page = 'data_analysis'
    if st.sidebar.button("📈 Modeling & Evaluasi", key="btn_modeling", disabled=not data_uploaded):
        st.session_state.page = 'modeling_evaluation'
    if st.sidebar.button("🚀 Deployment", key="btn_deployment", disabled=not data_uploaded):
        st.session_state.page = 'deployment'
