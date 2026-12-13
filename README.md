# Proyek B — Verifikasi Estimasi Energi Turbin Angin Berbasis ERA5 terhadap SCADA Terbuka dan Koreksi Bias

Repositori ini berisi kode, artefak analisis, serta grafik utama untuk **Proyek B** pada mata kuliah komputasi energi terbarukan (Kelompok B, D4 Teknologi Rekayasa Energi Terbarukan, Universitas Negeri Gorontalo).

## Ringkasan Temuan Utama
- **SCADA La Haute Borne (Turbin R80711, 2014–2015):** 104.645 data valid dari 105.120 baris (99,55%), energi 2 tahun 6.953,2 MWh, dan Capacity Factor (CF) empiris sekitar **19,45%**.
- **Weibull & Kurva Daya:** Fit Weibull per jam menghasilkan k = 3,13 dan c = 6,49 m/s, dengan AEP observasi SCADA turbin R80711 sebesar **3.490,1 MWh/tahun**.
- **Bias AEP & Bootstrap CI (95%):** Bias kecepatan angin ERA5 +0,17 m/s memberi bias AEP mentah **+11,69%** (95% CI: [+10,75%, +12,65%]), sedangkan kurva daya terkalibrasi + koreksi bias linier sederhana menghasilkan **-8,13%** (95% CI: [-8,61%, -7,62%]).
- **5 Lokasi Indonesia (Open-Meteo ERA5 100 m, 2024):** Evaluasi pada Gorontalo, Kotamobagu, Sidrap, Jeneponto, dan Sukabumi tersimpan di `report/hasil_analisis_proyek_b.md` dan `figures/03_cf_indonesia.png`.

## Struktur Repositori
- `src/data_loader.py` — Fungsi pemuatan data SCADA La Haute Borne dan Open-Meteo ERA5.
- `report/` — Rumusan masalah, nilai tambah, ringkasan EDA awal, dan hasil analisis inti.
- `figures/` — Grafik utama (`01_kurva_daya.png`, `02_bias_aep_bootstrap.png`, `03_cf_indonesia.png`).
- `CITATION.cff` & `requirements.txt` — Metadata sitasi dan dependensi Python.

## Cara Menjalankan Ulang
1. Clone repositori dan pasang dependensi: `git clone https://github.com/maghfirahabarang07-crypto/UAS-Angin-KELOMPOK2.git && cd UAS-Angin-KELOMPOK2 && pip install -r requirements.txt`
2. Jalankan pemuatan data, analisis kurva daya/koreksi bias/bootstrap CI, dan pembuatan grafik di Google Colab atau Python.

## Sitasi & Keterbatasan
- **Sumber Data:** ENGIE La Haute Borne SCADA & ERA5 (melalui NREL OpenOA, 2014–2015) serta Open-Meteo ERA5 (angin 10 m dan 100 m).
- **Keterbatasan & Kebijakan Data:** File data mentah besar (> 50 MB) tidak disimpan di Git sesuai `.gitignore`. Model kurva daya sederhana tanpa kontrol pitch/cut-out adaptif pada kecepatan angin reanalysis tinggi (seperti di Sidrap dan Jeneponto pada 100 m) dapat menurunkan estimasi CF jika angin melewati batas cut-out 25 m/s.

## Peran Kontributor (CRediT)
| Nama Anggota | Peran CRediT |
| :--- | :--- |
| Maghfirah Abarang (Ketua) | Conceptualization, Methodology, Software, Formal analysis, Investigation, Data curation, Writing – original draft, Project administration |
| Moh. Al Ghfirli Arsyah | Software, Formal analysis, Validation, Writing – review & editing |
| Rafi Dyandra S. Tahir | Data curation, Investigation, Visualization, Writing – review & editing |
| Aulia Maarifa Burhanudin | Data curation, Formal analysis, Visualization, Writing – review & editing |
