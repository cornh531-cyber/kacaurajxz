# Revisi 3D — status masih belum lulus
Blender 4.3.2, Cycles, 360×640, 12 fps, 360 frame, 2 samples + denoise (kompromi waktu render). Berkas perbaikan.blend dan perbaikan.py disertakan. Ada material Principled, bump noise, lampu area, karakter yang lebih detail, keyframe lengan/kaki/kepala dan lingkungan. Narasi ditempatkan per segmen.

**GAGAL QA / masih draf:**
- Pengujian AABB keempat sepatu untuk semua 360 frame menandai 253 pasangan frame/sepatu dengan batas bawah di bawah -0.01 m. Ini peringatan konservatif, bukan verifikasi penetrasi mesh yang sesungguhnya; kontak perlu diperbaiki dan dirender ulang. Lihat audit-perbaikan.json.
- Karakter dan payung masih perlu pemeriksaan tabrakan dan kontak tangan; animasi belum memakai rig IK atau gait production. Posisi lengan pada beberapa cuplikan tampak saling berdekatan.
- Analisis gerak penuh semua referensi belum dilaksanakan. Kemiripan 90% belum diukur dan tidak boleh diklaim.
- Gerakan membuka payung, ekspresi naratif, aksi melambaikan tangan dan transisi shot belum sesuai storyboard; 12 fps dan 2 samples bukan hasil produksi berkualitas tinggi.
- Video berakhir pada 30 detik; segmen narasi terakhir dipotong sekitar 0,18 detik menurut durasi berkas audio, sehingga perlu dimajukan atau dirender ulang.
- Belum dilakukan audit lengkap tabrakan seluruh mesh dan inspeksi visual semua frame.
