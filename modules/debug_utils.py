import numpy as np

def print_debug_results(results):
    """
    Menampilkan hasil perhitungan regresi dan evaluasi model ke terminal
    untuk tujuan debug dan verifikasi.
    """
    print("\n============================================")
    print("             ANALISIS REGRESI LINIER        ")
    print("      (Output Debug dari Aplikasi Streamlit)  ")
    print("============================================")

    model = results['model']
    print(f"Koefisien Intersep (a)    : {model.intercept_:.4f}")
    print(f"Koefisien Kemiringan (b)  : {model.coef_[0]:.4f}")
    print(f"Persamaan Regresi         : Y' = {model.intercept_:.4f} + {model.coef_[0]:.4f} X")
    
    print("\n" + "="*50)
    print("     EVALUASI PADA DATA TRAINING (2024)     ")
    print("="*50)

    metrics_training = results['metrics_training']
    y_pred_training = results['y_pred_training']
    print(f"Prediksi untuk 12 Bulan (Y'):\n{y_pred_training.round(2)}")
    print(f"\nMean Absolute Error (MAE)   : {metrics_training['mae']:.2f}")
    print(f"Mean Absolute % Error (MAPE): {metrics_training['mape']:.2f}%")
    print(f"Root Mean Squared Error (RMSE): {metrics_training['rmse']:.2f}")
    print(f"R-squared (R²)              : {metrics_training['r2']:.4f}")

    print("\n" + "="*50)
    print("      EVALUASI PADA DATA TESTING (2025)     ")
    print("="*50)

    metrics_testing = results['metrics_testing']
    y_pred_testing = results['y_pred_testing']
    print(f"Prediksi untuk 5 Bulan (Y'):\n{y_pred_testing.round(2)}")
    print(f"\nMean Absolute Error (MAE)   : {metrics_testing['mae']:.2f}")
    print(f"Mean Absolute % Error (MAPE): {metrics_testing['mape']:.2f}%")
    print(f"Root Mean Squared Error (RMSE): {metrics_testing['rmse']:.2f}")
    print(f"R-squared (R²)              : {metrics_testing['r2']:.4f}")
