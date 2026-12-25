# Video Cerita 2D/3D v2.0 — Warm Storyteller

Proyek ini mengubah satu file cerita JSON menjadi video vertikal MP4 720×1280 (9:16), dengan visual Three.js, karakter ilustratif 2D di ruang 3D, subtitle per kata, SFX sederhana, dan narator laki-laki Indonesia.

## Karakter voice-over

Default: **Warm Indonesian Male Storyteller**, menggunakan Edge TTS voice `id-ID-ArdiNeural`.

Karakter yang dituju:
- laki-laki dewasa, hangat, natural;
- artikulasi bahasa Indonesia jelas;
- tempo percakapan, tidak seperti pembaca berita;
- emosi dibangun lewat naskah, tanda baca, jeda, dan tempo.

Voice default ini disintesis oleh layanan eksternal sehingga perlu internet ketika proses render berjalan. Edge TTS bukan mesin offline dan ketersediaan/ketentuan layanannya dapat berubah. Periksa hak penggunaan suara sebelum distribusi komersial.

## Struktur proyek

```text
video-cerita-2d3d/
├── .github/workflows/render.yml
├── assets/
│   ├── contoh_story.json
│   └── contoh_komedi.json
├── references/
│   └── analisis.md
├── scripts/
│   ├── render.py
│   └── scene.html
├── SKILL.md
├── requirements.txt
├── package.json
└── README.md
```

## Cara paling mudah: render gratis lewat GitHub Actions

Tidak perlu memasang Python, FFmpeg, Node, atau Three.js di HP. GitHub Actions memasang dependensi dan merender di cloud.

### A. Buat repository GitHub

1. Buka https://github.com/new lalu login.
2. Repository name: `video-cerita-2d3d`.
3. Pilih **Public** jika ingin workflow berjalan pada kuota GitHub Free yang paling longgar. Repository Private juga bisa, tetapi batas menit Actions berbeda.
4. Pilih **Add a README file** boleh dicentang.
5. Tekan **Create repository**.

### B. Upload isi proyek

1. Ekstrak ZIP proyek ini di HP/Chromebook.
2. Masuk ke repository yang baru dibuat.
3. Pilih **Add file → Upload files**.
4. Upload isi folder `video-cerita-2d3d`, bukan folder induk pembungkusnya.
5. Pastikan struktur di halaman utama repo menampilkan `.github`, `assets`, `references`, `scripts`, `SKILL.md`, `requirements.txt`, dan `package.json`.
6. Tekan **Commit changes**.

Tips: jika file tersembunyi `.github` tidak ikut terpilih dari file picker Android, buat folder dan file workflow lewat **Add file → Create new file**, lalu masukkan path `.github/workflows/render.yml`. Isi file dapat disalin dari folder proyek.

### C. Jalankan render

1. Buka tab **Actions** di repository.
2. Pilih workflow **Render Video Cerita**.
3. Tekan **Run workflow**.
4. Isi:
   - `story_file`: `assets/contoh_komedi.json`
   - `voice`: `id-ID-ArdiNeural`
   - `output_name`: `video-cerita.mp4`
5. Tekan tombol hijau **Run workflow**.
6. Buka proses yang muncul, tunggu semua langkah selesai.
7. Di bagian **Artifacts**, unduh `video-cerita-mp4`.
8. Ekstrak artifact ZIP. Di dalamnya ada MP4 hasil render.

### D. Pakai cerita sendiri

1. Duplikat `assets/contoh_komedi.json` di repo.
2. Beri nama misalnya `assets/cerita-baru.json`.
3. Edit judul, pemain, dan daftar `adegan` mengikuti struktur contoh.
4. Commit perubahan.
5. Jalankan workflow lagi dengan `story_file` = `assets/cerita-baru.json`.

Validasi sebelum render dapat dilakukan lewat workflow yang sama. Jika format JSON atau properti adegan tidak sesuai, langkah validasi akan gagal sebelum proses render dimulai.

## Render lokal (Chromebook Linux / komputer)

Pastikan Python 3.10+, Node.js 20+, dan FFmpeg sudah tersedia.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install --with-deps chromium
npm install

python scripts/render.py assets/contoh_komedi.json --check

mkdir -p output
python scripts/render.py assets/contoh_komedi.json output/video-cerita.mp4 \
  --three node_modules/three \
  --tts-engine edge \
  --voice id-ID-ArdiNeural
```

## Pilihan audio

### 1. Edge TTS (default, butuh internet)

```bash
python scripts/render.py assets/contoh_komedi.json output/video.mp4 \
  --three node_modules/three \
  --tts-engine edge \
  --voice id-ID-ArdiNeural
```

Bila ingin mencoba voice lain, ganti nilai `--voice` dengan nama voice yang tersedia di Edge TTS. Daftar voice dapat diperiksa dengan:

```bash
edge-tts --list-voices
```

### 2. Audio rekaman/TTS lain per adegan

Buat folder `audio_per_adegan/` dan siapkan WAV:
- `scene_001.wav`
- `scene_002.wav`
- `scene_003.wav`

Satu file untuk satu adegan. Durasi suara menentukan durasi minimum adegan. Jalankan:

```bash
python scripts/render.py assets/contoh_komedi.json output/video.mp4 \
  --three node_modules/three \
  --audio-dir audio_per_adegan
```

Audio manual menggantikan TTS untuk seluruh adegan; semua file yang diperlukan harus tersedia.

### 3. Sherpa-ONNX (opsional/offline)

Jalur ini memerlukan model Sherpa-ONNX yang kompatibel. Ikuti dokumentasi model untuk mengunduh model dan menyiapkan file `.onnx`, `tokens.txt`, serta `espeak-ng-data`.

```bash
pip install "sherpa-onnx<1.13"
python scripts/render.py assets/contoh_komedi.json output/video.mp4 \
  --three node_modules/three \
  --tts-engine sherpa \
  --tts PATH_KE_FOLDER_MODEL
```

Gender/karakter suara mengikuti model yang dipasang, bukan `--voice`.

## Format JSON cerita

Lihat `assets/contoh_komedi.json` dan `assets/contoh_story.json`. Field penting per adegan:
- `set`: `kamar` atau `teras`.
- `narasi`: teks yang dibacakan TTS.
- `karakter`: nama karakter yang tampil dan ekspresinya.
- `bicara`: nama karakter untuk animasi mulut saat dialog.
- `kamera`: posisi kamera awal dan opsional posisi akhir.
- `jeda`: jeda tambahan setelah narasi (0–3 detik).
- `kecepatan`: kecepatan TTS (default 1.0).
- `sfx`: `boing`, `dug`, `ting`, atau `wus`.
- `efek`: `zoom` dan/atau `guncang`.
- `props`: `kardus`, `papan`, atau `ponsel`.

Catatan: `bicara` mengaktifkan animasi mulut karakter. Narasi voice-over tidak otomatis membuat semua karakter bergerak bibir. Untuk adegan narator di luar layar, tidak perlu mengisi `bicara`.

## Batasan dan troubleshooting

- Render pertama biasanya paling lama karena memasang dependensi dan Chromium.
- Jika workflow gagal di Edge TTS, periksa log jaringan/layanan dan coba ulang. Jangan commit API key ke repo.
- Jika `--check` gagal, periksa JSON, tanda kutip, koma, nama karakter, set, props, dan posisi kamera.
- Jika artifact tidak muncul, pastikan langkah **Render MP4** dan **Upload MP4 artifact** berhasil.
- GitHub Actions Free memiliki batas penggunaan dan menit berdasarkan jenis repository serta kebijakan akun. Pemakaian publik biasanya lebih longgar daripada privat; cek halaman billing/usage GitHub untuk batas akun saat ini.
- Renderer ini prototipe: set terbatas, gerak karakter sederhana, dan sinkronisasi subtitle berbasis perkiraan pembagian teks, bukan forced alignment fonetik. Dengarkan dan tonton hasil sebelum dipublikasikan.
- Gunakan musik, SFX, gambar, dan voice yang hak penggunaannya jelas. Jangan menganggap seluruh aset gratis untuk monetisasi.
