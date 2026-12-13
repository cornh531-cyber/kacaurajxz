<div align="center">

# 🎬 KACAURAJXZ SKILL
### Blender-first • Cerita orisinal • Audit sebelum rilis

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)

**Brief → Referensi → Naskah disetujui → Blender → Audit → Hasil**

</div>

> [!IMPORTANT]
> Skill ini adalah instruksi dan alat bantu, bukan janji bahwa AI atau Blender terinstal otomatis. Target 90% hanya dinyatakan tercapai bila dinilai dan dibuktikan; audit otomatis tidak membuktikan nihil kesalahan.

## Instalasi dengan npm

```bash
npx kacaurajxz-skill install

# atau pilih direktori baru
npx kacaurajxz-skill install ./skill-animasi
```

Membutuhkan Node.js 18+. Perintah menyalin folder skill dan tidak menimpa folder yang sudah ada. Baca `SKILL.md` setelah selesai; Blender dan renderer tetap dipasang terpisah.

<details open><summary><b>🚀 Mulai cepat</b></summary>

1. Instal Blender 4.3+ dan pastikan perintah `blender` dapat dijalankan; untuk audio instal FFmpeg.
2. Salin folder ini ke proyek Anda. Minta agent membaca `SKILL.md` sebelum mulai. Lihat `adapters/` untuk cara umum per agent; antarmuka dan direktori instalasi dapat berubah menurut versi.
3. Jawab pertanyaan durasi dan suara, sediakan naskah atau setujui naskah baru, gunakan referensi bawaan Kacaurajxz; tidak perlu mengirim referensi tambahan.
4. Agent membuat storyboard, .blend, preview, render dan audit; Anda meninjau hasilnya.
5. Untuk tes contoh, dari folder skill jalankan `blender -b -t 2 --python scripts/demo_scene.py`.

</details>

<details><summary><b>🧭 Panduan pengguna</b></summary>

- Jelaskan cerita, bahasa, orientasi, durasi, audio, referensi, tenggat, serta perangkat/anggaran. Pastikan Anda berhak menggunakan referensi dan aset yang diberikan.
- Naskah pengguna tidak diubah tanpa izin. Bila belum punya, agent mengusulkan naskah dan menunggu persetujuan.
- Beri umpan balik pada blocking sebelum rendering akhir; revisi diproses ulang melalui audit.
- Jika instruksi agent bertentangan dengan kemampuan alat yang tersedia, agent harus menyampaikan batasnya, bukan berpura-pura berhasil.
</details>

<details><summary><b>🛠️ Untuk operator / developer</b></summary>

- `SKILL.md`: instruksi inti lintas agent.
- `scripts/demo_scene.py`: adegan demonstrasi generatif Blender, bukan replika referensi atau generator film siap produksi.
- `scripts/audit_scene.py`: deteksi awal berbasis bounding box untuk objek yang ditandai, tidak menggantikan audit visual.
- `templates/`: brief, storyboard, checklist dan laporan.
- `references/`: rubrik penilaian dan catatan referensi yang diamati.
- `adapters/`: petunjuk integrasi agent. Skill ini menggunakan model/AI milik Anda, tidak membutuhkan API tertentu.
- Untuk render berbeda, edit scene atau tulis scene baru memakai API `bpy`, lalu uji dalam Blender. Sesuaikan FPS, resolution, shot timing, render engine dan output.
- Audio hanya dibuat jika diminta dan tersedia tool/izin; pilih suara dan lisensi yang sah.
</details>

<details><summary><b>✅ Quality gate</b></summary>

Harus ada inspeksi visual pada gerak dan shot, tes pijakan, tabrakan, safe frame, tekstur dan audio. Semua masalah tak disengaja perlu diperbaiki sebelum lulus; pengecualian disengaja ditulis. Skor 90% memerlukan rubrik dan bukti, bukan klaim otomatis. Lihat `templates/AUDIT.md` dan `references/SCORING.md`.
</details>

Apache License 2.0 untuk kode dan dokumentasi skill. Hak video referensi dan aset pihak ketiga tidak otomatis ikut dilisensikan; jangan membundelnya tanpa izin.

## Paket lengkap: gerak manusia dan video uji terbaru

- `references/GERAK-MANUSIA.md`: workflow gait, kontak kaki, putaran, interaksi pintu/ketuk/payung dan audit.
- `references/PELAJARAN-PERCAKAPAN.md`: kebutuhan dan koreksi dari proses iterasi, beserta batas hasil.
- `examples/lampu-ujung-gang/video-uji-terbaru.mp4`: video terbaru 30 detik/60 fps dan narasi, dengan adegan perempuan keluar bertahap. Folder ini berisi sumber, pose dan aset contoh; baca README folder sebelum menjalankan skrip.
- `examples/uji-gerak/`: uji karakter v4–v8 yang tersedia, berkas Blender v7/v8, skrip dan audit terbatas.

Contoh adalah hasil eksperimental stylized, bukan jaminan gerak manusia sempurna, 90% kemiripan atau tanpa tabrakan. Kode historis memerlukan dependensi eksternal dan penyesuaian path. Referensi TikTok tidak disertakan. Aset dan audio dalam contoh hanya disertakan untuk contoh proyek ini; hak pihak ketiga tidak otomatis dialihkan.

## Tekstur Poly Haven + normal map

Paket ini menyertakan tiga set CC0 (dinding bata, beton, dan kayu), masing-masing diffuse, roughness, dan normal OpenGL 1K. Lihat `references/TEXTURE-POLY-HAVEN.md`, `assets/polyhaven/SUMBER.md`, dan skrip contoh `scripts/polyhaven_materials.py`. Skrip contoh belum diuji dalam Blender untuk revisi paket ini; dukungan tekstur/normal pada renderer Rust harus diverifikasi. Video uji yang sudah ada tidak dirender ulang dengan tekstur baru.

## Acuan default dan Blender + Rust

Skill menggunakan referensi Kacaurajxz yang sudah tercatat di `references/KACAURAJXZ-REFERENSI.md`, tanpa meminta referensi lain. Bila memilih Rust, agent menggunakan Blender untuk aset/animasi dan Jolteon sebagai renderer Rust; ikuti `references/BLENDER-RUST.md`. Video referensi asli tidak dibundel, dan observasi yang tersedia bersifat terbatas.
