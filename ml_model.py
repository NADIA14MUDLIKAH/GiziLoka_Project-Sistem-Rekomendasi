import pandas as pd
from sklearn.cluster import KMeans

def get_nutrition_cluster(df_akg, user_akg_dict):
    """
    Menggunakan K-Means Clustering untuk mengelompokkan kebutuhan nutrisi.
    K = 3 (Kebutuhan Rendah, Sedang, Tinggi).
    """
    features = ['energi_kkal', 'protein_g', 'lemak_total_g', 'karbohidrat_g', 'serat_g', 'natrium_mg']
    X = df_akg[features].fillna(0)

    # Inisialisasi & Fit Model (Offline Runtime)
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    df_akg['cluster'] = kmeans.fit_predict(X)

    # Identifikasi level cluster berdasarkan rata-rata energi per cluster
    cluster_means = df_akg.groupby('cluster')['energi_kkal'].mean().sort_values()
    label_map = {
        cluster_means.index[0]: "Kebutuhan Rendah",
        cluster_means.index[1]: "Kebutuhan Sedang",
        cluster_means.index[2]: "Kebutuhan Tinggi"
    }

    # Prediksi cluster untuk user
    user_df = pd.DataFrame([user_akg_dict])[features]
    user_cluster = kmeans.predict(user_df)[0]
    
    return label_map[user_cluster]