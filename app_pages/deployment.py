# =========================================================
# File: app_pages/deployment.py (Final + Deskriptif)
# Berisi kode untuk halaman Deployment (Hasil Akhir).
# Kini dengan penjelasan, tabel Y Aktual, dan status akurasi.
# =========================================================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def show():
    """Menampilkan konten untuk halaman Deployment."""
    st.title("🚀 Deployment")
    st.write("Hasil prediksi jumlah penumpang untuk periode mendatang, serta visualisasi dari model yang telah dibangun.")

    if 'df_training' in st.session_state and 'df_testing' in st.session_state and 'model_results' in st.session_state:
        try:
            # Mengambil data dan hasil dari session state
            df_training = st.session_state.df_training
            df_testing = st.session_state.df_testing
            results = st.session_state.model_results

            # Menentukan status akurasi berdasarkan MAPE
            mape_testing = results['metrics_testing']['mape']
            if mape_testing <= 10:
                accuracy_status = "Sangat Akurat (< 10%)"
                status_color = "green"
                status_text = "Berdasarkan nilai MAPE, model ini memiliki tingkat akurasi prediksi yang sangat tinggi. Perbedaan rata-rata antara nilai prediksi dan aktual sangat kecil."
            elif mape_testing <= 20:
                accuracy_status = "Akurat (10% - 20%)"
                status_color = "blue"
                status_text = "Berdasarkan nilai MAPE, model ini memiliki tingkat akurasi prediksi yang akurat. Hasil prediksi model mendekati nilai aktual."
            elif mape_testing <= 50:
                accuracy_status = "Cukup Akurat (20% - 50%)"
                status_color = "orange"
                status_text = "Berdasarkan nilai MAPE, model ini memiliki tingkat akurasi prediksi yang cukup akurat. Namun, ada potensi untuk meningkatkan performa model."
            else:
                accuracy_status = "Tidak Akurat (> 50%)"
                status_color = "red"
                status_text = "Berdasarkan nilai MAPE, model ini memiliki tingkat akurasi prediksi yang rendah dan tidak disarankan untuk digunakan. Diperlukan evaluasi ulang terhadap model atau data yang digunakan."

            st.markdown("---")
            st.subheader("Tingkat Akurasi Model")
            st.write("Metrik MAPE (Mean Absolute Percentage Error) digunakan untuk mengukur tingkat keakuratan prediksi model terhadap data aktual pada periode pengujian.")
            st.markdown(f'<div style="font-size:20px; font-weight:bold; color:white; background-color:{status_color}; padding:10px; border-radius:5px; text-align:center;">Akurasi Prediksi: {accuracy_status}</div>', unsafe_allow_html=True)
            
            # Tabel kategori MAPE
            st.markdown("### Tabel Kategori Persentase Nilai MAPE")
            mape_category_df = pd.DataFrame({
                'Nilai': ['<10%', '10% - 20%', '20% - 50%', '>50%'],
                'Kategori Peramalan': ['Peramalan Sangat Akurat', 'Peramalan Akurat', 'Peramalan Cukup Akurat', 'Peramalan Tidak Akurat']
            })
            st.table(mape_category_df)
            st.write(f"Model ini memiliki nilai MAPE sebesar **{mape_testing:.2f}%** pada data testing, yang termasuk dalam kategori **{accuracy_status}**.")
            st.write(status_text)
            
            st.markdown("---")
            st.subheader("Hasil Prediksi (Data Testing)")
            st.write("Tabel ini menampilkan perbandingan antara jumlah penumpang yang diprediksi model dengan data aktual yang terjadi pada periode Januari hingga Mei 2025. Perbandingan ini menunjukkan seberapa dekat prediksi model dengan kenyataan.")
            
            # Membuat DataFrame untuk hasil prediksi testing, kini dengan Y Aktual
            prediction_df = pd.DataFrame({
                'Bulan ke-n (X)': df_testing['Bulan ke-n'].values,
                'Bulan': df_testing['Bulan'].values,
                'Y Aktual': df_testing['Jumlah Penumpang'].values,
                'Y Prediksi': results['y_pred_testing'].flatten().round(2)
            })

            st.dataframe(prediction_df)

            st.markdown("---")
            st.subheader("Visualisasi Tren dan Prediksi")
            st.write("Grafik di bawah ini memvisualisasikan tren data historis dan perbandingan dengan hasil prediksi. Garis putus-putus menunjukkan tren yang diprediksi oleh model, sedangkan garis solid menunjukkan data aktual.")
            
            # Menggabungkan data aktual dan prediksi untuk visualisasi
            fig, ax = plt.subplots(figsize=(10, 6))
            
            # Plot data aktual training
            ax.plot(df_training['Bulan ke-n'], df_training['Jumlah Penumpang'], marker='o', label='Aktual (2024)', color='blue')
            
            # Plot data aktual testing
            ax.plot(df_testing['Bulan ke-n'], df_testing['Jumlah Penumpang'], marker='x', label='Aktual (2025)', color='green')
            
            # Plot data prediksi training
            ax.plot(df_training['Bulan ke-n'], results['y_pred_training'], linestyle='--', color='red', label='Prediksi Training')
            
            # Plot data prediksi testing
            ax.plot(df_testing['Bulan ke-n'], results['y_pred_testing'], linestyle='--', color='orange', label='Prediksi Testing')
            
            ax.set_title("Grafik Tren dan Prediksi Jumlah Penumpang")
            ax.set_xlabel("Bulan ke-n")
            ax.set_ylabel("Jumlah Penumpang")
            ax.legend()
            ax.grid(True, which='both', linestyle='--', linewidth=0.5)
            st.pyplot(fig)
            
        except Exception as e:
            st.error(f"Terjadi kesalahan saat membuat visualisasi: {e}")
    else:
        st.warning("Data atau model belum tersedia. Silakan unggah data dan jalankan Modeling terlebih dahulu.")
