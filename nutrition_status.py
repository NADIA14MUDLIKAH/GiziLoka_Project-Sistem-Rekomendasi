def evaluate_balita(umur_bulan, berat_badan, tinggi_badan):
    """
    Evaluasi status gizi Balita berdasarkan pendekatan Permenkes No. 2 Tahun 2020.
    Menggunakan dua indikator utama:
    1. Berat Badan menurut Umur (BB/U)
    2. Tinggi Badan menurut Umur (TB/U)
    
    Catatan Akademik: Nilai di bawah ini menggunakan hampiran median pertumbuhan balita 
    secara general. Untuk implementasi klinis yang absolut, sistem membutuhkan tabel Z-Score (LMS) Kemenkes.
    """
    
    # --- 1. Evaluasi Indikator BB/U ---
    # Rumus estimasi median BB ideal (kg)
    if umur_bulan < 12:
        bb_median = (umur_bulan + 9) / 2
    else:
        umur_tahun = umur_bulan / 12
        bb_median = (2 * umur_tahun) + 8

    # Kategori Permenkes 2020 (BB/U) menggunakan estimasi deviasi
    if berat_badan < bb_median * 0.7:
        status_bbu = "Berat Badan Sangat Kurang (Severely Underweight)"
    elif berat_badan < bb_median * 0.85:
        status_bbu = "Berat Badan Kurang (Underweight)"
    elif berat_badan <= bb_median * 1.15:
        status_bbu = "Berat Badan Normal"
    else:
        status_bbu = "Risiko Berat Badan Lebih"

    # --- 2. Evaluasi Indikator TB/U ---
    # Rumus estimasi median TB ideal (cm)
    if umur_bulan < 12:
        tb_median = 50 + (2.5 * umur_bulan) # Asumsi lahir 50cm, tambah 2.5cm/bulan di tahun pertama
    else:
        umur_tahun = umur_bulan / 12
        tb_median = 75 + (6 * (umur_tahun - 1)) # Tahun kedua dst tambah rata-rata 6cm/tahun

    # Kategori Permenkes 2020 (TB/U) menggunakan estimasi deviasi
    if tinggi_badan < tb_median * 0.85:
        status_tbu = "Sangat Pendek (Severely Stunted)"
    elif tinggi_badan < tb_median * 0.95:
        status_tbu = "Pendek (Stunted)"
    elif tinggi_badan <= tb_median * 1.1:
        status_tbu = "Normal"
    else:
        status_tbu = "Tinggi"

    # --- 3. Kesimpulan Status Gizi Balita ---
    # Menggabungkan kedua indikator untuk ditampilkan di Dashboard
    kesimpulan_gizi = f"BB/U: {status_bbu} | TB/U: {status_tbu}"
    
    return kesimpulan_gizi


def evaluate_lansia(berat_badan, tinggi_badan_cm):
    """
    Evaluasi status gizi Lansia berdasarkan klasifikasi IMT Asia Pasifik (Kemenkes).
    """
    if tinggi_badan_cm == 0: 
        return "Data Tidak Valid (Tinggi Badan 0)"
    
    tinggi_m = tinggi_badan_cm / 100
    imt = berat_badan / (tinggi_m ** 2)

    # Kategori IMT Kemenkes untuk Asia Pasifik
    if imt < 18.5:
        return "Berat Badan Kurang (Underweight)"
    elif 18.5 <= imt <= 22.9:
        return "Normal"
    elif 23.0 <= imt <= 24.9:
        return "Berat Badan Lebih (Overweight)"
    elif 25.0 <= imt <= 29.9:
        return "Obesitas I"
    else:
        return "Obesitas II"