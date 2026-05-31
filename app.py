from flask import Flask, render_template, request
import pandas as pd
import json

# Import custom modules
from preprocessing import get_age_phase, get_akg_user, preprocess_data, filter_foods
from nutrition_status import evaluate_balita, evaluate_lansia
from ml_model import get_nutrition_cluster
from recommender import recommend_food

app = Flask(__name__)

# Load Dataset
try:
    df_akg = pd.read_csv('data/akg.csv')
    df_makanan = pd.read_csv('data/makanan.csv')
except Exception as e:
    print("Error loading datasets. Pastikan akg.csv dan makanan.csv ada di folder data/.")

@app.route('/', methods=['GET', 'POST'])
def index():
    # Jika baru membuka web (metode GET)
    if request.method == 'GET':
        return render_template('index.html')

    # Jika tombol "Proses Data" ditekan (metode POST)
    umur_tahun = int(request.form.get('umur_tahun', 0))
    umur_bulan = int(request.form.get('umur_bulan', 0))
    jenis_kelamin = request.form.get('jenis_kelamin')
    berat_badan = float(request.form.get('berat_badan', 0))
    tinggi_badan = float(request.form.get('tinggi_badan', 0))

    fase_usia = get_age_phase(umur_tahun, umur_bulan)

    if fase_usia == "tidak_didukung":
        return render_template('index.html', error="Sistem hanya mendukung Balita (0-5 Tahun) dan Lansia (>= 60 Tahun).")

    if fase_usia in ["asi_eksklusif", "mpasi", "balita"]:
        status_gizi = evaluate_balita(umur_tahun * 12 + umur_bulan, berat_badan, tinggi_badan)
    else:
        status_gizi = evaluate_lansia(berat_badan, tinggi_badan)

    user_akg = get_akg_user(umur_tahun, umur_bulan, jenis_kelamin, df_akg)
    if not user_akg:
        return render_template('index.html', error="Data AKG untuk kelompok umur ini tidak ditemukan.")
    
    df_food_scaled, scaler = preprocess_data(df_makanan.copy())
    
    features = ['energi_kkal', 'protein_g', 'lemak_total_g', 'karbohidrat_g', 'serat_g', 'natrium_mg']
    user_vector_raw = pd.DataFrame([user_akg])[features]
    user_vector_scaled = scaler.transform(user_vector_raw)[0]

    cluster_label = get_nutrition_cluster(df_akg.copy(), user_akg)

    if fase_usia == "asi_eksklusif":
        rekomendasi = []
        pesan_edukasi = "ASI eksklusif direkomendasikan pada 6 bulan pertama kehidupan sesuai anjuran kesehatan. Tidak ada rekomendasi makanan padat."
    else:
        pesan_edukasi = None
        df_food_filtered_raw = filter_foods(df_makanan.copy(), fase_usia)
        filtered_indices = df_food_filtered_raw.index
        df_food_filtered_scaled = df_food_scaled.loc[filtered_indices]
        rekomendasi = recommend_food(user_vector_scaled, df_food_filtered_scaled, df_food_filtered_raw)

    user_info = {
        "umur_tahun": umur_tahun,
        "umur_bulan": umur_bulan,
        "jenis_kelamin": jenis_kelamin,
        "berat_badan": berat_badan,   # <--- Tambahan baru
        "tinggi_badan": tinggi_badan, # <--- Tambahan baru
        "fase_usia": fase_usia.replace("_", " ").title(),
        "status_gizi": status_gizi,
        "cluster_label": cluster_label
    }

    chart_data = json.dumps(user_akg)

    return render_template('index.html', 
                           user=user_info, 
                           akg=user_akg, 
                           rekomendasi=rekomendasi, 
                           pesan_edukasi=pesan_edukasi,
                           chart_data=chart_data)

if __name__ == '__main__':
    app.run(debug=True)