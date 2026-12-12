# Laporan video uji — Payung untuk Tetangga

Status: **PROTOTIPE — BELUM LULUS quality gate**. Naskah berdurasi 30 detik dengan narasi disetujui pengguna. Adegan orisinal dibuat di Blender 4.3.2 dengan renderer Workbench, 270 × 480, 12 fps, 360 frame. `demo.blend` dan `payung-untuk-tetangga.mp4` disertakan. Suara ditambahkan pada video setelah rendering.

Observasi dari empat frame sampel pada 3, 11, 20 dan 27 detik: kedua karakter terlihat dalam frame sampel setelah kamera disesuaikan; pemeriksaan ini tidak membuktikan semua frame bebas masalah.

Temuan terbuka:
- Gaya, kompleksitas karakter, shading dan detail lingkungan masih sederhana dibanding referensi; target kemiripan 90% belum terukur dan tidak dapat diklaim.
- Karakter bergeser tanpa siklus langkah, ekspresi terbatas, tidak ada lambaian tangan atau gerakan membuka payung; beberapa aksi dalam naskah belum divisualisasikan.
- Audio disisipkan sebagai satu track; sinkronisasi spesifik per adegan belum diperiksa atau dipastikan.
- Audit otomatis melaporkan **0 objek diperiksa**, karena tidak ada mesh yang ditandai `audit_grounded`; hasil tersebut bukan bukti bebas melayang/penetrasi. Belum ada deteksi tabrakan dan inspeksi visual semua frame.
- Tidak ada analisis menyeluruh atas gerak dan audio seluruh video referensi. Lihat `references/OBSERVASI.md`.

Diperlukan perbaikan animasi, staging, rig, materi, staging audio dan audit frame demi frame sebelum dapat dianggap memenuhi persyaratan produksi. Penilaian manual berdasarkan rubrik belum dilakukan.
