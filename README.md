# Ecology Lab 3D — GitHub + Vercel Ready

Project ini berisi media pembelajaran Ecology Lab 3D versi 7 (Arena Simbiosis Bergambar + Eksperimen Ekosistem Sawah), backend FastAPI, dan konfigurasi deployment Vercel.

## Pembaruan tampilan V7

- Panel instruksi dan percobaan pada Zona 3 berada di sisi kanan layar desktop agar piramida trofik 3D tetap terlihat.
- Pada layar kecil, panel berubah menjadi panel bawah dengan area gulir agar objek 3D tetap terlihat.
- Tombol **Sembunyikan panel / Tampilkan panel** memberi ruang pandang tambahan saat mengamati simulasi.
- Logika susun trofik dan skenario percobaan tetap dipertahankan.

## Struktur project

```text
EcologyLab_GitHub_Vercel_Ready/
├── main.py                 # FastAPI API + penyaji aplikasi web
├── requirements.txt        # Dependensi Python
├── vercel.json             # Konfigurasi Vercel minimal
├── .python-version         # Python 3.12
├── .gitignore
├── RUN_WINDOWS.bat         # Menjalankan lokal di Windows
└── static/
    ├── index.html          # Aplikasi Ecology Lab 3D
    └── assets/             # Aset ilustrasi
```

## A. Jalankan di komputer Windows

1. Ekstrak ZIP ke sebuah folder.
2. Pastikan Python 3.12 terpasang dan perintah `py` dapat digunakan.
3. Klik dua kali `RUN_WINDOWS.bat`.
4. Buka `http://127.0.0.1:8000`.
5. Tes API melalui `http://127.0.0.1:8000/api/health`.

Alternatif melalui terminal:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

## B. Upload ke GitHub

### Cara dengan GitHub website

1. Masuk ke GitHub dan buat repository baru, misalnya `ecology-lab-3d`.
2. Pilih **Public** atau **Private** sesuai kebutuhan.
3. Jangan centang opsi untuk menambahkan README atau file lain karena project ini sudah memilikinya.
4. Buka repository baru, pilih **Add file → Upload files**.
5. Ekstrak ZIP ini di komputer, lalu unggah seluruh ISI folder project (bukan ZIP-nya) ke repository.
6. Pastikan `main.py`, `requirements.txt`, `vercel.json`, `.python-version`, dan folder `static` berada di root repository.
7. Isi pesan commit, misalnya `Upload Ecology Lab 3D`, lalu pilih **Commit changes**.

### Cara dengan Git di Windows

Buka PowerShell di dalam folder project, kemudian jalankan:

```powershell
git init
git add .
git commit -m "Upload Ecology Lab 3D"
git branch -M main
git remote add origin https://github.com/USERNAME/ecology-lab-3d.git
git push -u origin main
```

Ganti `USERNAME` dengan username GitHub dan sesuaikan nama repository. Bila Git meminta autentikasi, ikuti proses login resmi GitHub di browser.

## C. Deploy dari GitHub ke Vercel

1. Masuk ke Vercel dan pilih **Add New → Project**.
2. Hubungkan akun GitHub bila diminta.
3. Pilih repository `ecology-lab-3d`, lalu tekan **Import**.
4. Atur **Root Directory** ke `./` (folder utama repository).
5. Biarkan Framework Preset pada **Other** atau deteksi otomatis FastAPI jika ditampilkan.
6. Jangan isi Build Command atau Output Directory secara manual; biarkan default/otomatis.
7. Tekan **Deploy**.
8. Setelah selesai, buka URL `.vercel.app` yang diberikan.

FastAPI dideteksi dari `main.py` dan dependensi `fastapi` di `requirements.txt`. `StaticFiles` di-mount setelah semua endpoint API, sehingga permintaan `/api/*` tidak tertimpa penyaji file statis.

## D. Tes setelah deployment

Buka alamat project Vercel dan tambahkan:

```text
/api/health
```

Hasil yang diharapkan berupa JSON dengan `"status":"ok"`.

Tes simulasi dengan mengirim POST JSON ke `/api/simulation/lotka-volterra`:

```json
{
  "prey": 45,
  "predator": 12,
  "steps": 100,
  "dt": 0.1
}
```

Aplikasi menggunakan Three.js dari CDN `unpkg.com`, jadi browser harus memiliki akses internet untuk memuat scene 3D. Gambar pasangan simbiosis pada Arena Battle sudah tertanam di HTML.

## E. Pembaruan otomatis

Setelah repository terhubung ke Vercel, setiap perubahan yang di-push ke branch production (biasanya `main`) akan memicu deployment baru. Push ke branch lain dapat menghasilkan Preview Deployment.

## Catatan

- Paket ini disiapkan agar dapat diunggah oleh pemilik akun GitHub/Vercel. Paket ini tidak mengunggah atau menerbitkan project ke akun Anda secara otomatis.
- Jangan memasukkan password, token, atau secret akun ke dalam source code maupun repository.
- Endpoint `/api/biomass/check` dan `/api/quiz/check` merupakan endpoint kompatibilitas yang hanya mengonfirmasi payload diterima; validasi aktivitas kuis tetap berada pada frontend versi ini.


## F. Zona 3 — Eksperimen “Bagaimana Jika Satu Komponen Hilang?”

Setelah siswa menyusun empat tingkat trofik, mereka dapat memilih salah satu komponen untuk disimulasikan hilang: tanaman padi, tikus sawah, ular sawah, atau elang Jawa. Model 3D menampilkan perubahan ukuran organisme secara ilustratif dan panel menjelaskan kemungkinan dampak pada tiga komponen lain.

| Komponen yang hilang | Dampak yang diperkirakan dalam rantai contoh |
|---|---|
| Padi | Tikus kekurangan sumber makanan; ular dan elang dapat ikut menurun atau berpindah. |
| Tikus | Kerusakan padi dapat berkurang sementara; ular dan elang dapat kehilangan salah satu sumber makanan. |
| Ular | Tikus dapat meningkat dan merusak padi; elang dapat kehilangan salah satu mangsa. |
| Elang | Ular dapat meningkat; tikus dapat menurun; tekanan pada padi mungkin berkurang. |

**Penting:** seluruh dampak adalah prediksi kualitatif dari rantai sederhana padi → tikus → ular → elang, bukan hasil pengukuran lapangan. Dalam ekosistem nyata, organisme dapat memiliki mangsa atau sumber makanan lain, bermigrasi, dan dipengaruhi musim serta aktivitas manusia. Bila tikus dikendalikan, pembelajaran menekankan Pengendalian Hama Terpadu (PHT) dan perlindungan predator alami; penggunaan racun yang tidak tepat dapat menimbulkan risiko keracunan sekunder pada hewan pemangsa.

Angka 10.000, 1.000, 100, dan 10 kkal menggambarkan **energi** pada contoh aturan sekitar 10%, bukan massa biomassa. Untuk menghitung biomassa, dibutuhkan data massa organisme per satuan luas atau volume.
