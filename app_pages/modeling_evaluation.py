# =========================================================
# File: app_pages/modeling_evaluation.py (Final + Deskriptif)
# Berisi kode untuk halaman Modeling dan Evaluation yang digabungkan,
# kini dengan teks deskriptif untuk setiap metrik.
# =========================================================

import streamlit as st
import numpy as np
from modules import logic
import pandas as pd

def show():
    """Menampilkan konten untuk halaman Modeling dan Evaluation."""
    st.title("📈 Modeling & Evaluasi")
    st.write("Model regresi linier sederhana dibangun dan dievaluasi untuk mengukur performanya.")

    if st.session_state.df_training is not None and st.session_state.df_testing is not None:
        try:
            # Membangun model dan membuat prediksi
            results = logic.build_model_and_predict(st.session_state.df_training, st.session_state.df_testing)
            st.session_state.model_results = results # Menyimpan hasil ke state

            model = results['model']
            
            st.success("Model regresi linier berhasil dibangun.")
            st.write("Model ini menggunakan persamaan berikut untuk memprediksi jumlah penumpang.")

            st.markdown("### Persamaan Model")
            st.latex(f'Y = {model.intercept_:.2f} + {model.coef_[0]:.2f} \\cdot X')
            
            st.write(
                """
                Di mana:
                - `Y` adalah prediksi jumlah penumpang
                - `X` adalah urutan bulan ke-n (variabel bebas)
                """
            )

            st.markdown("---")
            st.subheader("📉 Evaluasi Model")
            st.write("Evaluasi model dilakukan untuk mengetahui seberapa baik model dapat memprediksi data, baik pada data yang sudah dilatih maupun data baru.")

            # Ambil metrik untuk data training
            metrics_training = results['metrics_training']
            
            st.markdown("### Metrik Evaluasi Model (Data Training)")
            st.write("Metrik ini menunjukkan performa model pada data yang sudah digunakannya untuk belajar (tahun 2024).")
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="MAE (Mean Absolute Error)", value=f"{metrics_training['mae']:.2f}")
                st.write("Mengukur rata-rata dari selisih absolut antara nilai aktual dan prediksi. Nilai yang lebih kecil menunjukkan performa yang lebih baik.")
                st.markdown("---")
                st.metric(label="R² (Koefisien Determinasi)", value=f"{metrics_training['r2']:.4f}")
                st.write("Mengukur proporsi variasi data yang dapat dijelaskan oleh model. Nilai mendekati 1 (satu) menunjukkan model yang sangat baik dalam menjelaskan data.")
            with col2:
                if np.any(np.isclose(results['y_pred_training'], 0)):
                    mape_training = "N/A"
                else:
                    mape_training = f"{metrics_training['mape']:.2f}%"
                st.metric(label="MAPE (Mean Absolute Percentage Error)", value=mape_training)
                st.write("Menghitung rata-rata kesalahan dalam bentuk persentase. Nilai di bawah 10% sering dianggap sebagai peramalan yang sangat akurat.")
                st.markdown("---")
                st.metric(label="RMSE (Root Mean Squared Error)", value=f"{metrics_training['rmse']:.2f}")
                st.write("Akar kuadrat dari MSE, mengembalikan unit kesalahan ke skala yang sama dengan data asli. Berguna untuk mengukur seberapa besar rata-rata kesalahan prediksi dalam unit yang mudah dipahami.")
            
            st.markdown("---")

            # Ambil metrik untuk data testing
            metrics_testing = results['metrics_testing']
            
            st.markdown("### Metrik Evaluasi Model (Data Testing)")
            st.write("Metrik ini menunjukkan seberapa baik model dapat digeneralisasi untuk memprediksi data baru yang belum pernah dilihat sebelumnya (tahun 2025).")
            
            col3, col4 = st.columns(2)
            with col3:
                st.metric(label="MAE (Mean Absolute Error)", value=f"{metrics_testing['mae']:.2f}")
                st.write("Mengukur rata-rata dari selisih absolut antara nilai aktual dan prediksi. Nilai yang lebih kecil menunjukkan performa yang lebih baik.")
                st.markdown("---")
                st.metric(label="R² (Koefisien Determinasi)", value=f"{metrics_testing['r2']:.4f}")
                st.write("Mengukur proporsi variasi data yang dapat dijelaskan oleh model. Nilai negatif, seperti yang terlihat di sini, mengindikasikan bahwa model lebih buruk daripada sekadar memprediksi rata-rata data pada data uji.")
            with col4:
                if np.any(np.isclose(results['y_pred_testing'], 0)):
                    mape_testing = "N/A"
                else:
                    mape_testing = f"{metrics_testing['mape']:.2f}%"
                st.metric(label="MAPE (Mean Absolute Percentage Error)", value=mape_testing)
                st.write("Menghitung rata-rata kesalahan dalam bentuk persentase. Nilai di bawah 10% sering dianggap sebagai peramalan yang sangat akurat.")
                st.markdown("---")
                st.metric(label="RMSE (Root Mean Squared Error)", value=f"{metrics_testing['rmse']:.2f}")
                st.write("Akar kuadrat dari MSE, mengembalikan unit kesalahan ke skala yang sama dengan data asli. Nilai yang lebih kecil menunjukkan performa yang lebih baik.")

        except Exception as e:
            st.error(f"Terjadi kesalahan saat membangun model: {e}")

    else:
        st.warning("Data training dan testing belum diunggah. Silakan unggah data dan jalankan Modeling terlebih dahulu.")
