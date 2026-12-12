# Tekstur Poly Haven dan normal map

Untuk material realistis, gunakan aset PBR Poly Haven yang sesuai brief dan gaya, bukan mengandalkan warna datar. Pilih material serta resolusi sesuai shot, lalu lakukan uji render. Jangan meniru penampilan dengan klaim hasil jika tekstur belum diterapkan atau dirender.

## Isi paket
Di `assets/polyhaven/` ada 3 set gambar 1K JPEG yang diunduh dari Poly Haven: `brick_wall_04` (dinding bata), `concrete_floor_01` (lantai beton), `wood_floor_deck` (lantai kayu). Masing-masing berisi **diffuse**, **normal OpenGL**, dan **roughness**; sembilan file, hash MD5 dan URL tersimpan di `manifest.json`. Cek kesesuaian bentuk, skala fisik, UV dan tingkat keausan dengan lingkungan; bata tua/kayu dek bukan wajib untuk setiap rumah. Untuk close-up gunakan resolusi lebih tinggi jika dibutuhkan; aset 1K di sini bukan jaminan HD dekat.

## Blender: sambungan node yang benar
1. Unwrap mesh atau sediakan UV map yang tepat; cek seam, skala, stretching dan pengulangan, serta transform skala objek. Data UV yang sesuai wajib untuk tangent normal map.
2. `diff` sebagai **sRGB** → Principled BSDF **Base Color**.
3. `rough` sebagai **Non-Color** → **Roughness**; jangan colok ke base color. Material non-logam umumnya metallic = 0 kecuali referensi menunjukkan sebaliknya.
4. `nor_gl` sebagai **Non-Color** → node **Normal Map**, space **Tangent**, Strength awal sekitar 0.3–0.7 → input **Normal** Principled BSDF. Sesuaikan intensitas secara visual; jangan hubungkan gambar normal secara langsung ke input Normal tanpa konversi.
5. Gunakan UV/Mapping yang sama untuk seluruh map; test dengan lampu miring untuk melihat relief. Periksa arah normal, highlight, pola berulang, skala tekstur dan respons terhadap gerakan kamera. `nor_gl` adalah konvensi OpenGL; `nor_dx` memiliki sumbu hijau berlawanan. Jika hanya DirectX tersedia, balik channel hijau sebelum node normal sesuai konvensi engine.
6. Normal map mengubah pencahayaan permukaan, **bukan** siluet atau geometri nyata; gunakan displacement/bump dengan pengaturan yang sesuai jika perlu dan periksa biaya/artefak. AO opsional dan jangan digandakan secara berlebihan. Eksport glTF memerlukan dukungan UV dan PBR kompatibel; pack atau salin dependensi gambar.

`scripts/polyhaven_materials.py` membangun tiga node material contoh di Blender. Jalankan dari folder skill, misalnya:
```
blender -b scene.blend --python scripts/polyhaven_materials.py -- --apply-active brick_wall_04 --output scene-bertekstur.blend
```
Contoh tersebut memerlukan objek mesh aktif dengan UV map pada file `scene.blend`; tanpa `--apply-active`, material dibuat tanpa ditugaskan. `--strength 0.5` opsional. Simpan output ke nama baru. Skrip ini disediakan sebagai contoh dan belum diuji di Blender dalam pembaruan paket ini.

## Blender + renderer Rust
Persiapkan PBR/UV/normal map dalam Blender, lalu uji ekspor dan render memakai renderer yang dipilih. **Dukungan image texture dan normal map bergantung pada renderer, importer, versi, dan mode render**: verifikasi lewat dokumentasi dan render pembanding, jangan asumsi semua fitur Blender terbaca. Jika renderer Rust yang dipilih tidak mendukung peta normal, beri tahu pengguna dan sepakati alternatif yang didukung (misalnya render Blender atau baker/geometri), jangan mengklaim normal map aktif.

## Lisensi dan sumber
Aset Poly Haven didistribusikan sebagai **CC0**, terpisah dari lisensi Apache-2.0 kode/dokumentasi skill. Kredit tidak wajib untuk aset CC0, tetapi sumber dicantumkan di `assets/polyhaven/SUMBER.md`; syarat layanan API dan penggunaan API langsung berbeda dari lisensi aset dan harus diperiksa: https://polyhaven.com/license dan https://polyhaven.com/our-api . API meminta User-Agent unik; produk yang menampilkan konten menggunakan API langsung harus mencantumkan asal Poly Haven sesuai syaratnya. Jangan menyatakan Poly Haven mendukung atau mensponsori skill ini.
