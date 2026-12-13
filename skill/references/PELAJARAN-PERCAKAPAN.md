# Ringkasan kebutuhan dan koreksi pengguna

Catatan yang bisa dipakai ulang untuk video baru, bukan spesifikasi yang selalu mengesampingkan brief terbaru. Video referensi TikTok sempat diunduh dan dilihat sebagai sampel gambar; sumber tidak disertakan dan analisis gerak/audio penuh maupun 90% kemiripan tidak diverifikasi. Jangan menyalin cerita/karakter/aset referensi tanpa izin.

## Alur kerja wajib
- Tanyakan durasi dan apakah ingin suara, berikut jenis suara, bahasa, rasio, gaya dan naskah. Jika naskah user tersedia, gunakan; kalau belum, susun dan **tunggu persetujuan** sebelum produksi.
- Blender wajib; saat user memilih Rust, gabungkan Blender untuk persiapan/ekspor pose dengan renderer Jolteon Rust; upayakan setup jika belum tersedia, bukan menyebut Blender sebagai Rust. Jangan klaim Rust otomatis memperbaiki visual.
- Target inspeksi: bersih, rapi dan tidak ada penetrasi, elemen salah posisi/melayang atau keluar batas tanpa alasan. Jika tidak lolos atau tak terverifikasi, laporkan; jangan klaim audit sukses.

## Koreksi visual dan gerak
- Video awal dianggap terlalu kasar, sedikit tekstur/shader, karakter kaku, detail latar miskin; minta material, detail dan warna lebih kaya, outline, tekstur agak realistis, pencahayaan, environment dan HD.
- Arah pandang tubuh harus mengikuti arah berjalan. Kaki dan perut mesti tersambung; jaga bentuk karakter blocky dengan bevel halus sesuai gaya, bukan kaku atau kasar.
- Wajah tidak boleh terlalu panjang, selebar piring atau melewati kerudung; proporsi kepala/hijab jangan terlalu besar dan siluet harus terbaca.
- Kaki tidak mengambang, langkah jangan tersendat, kaki menyentuh lantai; referensi gerak manusia dicari namun video yang ditemukan tidak berhasil diakses. FPS berubah dari 30 ke **60 fps** atas permintaan user, tetapi kualitas gerak tetap harus dievaluasi.
- Payung dan genggaman harus halus dan realistis, tangan tidak menembus tangan orang lain, hujan tidak terlalu besar atau lambat.
- Pada Lampu di Ujung Gang, mengetuk harus menghadap pintu dan tangan menyentuhnya; rumah perlu ruang interior dan isi yang dapat terlihat, environment perlu pohon/lapangan. Rumah/interior kemudian diperbesar.
- Perempuan tidak boleh hilang setelah masuk; putaran harus memakai langkah dan pergeseran berat, bukan tubuh diputar mendadak. Perempuan sebelumnya muncul mendadak; revisi terakhir menempatkannya di balik pintu lalu berjalan keluar.

## Status percobaan
- Uji langkah v7: 150 frame, metrik stance berbasis proxy yang dilaporkan saat pengujian; tidak mengukur keseluruhan collision. Uji payung v8: 3 detik, 60 fps, bukan video cerita lengkap; audit sederhana kontak dan slip bukan bukti genggaman sempurna.
- Video Lampu terbaru 30 detik/60 fps dengan audio; adegan keluar perempuan sekitar detik 18 diperbaiki. Ini masih stylized/procedural, tidak diverifikasi realisme manusia, 90% kemiripan atau zero collision. Renderer sebelumnya melaporkan strict FAIL karena kriteria visibilitas/tepi, bukan hasil audit lulus; detail tercatat dalam laporan.
