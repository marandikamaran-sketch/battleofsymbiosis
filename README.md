# Battle of Symbiosis — Ekosistem Pedesaan 3D (V10.1)

Project media pembelajaran IPA Kelas VII dengan lingkungan Three.js berupa daratan pedesaan luas. Di dalamnya terdapat pegunungan, rumah warga, jalan desa, petak sawah, tanaman padi, petani, tikus, ular, elang, peternakan kerbau, taman pohon, serta zona pembelajaran dan eksperimen ekosistem.

## Fitur utama

- **Lanskap 3D luas:** daratan menyambung ke pegunungan dengan kabut jarak, pencahayaan siang/senja, dan kamera OrbitControls.
- **Zona sawah:** petak berair dan berlumpur, padi berbaris, pematang, petani, serta fauna sawah (tikus, ular, elang).
- **Peternakan kerbau:** padang rumput berpagar, kandang, jerami, dan kubangan.
- **Taman desa:** kelompok pepohonan, jalur taman, dan bangku.
- **Navigasi lokasi:** lima tombol kamera untuk sawah, tikus/ular, elang, peternakan kerbau, dan taman desa.
- **Pembelajaran:** arena simbiosis, piramida trofik 3D, simulasi perubahan ekosistem, dan kuis tetap tersedia.
- **Optimasi perangkat:** InstancedMesh untuk tanaman/objek berulang, tessellation tanah adaptif, pixel ratio adaptif, serta penyederhanaan shadow map dan environment map pada perangkat rendah.

## Struktur project

```text
EcologyLab_GitHub_Vercel_Ready/
├── main.py                 # FastAPI backend dan penyaji aplikasi
├── requirements.txt        # Dependensi Python
├── vercel.json             # Konfigurasi Vercel
├── .python-version         # Versi Python
├── RUN_WINDOWS.bat         # Menjalankan aplikasi secara lokal
├── DEPLOY_GITHUB_VERCEL_POWERSHELL.txt
└── static/
    └── index.html          # Frontend Three.js
```

## Menjalankan di Windows

1. Ekstrak ZIP.
2. Pastikan Python 3.12 terpasang.
3. Jalankan `RUN_WINDOWS.bat`.
4. Buka `http://127.0.0.1:8000`.
5. Endpoint kesehatan API: `http://127.0.0.1:8000/api/health`.

## Deploy ke Vercel

1. Unggah folder project ini ke repository GitHub.
2. Impor repository tersebut ke Vercel.
3. Gunakan konfigurasi `vercel.json` dan `main.py` yang disertakan.
4. Setelah deployment, buka URL yang diberikan Vercel.

## Catatan visual dan ilmiah

Model objek 3D merupakan rekonstruksi prosedural edukatif berbasis Three.js, bukan fotogrametri atau pemindaian objek nyata. Skenario perubahan populasi dan kerusakan ekosistem adalah simulasi kualitatif untuk pembelajaran, bukan prediksi kuantitatif atau data pengukuran lapangan.
