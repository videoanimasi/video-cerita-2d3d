---
name: video-cerita-2d3d
description: Buat video cerita pendek vertikal bergaya boneka 2D di latar 3D, drama plot twist atau komedi, dengan narasi dan teks kata demi kata. Untuk Shorts, Reels, TikTok.
---
# Video cerita: boneka 2D di dunia 3D

Menghasilkan video 9:16, 60-90 detik, bahasa Indonesia. Gaya diturunkan dari analisis dua video referensi (`references/analisis.md`). Nada bawaan: **drama berbumbu komedi**.

**Identitas audio bawaan:** narator laki-laki Indonesia bergaya **Warm Storyteller**: dewasa, hangat, natural, artikulasi jelas, sedikit berat/bertekstur, dan emosinya terkontrol. Voice default eksternal: `id-ID-ArdiNeural` (Edge TTS). Pertahankan satu voice untuk seluruh video kecuali pengguna meminta karakter dialog berbeda.

**Aturan orisinal:** buat cerita, karakter, dan set sendiri. Pinjam teknik dan struktur, jangan menyalin naskah, maskot, atau nama tokoh video orang lain.

## Alur kerja
1. **Ide.** Satu kalimat: tindakan yang tampak aneh atau kejam, dengan alasan yang menyentuh.
2. **Naskah** (bagian Cerita). Minta persetujuan pengguna sebelum render.
3. **Storyboard** dalam `story.json` (bagian Format).
4. **Render** (bagian Perintah).
5. **Periksa** contact sheet dan daftar cek. Perbaiki, render ulang.

## Cerita
| Beat | Porsi | Isi |
|---|---|---|
| Hook | 0-7% | Tindakan janggal. Judul berupa pertanyaan "Kenapa ...?" |
| Bukti | 7-11% | Perlihatkan akibatnya (benda dibuka, ternyata kosong) |
| Kilas balik | 11-23% | "Jadi, setahun lalu..." konflik + satu benda simbolik |
| Eskalasi | 23-35% | Tindakan berulang, benda menumpuk, emosi naik |
| Konfrontasi | 35-53% | Orang ketiga kehilangan kesabaran |
| Pengungkapan | 53-80% | Alasan asli, disertai bukti visual (angka, foto) |
| Dilema | 80-93% | Detail yang membalik arti penolakan |
| Payoff + loop | 93-100% | Gestur kecil tanpa ceramah, lalu kembali ke gambar pembuka |

Gaya tulis: bahasa lisan, kalimat maksimal 12 kata, satu kalimat satu gambar. Target 180-220 kata untuk 80 detik. Tanam petunjuk di awal (ongkir, resi, papan) yang terbayar di akhir. Uji logika: apakah alasan tokoh masuk akal bila ditanya "kenapa tidak telepon saja?" Jawab di dalam cerita.

## Komedi
Lucunya datang dari situasi dan timing, bukan dari mengejek fisik atau kelompok orang.

| Alat | Cara pakai | Di JSON |
|---|---|---|
| Hook absurd | Tokoh membawa pergi benda yang mustahil dibawa, dengan wajah santai | `ekspresi: licik` |
| Lawan meledak, tokoh kalem | Satu berteriak, satunya datar | `marah` vs `datar`, `efek: ["guncang"]` |
| Saksi kepo | Tetangga merekam dan berkomentar satu kalimat | tokoh ketiga, `nada: 1.2` |
| Stiker angka | Harga atau jumlah melayang: "DEPOSIT HANGUS!" | `stiker` |
| Aturan tiga | Tiga barang/bukti berderet, yang ketiga paling konyol | 3 adegan pendek, `sfx: ting` |
| Jeda sebelum punchline | Diam 0,5-1 detik, lalu satu kalimat | `jeda` |
| Karma | Yang sombong berkeringat, kameranya berbalik ke dia | `panik`, `efek: ["zoom"]`, `sfx: boing` |
| Callback | Kalimat penutup memakai benda dari hook | adegan terakhir |

Takaran: satu lelucon per 8-10 detik. Cerita tetap harus punya alasan yang masuk akal; komedi tanpa bukti cuma ribut.

Alur komedi: aksi absurd (0-10%), dihadang (10-30%), bukti berderet (30-65%), pihak penengah dan pembalasan (65-85%), korban berikutnya kaget + punchline (85-100%).

## Visual
- **Dunia:** 3D low-poly, kamera perspektif, bayangan lembut. Detail lokal: ubin, genteng, pot, retakan tembok, kalender.
- **Karakter:** boneka 2D pipih, kepala besar (±45% tinggi), garis luar tebal gelap. Bedakan tokoh lewat rambut, warna baju, aksesori. Ekspresi diganti per adegan.
- **Properti bercerita:** benda dengan tulisan besar yang terbaca di HP.
- **Warna waktu:** terang = masa lalu, sore basah = konfrontasi, hangat redup = kamar/kesedihan.

## Kamera dan tempo
- Ganti shot tiap 2-4 detik. Setiap shot bergerak pelan (push-in, geser, atau mundur).
- Wide = situasi, medium = dialog, close-up = emosi, insert = bukti (layar HP).
- Satu `adegan` di JSON = satu shot. Pecah kalimat panjang jadi beberapa adegan.

## Voice-over dan audio

### Identitas suara default
- **Warm Indonesian Male Storyteller**: suara laki-laki dewasa, hangat, natural, jelas, sedikit berat/bertekstur, tidak dibuat-buat seperti trailer film.
- Default voice eksternal: `id-ID-ArdiNeural` (Edge TTS), voice laki-laki bahasa Indonesia. Ketersediaan layanan dapat berubah.
- Gunakan voice yang sama dari awal sampai akhir. Jangan berganti voice per adegan tanpa alasan cerita.
- Jangan menurunkan pitch ekstrem untuk memalsukan gender. Pilih voice laki-laki asli.
- Narasi harus terdengar seperti seseorang bercerita kepada penonton, bukan membaca berita.

### Arahan performa
- Hook: langsung, jelas, sedikit penasaran; jangan berteriak.
- Konflik: lebih tegas, tempo sedikit meningkat.
- Komedi: delivery santai/deadpan; beri ruang sebelum punchline.
- Kesedihan: hangat dan tertahan, jangan melodramatis.
- Plot twist: turunkan intensitas, beri jeda sebelum informasi kunci.
- Ending: tenang dan membekas.
- Gunakan tanda baca untuk membantu prosodi. `...` secukupnya. Jangan tulis arahan panggung di teks narasi karena akan ikut dibacakan.
- `jeda`: jeda setelah narasi satu adegan, 0-3 detik. Gunakan 0.3-1.2 detik untuk komedi/pengungkapan.
- `kecepatan`: laju baca per adegan (default 1.0; disarankan 0.92-1.08).
- `nada`: parameter kompatibilitas engine lokal lama; tidak digunakan untuk memalsukan gender pada voice eksternal.

### Mesin TTS
1. **Edge TTS (default, eksternal, tanpa API key):** memerlukan internet. Gunakan `--tts-engine edge --voice id-ID-ArdiNeural`. Audio MP3 sementara dikonversi FFmpeg ke PCM mono 22050 Hz.
2. **Sherpa-ONNX (opsional, lokal/offline):** gunakan `--tts-engine sherpa --tts DIR_MODEL`. Gender/karakter suara mengikuti model yang dipasang, bukan pilihan `--voice`.
3. **Audio manual:** siapkan satu WAV per adegan bernama `scene_001.wav`, `scene_002.wav`, dst., lalu gunakan `--audio-dir DIR`. File yang hilang akan menyebabkan render gagal, bukan diam-diam mengganti suara.

### Standar mixing
- Narasi paling depan. Musik piano/ambient pelan (8-12% sebagai titik awal), hanya yang berlisensi bebas.
- Target akhir sekitar -14 LUFS, true peak maksimal -1.5 dBTP.
- SFX komedi bawaan: `boing`, `dug`, `ting`, `wus`. SFX realistis tambahkan di editor.
- Dengarkan 2-3 adegan pertama: cek pelafalan nama, jeda, tempo, dan konsistensi voice.

## Format story.json
Lihat `assets/contoh_story.json` (drama) dan `assets/contoh_komedi.json`. Tiap adegan:
- `set`: `kamar` | `teras`
- `waktu`: `pagi` | `sore` | `malam`
- `narasi`: teks yang dibacakan dan ditampilkan (menentukan durasi)
- `bicara`: nama tokoh yang mulutnya bergerak (opsional)
- `karakter`: `{nama, ekspresi: netral|senang|sedih|marah|kaget|licik|datar|panik, x, z}`
- `props`: `{jenis: kardus|papan|ponsel, teks, pos:[x,y,z]}`; `|` memisah baris
- `kamera`: `{dari:{pos,lihat}, ke:{pos,lihat}}`
- Komedi (opsional): `stiker` teks melayang, `sfx` `boing|dug|ting|wus` di awal adegan, `efek` `["zoom","guncang"]`, `jeda` 0-3 detik setelah suara, `nada` 0.7-1.4 untuk membedakan suara tokoh

Koordinat: x kiri-kanan (aman -1.5 sampai 1.5), y tinggi, z mendekati kamera. Jarak kamera z 6-11.

## Perintah
Jalankan dari folder kerja, bukan dari folder skill. `$S` = folder skill ini.
```bash
pip install edge-tts playwright numpy
npm i three@0.170
python3 $S/scripts/render.py story.json --check
python3 $S/scripts/render.py story.json hasil.mp4 --three node_modules/three --tts-engine edge --voice id-ID-ArdiNeural [--musik bgm.mp3]

# Opsional: engine lokal/offline Sherpa-ONNX
pip install "sherpa-onnx<1.13"
python3 $S/scripts/render.py story.json hasil.mp4 --three node_modules/three --tts-engine sherpa --tts DIR_MODEL

# Opsional: audio rekaman/TTS lain per adegan
python3 $S/scripts/render.py story.json hasil.mp4 --three node_modules/three --audio-dir audio_per_adegan
ffmpeg -i hasil.mp4 -vf "fps=0.5,scale=270:-1,tile=6x7" -frames:v 1 cek.jpg
```
Butuh ffmpeg dan Chromium Playwright (`playwright install chromium` bila belum ada).

Set atau properti baru: tambah fungsi di `SETS`/`PROPS` pada `scene.html`, lalu daftarkan namanya di `render.py`.

## Jalur manual (tanpa kode)
1. Naskah sesuai tabel beat.
2. Karakter: gambar di Ibis Paint atau Canva, ekspor PNG transparan per ekspresi.
3. Latar: rakit di Blender (aset CC0 dari Kenney atau Quaternius), atau buat gambar latar dengan AI.
4. Animasi: Blender (PNG sebagai bidang di scene 3D) atau CapCut (keyframe zoom/geser; paralaks kurang terasa).
5. Suara: rekam sendiri (paling hidup) atau TTS di CapCut.
6. Teks: auto-caption CapCut, gaya sorot kata, koreksi nama tokoh.

## Daftar cek
- [ ] 3 detik pertama sudah memunculkan pertanyaan
- [ ] Tanpa suara pun cerita terbaca
- [ ] Teks tidak menutup wajah, tidak terpotong tombol aplikasi
- [ ] Voice narator laki-laki Warm Storyteller konsisten dari awal sampai akhir
- [ ] Nama tokoh diucapkan benar oleh TTS (uji dengar; eja ulang bila salah)
- [ ] Tidak ada clipping, jeda terpotong, atau musik menutupi narasi
- [ ] Tiap petunjuk terbayar
- [ ] Frame terakhir menyambung ke frame pertama

## Batasan template
Kualitasnya prototipe: set sederhana, tangan tidak memegang benda, tanpa jalan kaki, dan waktu teks dikira dari jumlah huruf. Edge TTS memerlukan internet dan tunduk pada ketersediaan serta ketentuan layanan Microsoft. Untuk distribusi/monetisasi, periksa ketentuan penggunaan voice dan hak audio yang berlaku. Sherpa-ONNX mengikuti lisensi model suara masing-masing; jangan menganggap semua model bebas untuk penggunaan komersial.
