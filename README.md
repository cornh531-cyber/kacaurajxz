# kacaurajxz-skill

Skill dan contoh untuk membantu agent merencanakan animasi 3D, gerak karakter, material Poly Haven, dan audit. Berisi video uji serta aset dan contoh source. Bukan generator video otomatis atau jaminan gerak sempurna.

## Instalasi melalui npm

Paket tersedia di https://www.npmjs.com/package/kacaurajxz-skill. Pastikan Node.js 18 atau lebih baru sudah terinstal.

```sh
npx kacaurajxz-skill install
# atau pilih direktori baru
npx kacaurajxz-skill install ./skill-animasi
```

Perintah menyalin isi skill tanpa menimpa folder yang telah ada. Lalu baca `README.md` dan `SKILL.md` dalam folder hasil. Alternatif pemasangan CLI: `npm install -g kacaurajxz-skill`, kemudian `kacaurajxz install`.

Node.js 18+ diperlukan untuk penyalinan. Blender, FFmpeg dan renderer Rust merupakan dependensi terpisah, bila dibutuhkan. Skrip material dan renderer yang disertakan perlu diuji dan disesuaikan, seperti dijelaskan README skill. Video contoh belum menggunakan tekstur Poly Haven baru.

Kode dan dokumentasi paket: Apache-2.0. Tekstur Poly Haven: CC0; lihat `THIRD-PARTY.md` dan `skill/assets/polyhaven/SUMBER.md`. Video, audio dan aset contoh hanya digunakan sesuai hak yang berlaku, bukan otomatis di bawah lisensi Apache-2.0.

## Struktur repositori GitHub

- `skill/`: instruksi skill, referensi, contoh video, proyek Blender, dan tekstur.
- `bin/`: CLI penyalin folder skill.
- `package.json`: konfigurasi paket npm.
- `THIRD-PARTY.md` dan `skill/assets/polyhaven/SUMBER.md`: lisensi dan sumber aset pihak ketiga.

Untuk menggunakan tanpa npm, salin folder `skill/` ke proyek dan minta agent membaca `skill/SKILL.md`. Jangan mengunggah token, kata sandi, atau file konfigurasi npm pribadi ke repositori.

## Referensi dan Rust

Skill menggunakan referensi Kacaurajxz bawaan, tidak meminta referensi tambahan. Pilihan Blender + Rust dikerjakan menggunakan Blender dan renderer Jolteon Rust; baca `skill/references/BLENDER-RUST.md` dan `skill/references/KACAURAJXZ-REFERENSI.md`. Video asli 15 referensi tidak ikut dibundel, jadi cakupan analisis terdokumentasi terbatas. Perubahan ini hanya berlaku pada ZIP repositori ini; npm 1.0.0 tidak berubah otomatis.
