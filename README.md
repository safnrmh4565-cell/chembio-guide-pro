# ChemBio Guide · v2.0

**Interactive Learning Media for Bioorganic Chemistry Practicum**  
Politeknik AKA Bogor · D-IV Nanoteknologi Pangan

Versi pengembangan berdasarkan blueprint kelompok. Antarmuka dan modul logika dibangun kembali; materi 30 percobaan, 21 entri bahan, 44 bank soal, 30 tes formatif, serta dua arsip kuis berasal dari kode Safira (`data.py`). Terdapat 24 soal interaktif dengan kunci/pembahasan usulan, 7 kalkulator, lembar pengamatan yang dapat diisi, ekspor CSV, progres sesi, dan enam aktivitas Fun Lab.

## Cara unggah ke GitHub (tanpa instalasi lokal)

1. Ekstrak ZIP. Buka repository `chembio-guide` yang telah dibuat di GitHub.
2. Pilih **Add file → Upload files**. Unggah `app.py`, `data.py`, `calculations.py`, `quiz.py`, `ui.py`, `requirements.txt`, dan `README.md` dari dalam folder hasil ekstrak. Jangan unggah ZIP sebagai satu file. Unggah folder `.streamlit` (isi `config.toml`) juga; jika tidak berhasil, gunakan **Add file → Create new file**, isi nama `.streamlit/config.toml`, salin isi file konfigurasi, lalu commit. File `tests/` dan `.gitignore` opsional untuk deployment.
3. Klik **Commit changes**. Pastikan `app.py` berada langsung di root repository, bukan di dalam folder tambahan.
4. Buka https://share.streamlit.io/ dan masuk dengan GitHub. Pilih **Create app**, lalu opsi deploy dari GitHub.
5. Pilih repository `safnrmh4565-cell/chembio-guide`, branch `main`, dan main file path `app.py`. Jika nama repo atau branch berbeda, sesuaikan. App URL boleh `chembio-guide` jika tersedia.
6. Pilih Python 3.12 jika pilihan versi tersedia dan klik **Deploy**. Jika terjadi error, lihat log deployment.
7. Uji semua menu. Untuk pembaruan berikutnya, commit file baru di branch yang sama. Tidak perlu membuat repo baru.

**Privasi & izin:** repository publik membuat kode dan data sumber dapat dilihat orang lain. Pastikan kelompok memiliki izin untuk membagikan materi, bank soal, dan dokumen akademik yang terkandung di `data.py`; jika tidak, pilih repository privat dan atur akses sesuai kebutuhan. Jangan memasukkan data pribadi atau kredensial.

## Menjalankan lokal (opsional)

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Struktur

```text
app.py                  # navigasi dan 8 halaman
ui.py                   # tema, banner, komponen tampilan
calculations.py         # fungsi numerik dan validasi
quiz.py                 # 24 kunci/pembahasan editorial, penilaian
data.py                 # konten warisan dari arsip Safira
requirements.txt        # dependensi
.streamlit/config.toml  # konfigurasi tema
tests/test_core.py      # pengujian inti
```

## Pemeriksaan yang sudah dan belum dilakukan

- Pemeriksaan sintaks Python: lulus.
- 10 pengujian unit: lulus, termasuk 7 metode hitung, validasi input, cakupan data, dan penilaian kuis.
- Pengujian antarmuka/Streamlit: belum dilakukan karena paket Streamlit tidak tersedia di lingkungan pembuatan; instalasi paket tidak berhasil. Jalankan uji langsung setelah deployment.
- Data asli tetap diwarisi. Diktat asli, laporan asli dan SDS produk spesifik tidak disertakan pada unggahan saat ini. Seluruh materi, prosedur, kunci, faktor, asumsi metode dan informasi bahaya wajib ditinjau instruktur. Ringkasan GHS tidak menggantikan SDS produsen. Fitur Molecule Talks menggunakan kartu teks, tanpa ilustrasi molekul detail. ChemBuddy terprogram, bukan AI. Tidak ada penyimpanan permanen.

### Checklist demo

- Dashboard: setiap tombol membuka halaman terkait.
- Learn: pilih bab dan modul, cari istilah, tandai progres.
- Practice: centang alat/bahan, simpan observasi, unduh CSV.
- Calculate: coba tujuh metode dan input yang tidak valid. Periksa hasil manual dan satuan.
- Safety: cari metanol, periksa GHS, buka sumber SDS.
- Evaluate: jawab seluruh soal, cek skor, pembahasan dan riwayat.
- Fun Lab: coba enam aktivitas dan lencana progres.
- About: periksa identitas tim, sumber dan batas penggunaan.

Jalankan unit test dengan `python -m unittest discover -s tests -v`.
