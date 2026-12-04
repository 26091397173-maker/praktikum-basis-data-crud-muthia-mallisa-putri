# Analisis Autentikasi pada Aplikasi Perpustakaan

## 1. Tujuan Pemeriksaan
Bagian ini membahas apakah aplikasi perpustakaan telah menyediakan mekanisme untuk mengenali pengguna dan membatasi akses. Pemeriksaan difokuskan pada source code PHP, Flask, Node.js/Express, serta struktur database yang tersedia.

## 2. Hasil Pemeriksaan
Fungsi utama yang tampak pada aplikasi adalah pengelolaan data buku dan transaksi peminjaman/pengembalian. Pada file aplikasi yang diperiksa belum ditemukan form login, proses pemeriksaan username dan password, tabel akun pengguna, penerbitan token, maupun middleware yang membatasi akses berdasarkan identitas pengguna.

| Komponen | Hasil pemeriksaan |
|---|---|
| Form login/register | Belum ditemukan pada file aplikasi yang diperiksa |
| Pemeriksaan akun pengguna | Belum ditemukan |
| Penyimpanan password dalam bentuk hash | Belum ditemukan implementasi akun/password |
| Session atau token login | Belum ditemukan mekanisme autentikasi pengguna |
| Notifikasi sementara | Fungsi flash pada Flask dipakai untuk pesan, bukan untuk memverifikasi identitas |
| Koneksi MySQL | Dipakai aplikasi untuk mengakses database, bukan sebagai login pengguna aplikasi |

## 3. Membedakan Autentikasi dan Koneksi Database
Username dan password MySQL merupakan informasi yang digunakan program untuk terhubung ke server database. Data tersebut berbeda dari akun milik orang yang menggunakan aplikasi perpustakaan. Autentikasi aplikasi harus memeriksa identitas pengguna, sedangkan koneksi database memberi izin kepada program untuk membaca atau mengubah data MySQL.

Fungsi flash pada Flask hanya membantu menampilkan pemberitahuan, misalnya pesan bahwa data berhasil disimpan. Notifikasi tersebut tidak memeriksa identitas dan tidak membatasi akses halaman.

## 4. Rancangan Jika Login Ditambahkan
Langkah berikut merupakan usulan pengembangan, bukan fitur yang diklaim sudah berjalan:
1. Pengguna memasukkan username/email dan password melalui halaman login.
2. Backend mencari akun yang sesuai di tabel pengguna.
3. Password yang dimasukkan diverifikasi terhadap hash yang tersimpan.
4. Jika cocok, server membuat session aman atau menerbitkan token yang memiliki masa berlaku.
5. Middleware memeriksa session/token sebelum mengizinkan akses ke halaman tertentu.
6. Saat logout, session diakhiri atau token dicabut sesuai mekanisme yang dipilih.

## 5. Rekomendasi Keamanan
- Simpan password sebagai hash menggunakan algoritma khusus password seperti Argon2id atau bcrypt.
- Letakkan secret key dan kredensial database di environment variables, bukan di source code publik.
- Gunakan HTTPS saat mengirim data login.
- Jika menggunakan cookie session, atur atribut `HttpOnly`, `Secure`, dan `SameSite`.
- Batasi akses berdasarkan peran jika aplikasi digunakan oleh petugas dan administrator.

## 6. Kesimpulan
Dari source code yang diperiksa, aplikasi berfokus pada CRUD perpustakaan dan transaksi peminjaman. Implementasi autentikasi pengguna belum ditemukan. Koneksi MySQL dan notifikasi flash mempunyai tujuan yang berbeda dari proses login. Jika aplikasi membutuhkan akun dan pembagian hak akses, fitur autentikasi perlu ditambahkan sebagai bagian pengembangan tersendiri.
