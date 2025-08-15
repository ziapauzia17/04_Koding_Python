# =========================================================
# File: app_pages/data_analysis.py (Versi Deskriptif)
# Berisi kode untuk halaman Analisis Data yang digabungkan,
# kini dengan teks deskriptif untuk setiap visualisasi.
# =========================================================

import streamlit as st
import matplotlib.pyplot as plt
from modules import logic
import pandas as pd
import numpy as np

def show():
    """Menampilkan konten untuk halaman Analisis Data."""
    st.title("📊 Analisis Data")
    st.write("Visualisasi dan statistik data historis yang digunakan untuk analisis.")

    if st.session_state.df_training is not None and st.session_state.df_testing is not None:
        df_training = st.session_state.df_training
        df_testing = st.session_state.df_testing
        
        st.markdown("---")
        st.subheader("📋 Data Training (Tahun 2024)")
        st.write("Berikut adalah pratinjau data yang digunakan untuk melatih model.")
        st.dataframe(df_training)

        st.markdown("---")
        st.subheader("📋 Data Testing (Tahun 2025)")
        st.write("Berikut adalah pratinjau data yang digunakan untuk menguji model.")
        st.dataframe(df_testing)
        
        st.markdown("---")
        st.subheader("📌 Business Understanding")
        st.markdown(
            """
            <div style="font-size: 16px; line-height: 1.6;">
                <p>Pada tahap ini, aplikasi bertujuan untuk memahami tujuan bisnis dari prediksi jumlah penumpang kereta api. Tujuannya adalah menyediakan alat yang mudah digunakan untuk memproyeksikan tren penumpang agar dapat membantu pengambilan keputusan operasional. Proyek ini mengatasi masalah kurangnya informasi prediktif yang dapat diakses oleh pihak pengelola transportasi, akademisi, dan masyarakat umum.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("---")
        st.subheader("🧹 Data Preparation")
        st.write("Data disiapkan untuk pemodelan regresi linier.")
        df_prepared = logic.prepare_data_for_modeling(df_training)
        st.dataframe(df_prepared)

        st.markdown("---")
        st.subheader("📊 Data Understanding")
        st.write("Analisis awal terhadap data historis untuk memahami karakteristiknya.")
        
        # Penjelasan Statistik Deskriptif
        st.markdown("### 1. Statistik Deskriptif")
        st.write("Tabel di bawah ini menampilkan ringkasan statistik dasar dari data training. Melalui tabel ini, kita dapat melihat sebaran data, nilai rata-rata, standar deviasi, serta nilai minimum dan maksimum, yang memberikan gambaran awal mengenai kualitas dan karakteristik data.")
        st.dataframe(df_training.describe())

        # Penjelasan Grafik Tren
        st.markdown("### 2. Grafik Tren Jumlah Penumpang")
        st.write("Visualisasi ini menunjukkan tren jumlah penumpang kereta api dari bulan ke bulan sepanjang tahun 2024. Melalui grafik ini, kita bisa melihat adanya pola musiman dan fluktuasi, serta tren peningkatan jumlah penumpang yang terjadi menjelang pertengahan dan akhir tahun.")
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(df_training['Bulan ke-n'], df_training['Jumlah Penumpang'], marker='o', linestyle='-')
        ax.set_title("Grafik Tren Jumlah Penumpang (Data Training)")
        ax.set_xlabel("Bulan ke-n")
        ax.set_ylabel("Jumlah Penumpang")
        ax.grid(True)
        st.pyplot(fig)
        
        # Penjelasan Boxplot
        st.markdown("### 3. Visualisasi Boxplot")
        st.write("Boxplot ini memberikan gambaran tentang distribusi data jumlah penumpang. Kotak menunjukkan rentang data di sekitar kuartil pertama dan ketiga, sedangkan garis di tengah adalah median. Dari visualisasi ini, dapat dipastikan bahwa sebaran data cukup merata dan tidak ditemukan nilai-nilai anomali (outlier) yang ekstrem.")
        fig, ax = plt.subplots(figsize=(10, 6))
        df_training.boxplot(column='Jumlah Penumpang', ax=ax)
        ax.set_title("Boxplot Distribusi Jumlah Penumpang")
        ax.set_ylabel("Jumlah Penumpang")
        st.pyplot(fig)
        
        # Penjelasan Korelasi
        st.markdown("### 4. Korelasi Linier")
        st.write("Korelasi mengukur kekuatan dan arah hubungan linier antara dua variabel. Di sini, dihitung korelasi antara variabel `Bulan ke-n` dan `Jumlah Penumpang`.")
        df_corr = df_training[['Bulan ke-n', 'Jumlah Penumpang']]
        corr_val = df_corr.corr().iloc[0, 1]
        st.write(f"Nilai koefisien korelasi antara bulan dan jumlah penumpang adalah **{corr_val:.4f}**.")
        st.info("Nilai ini, yang mendekati 1, mengindikasikan adanya hubungan linier positif yang sangat kuat antara waktu dan jumlah penumpang. Ini menjadi dasar yang kuat untuk menggunakan model regresi linier sederhana.")

    else:
        st.warning("Data training dan testing belum diunggah. Silakan unggah data terlebih dahulu.")
