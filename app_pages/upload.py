# =========================================================
# File: pages/upload.py (Final)
# Berisi kode untuk halaman unggah data.
# =========================================================

import streamlit as st
from modules import logic
import pandas as pd
import os

def show():
    """Menampilkan konten untuk halaman unggah data."""
    st.title("📁 Unggah Data CSV")
    st.write("Silakan unggah dua file data historis dalam format CSV: satu untuk data training dan satu untuk data testing.")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Data Training (Tahun 2024)")
        uploaded_file_training = st.file_uploader(
            "Pilih file untuk data training",
            type=["csv"],
            key="file_training"
        )

    with col2:
        st.subheader("Data Testing (Tahun 2025)")
        uploaded_file_testing = st.file_uploader(
            "Pilih file untuk data testing",
            type=["csv"],
            key="file_testing"
        )
    
    st.markdown("---")

    if uploaded_file_training and uploaded_file_testing:
        if st.button("Proses dan Simpan Data"):
            try:
                # Memanggil fungsi logika untuk membersihkan data
                df_training, df_testing = logic.extract_and_clean_data(uploaded_file_training, uploaded_file_testing)
                
                # Menyimpan DataFrame ke session state
                st.session_state.df_training = df_training
                st.session_state.df_testing = df_testing

                st.success("Data berhasil diproses dan disimpan!")
                st.balloons()
                
                # Navigasi ke halaman berikutnya
                st.session_state.page = 'data_analysis'
                st.rerun()

            except Exception as e:
                st.error(f"Terjadi kesalahan saat memproses data: {e}")
