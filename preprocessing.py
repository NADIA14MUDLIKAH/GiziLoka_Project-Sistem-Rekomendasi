import pandas as pd
from sklearn.preprocessing import MinMaxScaler

def get_age_phase(umur_tahun, umur_bulan):
    """Menentukan fase usia pengguna."""
    total_bulan = (umur_tahun * 12) + umur_bulan
    if total_bulan <= 5:
        return "asi_eksklusif"
    elif total_bulan <= 11:
        return "mpasi"
    elif total_bulan <= 60:
        return "balita"
    elif umur_tahun >= 60:
        return "lansia"
    else:
        return "tidak_didukung"

def get_akg_user(umur_tahun, umur_bulan, jk, df_akg):
    """Mencari data AKG terdekat berdasarkan usia dan jenis kelamin."""
    total_bulan = (umur_tahun * 12) + umur_bulan
    kelompok = ""
    
    if total_bulan <= 5: kelompok = "0-5 bulan"
    elif total_bulan <= 11: kelompok = "6-11 bulan"
    elif 12 <= total_bulan <= 35: kelompok = "1-3 tahun"
    elif 36 <= total_bulan <= 71: kelompok = "4-6 tahun"
    elif umur_tahun >= 60 and umur_tahun <= 80: kelompok = "65-80 tahun"
    elif umur_tahun > 80: kelompok = "80+ tahun"

    # Filter jenis kelamin jika spesifik (balita awal biasanya disatukan sebagai "Bayi" di AKG)
    akg_filtered = df_akg[df_akg['kelompok_umur'] == kelompok]
    if "Laki-laki" in akg_filtered['jenis_kelamin'].values and jk == "Laki-laki":
        akg_filtered = akg_filtered[akg_filtered['jenis_kelamin'] == "Laki-laki"]
    elif "Perempuan" in akg_filtered['jenis_kelamin'].values and jk == "Perempuan":
        akg_filtered = akg_filtered[akg_filtered['jenis_kelamin'] == "Perempuan"]
        
    if not akg_filtered.empty:
        return akg_filtered.iloc[0].to_dict()
    return None

def preprocess_data(df):
    """Preprocessing runtime: Handle missing values dan Normalisasi."""
    features = ['energi_kkal', 'protein_g', 'lemak_total_g', 'karbohidrat_g', 'serat_g', 'natrium_mg']
    
    # Fill missing values dengan 0 atau median
    df[features] = df[features].apply(pd.to_numeric, errors='coerce').fillna(0)
    
    # Normalisasi menggunakan MinMaxScaler
    scaler = MinMaxScaler()
    df_scaled = pd.DataFrame(scaler.fit_transform(df[features]), columns=features, index=df.index)
    
    return df_scaled, scaler

def filter_foods(df, phase):
    """Contextual Food Filtering berdasarkan phase usia."""
    if phase == "mpasi":
        keywords = ['bubur', 'tim', 'puree', 'rebus', 'kukus', 'pisang', 'kentang', 'telur']
        # Rule: kata kunci cocok dan natrium rendah
        pattern = '|'.join(keywords)
        df = df[df['nama_makanan'].str.contains(pattern, case=False, na=False)]
        df = df[df['natrium_mg'] <= 250]
    elif phase == "balita":
        # Rule: Kebutuhan umum, natrium tidak terlalu tinggi
        df = df[df['natrium_mg'] <= 400]
    elif phase == "lansia":
        # Rule: Makanan lansia natrium moderat, tidak terlalu tinggi kolesterol/lemak ekstrem
        df = df[df['natrium_mg'] <= 600]
    
    return df