# =========================================================
# File: baca_debug.py
# Digunakan untuk menguji fungsi pemrosesan data secara terpisah
# dan menampilkan hasilnya dalam format yang rapi.
# =========================================================

import pandas as pd
import os
from modules.logic import extract_and_clean_data

# Jalur (path) ke file CSV Anda
path_training = os.path.join('data', 'penumpang_2024.csv')
path_testing = os.path.join('data', 'penumpang_2025.csv')

def run_debug():
    """Menjalankan fungsi ekstrak data dan menampilkan hasilnya."""
    print("Mencoba membaca dan membersihkan file CSV...")
    
    # Membuka file dalam mode binary untuk disimulasikan sebagai file yang diunggah
    try:
        with open(path_training, 'rb') as file_training, open(path_testing, 'rb') as file_testing:
            # Memanggil fungsi logika
            df_training, df_testing = extract_and_clean_data(file_training, file_testing)
            
            print("\n=============================================")
            print("✅ Berhasil! Data berhasil diproses.")
            print("=============================================")
            
            # Menampilkan data training dalam format tabel
            print("\n--- Data Training (Tahun 2024) ---")
            print("Tabel Data Jumlah Penumpang 2024")
            print(df_training[['Bulan', 'Jumlah Penumpang']].to_string(index=False))
            print("-" * 35)
            print(f"Σ\t\t\t {df_training['Jumlah Penumpang'].sum():,.0f}")
            
            # Menampilkan data testing dalam format tabel
            print("\n--- Data Testing (Tahun 2025) ---")
            print("Tabel Data Jumlah Penumpang 2025")
            print(df_testing[['Bulan ke-n', 'Bulan', 'Jumlah Penumpang']].to_string(index=False))
            print("-" * 45)
            print(f"Jumlah\t\t\t {df_testing['Jumlah Penumpang'].sum():,.0f}")

    except FileNotFoundError:
        print(f"❌ Error: File tidak ditemukan.")
        print(f"Pastikan file berada di jalur berikut: {path_training} dan {path_testing}")
    except Exception as e:
        print(f"❌ Terjadi kesalahan saat memproses data:")
        print(e)

if __name__ == "__main__":
    run_debug()
