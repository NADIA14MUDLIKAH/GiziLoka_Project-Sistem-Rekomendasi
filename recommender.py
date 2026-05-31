import random
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def recommend_food(user_vector, df_food_scaled, df_food_raw, top_n=5):
    """
    Menghitung kesesuaian menggunakan Cosine Similarity.
    Mengambil Top 20, lalu randomisasi 5 agar hasil variatif.
    """
    if df_food_scaled.empty:
        return []

    # Hitung Cosine Similarity
    food_matrix = df_food_scaled.values
    sim_scores = cosine_similarity(user_vector.reshape(1, -1), food_matrix).flatten()

    # Gabungkan score ke dataframe raw untuk ditampilkan
    df_result = df_food_raw.copy()
    df_result['similarity_score'] = np.round(sim_scores * 100, 2) # Dalam bentuk persen

    # Sorting Top 20
    df_top_20 = df_result.sort_values(by='similarity_score', ascending=False).head(20)

    # Ambil random n sampel untuk variasi, lalu urutkan ulang berdasarkan score tertinggi
    n_sample = min(top_n, len(df_top_20))
    df_top_5 = df_top_20.sample(n=n_sample).sort_values(by='similarity_score', ascending=False)

    # Format output ke list of dictionaries
    return df_top_5.to_dict(orient='records')