# Panduan gerak manusia dan interaksi

Panduan produksi untuk karakter stylized yang bergerak meyakinkan; bukan rekaman motion capture dan bukan jaminan akurat secara biomekanik. Utamakan referensi Kacaurajxz yang sudah disediakan; jangan meminta atau mencari video tambahan kecuali user meminta. Catat apa yang benar-benar dapat diamati dan keterbatasannya.

## 1. Blocking dan tujuan
Tentukan aksi, arah perhatian dan tujuan karakter; beri titik awal, tujuan, orientasi, jalur jalan, posisi kaki dan jarak lingkungan. Pastikan postur tak terputus antara pinggul, paha, lutut, betis, sepatu dan batang tubuh. Buat pose kontak, transfer beban, passing, langkah, berhenti; tampilkan pose bergerak dan uji sebelum memoles.

## 2. Gait
- Mulai dengan siklus langkah bergantian: **stance/tumpuan** dan **swing/ayunan**. Pada jalan biasa stance sering sekitar 60% siklus, bukan angka wajib; sesuaikan usia, ritme, sepatu, kecepatan dan karakter. Pastikan ada penopang ketika diperlukan.
- Kaki yang menapak harus stabil di koordinat dunia; pindahkan pinggul/badan di atas kaki, angkat kaki ayun secara masuk akal, mendarat dengan arah dan kecepatan yang benar. Kurangi foot sliding dan periksa kontak sepanjang frame.
- Tambahkan rotasi tumit-ke-ujung kaki, pembengkokan lutut, ayunan lengan berlawanan, sedikit perputaran panggul/bahu dan pergeseran berat yang halus bila rig mendukung. Jangan memaksakan angka baku sebagai realisme.
- Hubungkan panjang/tempo langkah dengan jarak root. Pastikan tidak menghadap kamera ketika bergerak ke samping; arah tubuh, kaki dan tujuan harus koheren. Transisikan mulai, melambat dan berhenti; periksa kaki menyatu dengan badan, tidak melayang/menembus tanah.
- 60 fps meningkatkan sampling, bukan otomatis gerak halus; lihat juga kecepatan normal, slow motion dan frame-by-frame. 30 fps juga dapat halus jika diinginkan user.

## 3. Berputar, mengetuk dan memegang
- Untuk berbelok, rencanakan kontak kaki; pergeseran berat dan beberapa langkah pivot/arc, lalu orientasi kepala/badan mengikuti tujuan. Hindari rotasi seluruh badan 180° dalam satu frame. Cocokkan awal/akhir pose untuk mencegah snap. Uji dari beberapa kamera.
- Mengetuk: posisikan badan menghadap pintu, ukur posisi buku jari dan bidang permukaan secara nyata di world space. Dekatkan tangan, lakukan kontak singkat berulang, tarik kembali; pastikan siku/bahu mengikuti dan tidak melayang atau menembus pintu. Bbox hanya proxy.
- Payung: satu sumbu batang kontinu, kanopi melengkung halus, genggaman dan jari mengikuti handle, tangan/lengan bergerak bersama pegangan, tidak menembus tangan karakter lain. Audit ujung gagang, batang, tangan, kanopi dan siluet dari samping/depan. Pusat telapak sejajar sumbu bukan bukti genggaman.

## 4. Pintu dan karakter lain
Karakter sudah berada di balik pintu sebelum bisa terlihat. Buka pintu cukup jauh sebelum karakter berjalan melalui ambang. Animasikan root dan kaki secara kontinu, beri ruang dari daun pintu, kusen dan perabot; cek bahwa karakter tidak menembus pintu saat berayun. Saat berpaling, beri pose transisi; setelah keluar ia tetap berada dalam adegan sesuai cerita, tidak menghilang tiba-tiba. Jika suatu karakter mulai terlihat karena objek sebelumnya menghalanginya, pastikan occlusion dan siluet masuk akal di setiap frame.

## 5. Audit realistis dan keselamatan batas
Evaluasi *setiap frame* secara otomatis bila memungkinkan: penopang, displacement world-space kaki saat stance, ketinggian sol terhadap permukaan, interval kontak, jarak tangan-target, batas kamera, bbox kandidat collision, rasio frame, timing dan durasi. Gunakan collision mesh/swept volume bila tersedia, lalu tinjau visual tiap shot, sambungan/putaran, kaki, tangan, wajah dan benda pada kecepatan normal serta frame penting. Pisahkan occlusion yang disengaja dari clipping tak disengaja. Jangan anggap 0 flag bbox berarti 0 collision: bbox konservatif, hanya objek diuji, dan tidak mengamati semua mesh/frame. Jika tes gagal/tidak ada, laporkan terbuka dan jangan tandai lulus.

## Referensi metode
- https://www.physio-pedia.com/The_Gait_Cycle — istilah fase gait, kira-kira 60/40 untuk jalan tipikal; bukan standar semua karakter.
- Video referensi gerak manusia yang ditemukan sebelumnya tidak berhasil diunduh; **tidak diklaim ditonton**.
