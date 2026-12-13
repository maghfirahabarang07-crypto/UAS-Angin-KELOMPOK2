# Rumusan Masalah dan Nilai Tambah — Proyek B

**Topik:** Verifikasi estimasi energi turbin angin berbasis ERA5 terhadap SCADA terbuka dan koreksi bias, dengan penerapan ke Indonesia

## Rumusan Masalah
1. Seberapa besar bias estimasi energi tahunan (*Annual Energy Production* / AEP) dan *Capacity Factor* (CF) apabila memperkirakan keluaran daya/energi turbin angin menggunakan data *reanalysis* ERA5 dan model kurva daya dibandingkan dengan data pengukuran SCADA turbin angin nyata?
2. Apakah penerapan metode koreksi bias sederhana (bersama kalibrasi kurva daya dan distribusi Weibull) dapat menurunkan bias estimasi energi, dan berapa rentang ketidakpastiannya berdasarkan *bootstrap confidence interval*?
3. Bagaimana karakteristik kecepatan angin, nilai CF, serta sensitivitas bias estimasi energi ketika pendekatan ini diterapkan pada 3–5 lokasi di Indonesia?

## Nilai Tambah Proyek
- **Berpijak pada temuan empiris awal kelas:** Pada eksplorasi awal data turbin angin terbuka, penyimpangan kecil kecepatan angin (bias angin +0,17 m/s) terbukti berdampak besar pada estimasi energi (bias energi +11,1%), sementara kurva daya kubik generik cenderung meremehkan daya pada kecepatan angin 5–10 m/s dengan CF acuan sekitar 19,45% pada periode 2 tahun.
- **Verifikasi ganda (SCADA terbuka + ERA5 multi-lokasi):** Menggabungkan verifikasi terhadap dataset SCADA terbuka ENGIE La Haute Borne (2014–2015) dengan penerapan ERA5 untuk 3–5 lokasi di Indonesia.
- **Reprodusibilitas dan akuntabilitas:** Mengikuti alur kolaborasi *branch* dan *Pull Request* di GitHub, mendokumentasikan peran CRediT, menuliskan keterbatasan secara jujur, serta tidak menyimpan file data besar (> 50 MB) di repositori.
