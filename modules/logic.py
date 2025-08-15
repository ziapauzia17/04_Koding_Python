# =========================================================
# File: modules/logic.py (Versi Bersih + Debug)
# Berisi logika inti untuk pemrosesan data dan model.
# =========================================================

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score, mean_squared_error

# --- IMPOR FUNGSI DEBUG DI SINI ---
from modules.debug_utils import print_debug_results

def extract_and_clean_data(file_training, file_testing):
    """
    Mengambil file CSV, membersihkan data, dan mengonversinya ke format yang siap diproses.
    """
    try:
        # Membaca data training dari file CSV secara mentah
        df_training_raw = pd.read_csv(file_training, encoding='utf-8', header=None, skipinitialspace=True)
        
        # Mencari baris yang berisi nama bulan
        month_names_training = df_training_raw.iloc[3, 1:13].values
        passenger_values_training = df_training_raw.iloc[4, 1:13].values
        
        # Membentuk DataFrame training
        df_training = pd.DataFrame({
            'Bulan': month_names_training,
            'Jumlah Penumpang': passenger_values_training
        })
        
        # Membersihkan data dan mengonversi ke tipe numerik
        df_training['Jumlah Penumpang'] = pd.to_numeric(
            df_training['Jumlah Penumpang'].replace('-', np.nan), errors='coerce'
        ).fillna(0).astype(int)
        df_training['Bulan ke-n'] = np.arange(1, len(df_training) + 1)
        df_training = df_training.dropna()
        df_training = df_training.reset_index(drop=True)

        # Membaca data testing dari file CSV
        df_testing_raw = pd.read_csv(file_testing, encoding='utf-8', header=None, skipinitialspace=True)
        
        # Mengambil nama-nama bulan dari baris 4 (indeks 3) dan data penumpang dari baris 5 (indeks 4)
        month_names_test = df_testing_raw.iloc[3, 1:13].values
        passenger_values_test = df_testing_raw.iloc[4, 1:13].values
        
        # Membentuk DataFrame testing
        df_testing = pd.DataFrame({
            'Bulan': month_names_test,
            'Jumlah Penumpang': passenger_values_test
        })
        
        # Membersihkan data testing dan mengonversi ke tipe numerik
        df_testing = df_testing.replace('-', np.nan).dropna()
        df_testing['Jumlah Penumpang'] = pd.to_numeric(
            df_testing['Jumlah Penumpang'], errors='coerce'
        ).fillna(0).astype(int)
        
        # Menambahkan kolom bulan ke-n untuk data testing
        start_month_test = len(df_training) + 1
        df_testing['Bulan ke-n'] = np.arange(start_month_test, start_month_test + len(df_testing))
        df_testing = df_testing.reset_index(drop=True)

        return df_training, df_testing

    except Exception as e:
        raise Exception(f"Gagal memuat atau membersihkan data: {e}. Periksa kembali format file CSV Anda.")

def prepare_data_for_modeling(df):
    """
    Menyiapkan data dengan menambahkan kolom X^2, Y^2, dan XY untuk regresi.
    """
    df_prepared = df.copy()
    df_prepared['X^2'] = df_prepared['Bulan ke-n'] ** 2
    df_prepared['Y^2'] = df_prepared['Jumlah Penumpang'] ** 2
    df_prepared['XY'] = df_prepared['Bulan ke-n'] * df_prepared['Jumlah Penumpang']
    return df_prepared

def build_model_and_predict(df_training, df_testing):
    """
    Membangun model regresi linier, membuat prediksi, dan menghitung metrik.
    """
    # Membangun model
    X_training = df_training['Bulan ke-n'].values.reshape(-1, 1)
    y_training = df_training['Jumlah Penumpang'].values
    model = LinearRegression()
    model.fit(X_training, y_training)

    # Prediksi untuk data training
    y_pred_training = model.predict(X_training)
    metrics_training = calculate_metrics(y_training, y_pred_training)

    # Prediksi untuk data testing
    X_testing = df_testing['Bulan ke-n'].values.reshape(-1, 1)
    y_testing = df_testing['Jumlah Penumpang'].values
    y_pred_testing = model.predict(X_testing)
    metrics_testing = calculate_metrics(y_testing, y_pred_testing)

    results = {
        'model': model,
        'y_pred_training': y_pred_training,
        'y_pred_testing': y_pred_testing,
        'metrics_training': metrics_training,
        'metrics_testing': metrics_testing
    }
    
    # --- PANGGIL FUNGSI DEBUG DI SINI ---
    print_debug_results(results)

    return results

def calculate_metrics(y_aktual, y_prediksi):
    """
    Menghitung metrik evaluasi model.
    """
    mae = mean_absolute_error(y_aktual, y_prediksi)
    mse = mean_squared_error(y_aktual, y_prediksi)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_aktual, y_prediksi)

    # Menghitung MAPE secara manual untuk menghindari divide by zero
    mape = np.mean(np.abs((y_aktual - y_prediksi) / y_aktual)) * 100
    
    return {
        'mae': mae,
        'mse': mse,
        'rmse': rmse,
        'mape': mape,
        'r2': r2
    }
