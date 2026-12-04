# Analisis Autentikasi Repository

## 1. Ruang Lingkup Pemeriksaan

Repository ini diperiksa pada branch `main`. Pada saat analisis dilakukan, isi repository hanya terdiri dari `README.md`. Belum terdapat source code aplikasi, folder backend/frontend, konfigurasi database, maupun file autentikasi.

Karena itu, analisis ini **tidak menyatakan bahwa aplikasi sudah memiliki sistem login**. Kesimpulan yang dapat dipastikan dari isi repository saat ini adalah autentikasi belum dapat ditemukan atau diverifikasi karena kode aplikasinya belum diunggah.

## 2. Komponen Autentikasi

| Komponen | Kondisi pada repository ini |
|---|---|
| Form login/register | Belum tersedia |
| Backend untuk memeriksa username dan password | Belum tersedia |
| Tabel pengguna (users) | Belum ada file skema database yang dapat diperiksa |
| Password hashing | Belum dapat diverifikasi |
| Session atau cookie autentikasi | Belum tersedia |
| Token akses (misalnya JWT) | Belum tersedia |
| Middleware/route protection | Belum tersedia |
| Logout | Belum tersedia |

Dengan demikian, belum ada komponen autentikasi yang bisa ditunjuk ke file atau fungsi tertentu di repository ini.

## 3. Alur Request Autentikasi

Belum ada alur request autentikasi yang berjalan pada repository ini. Secara khusus, belum ditemukan endpoint login, proses validasi kredensial, pembuatan session/token, maupun pemeriksaan akses pada halaman yang dilindungi.

Jika fitur autentikasi ditambahkan kelak, alur yang disarankan adalah:

1. Pengguna mengisi username/email dan password pada form login.
2. Browser mengirim data login melalui HTTPS ke endpoint backend.
3. Backend mencari akun berdasarkan username/email.
4. Backend memverifikasi password dengan password hash yang tersimpan, bukan membandingkan password teks biasa.
5. Jika valid, backend membuat session yang aman atau menerbitkan token dengan masa berlaku.
6. Browser menyimpan session ID dalam cookie yang aman, atau aplikasi mengirim token pada request berikutnya sesuai rancangan autentikasi.
7. Middleware memeriksa session/token sebelum mengizinkan akses ke halaman atau endpoint privat.
8. Saat logout, session diakhiri atau token dicabut/dihentikan sesuai mekanisme yang digunakan.

**Catatan:** langkah-langkah di atas adalah rancangan umum untuk pengembangan berikutnya, bukan fitur yang sudah berjalan di repository ini.

## 4. Penanganan Kredensial dan Token

Pada repository ini belum ditemukan kredensial pengguna maupun token autentikasi. Karena itu, belum ada bukti mengenai cara password disimpan, cara token dibuat, atau bagaimana token diverifikasi.

Praktik yang disarankan apabila autentikasi dikembangkan:

- Simpan password dalam bentuk hash menggunakan algoritma khusus password seperti Argon2id atau bcrypt; jangan menyimpan password asli.
- Simpan konfigurasi rahasia seperti secret key dan kredensial database pada environment variables, bukan di source code yang dipublikasikan.
- Gunakan HTTPS untuk mengirim kredensial.
- Jika menggunakan session cookie, aktifkan atribut `HttpOnly`, `Secure`, dan `SameSite` yang sesuai.
- Jika menggunakan token, tetapkan masa berlaku, validasi signature dan claims, serta mekanisme pencabutan/rotasi bila diperlukan.
- Jangan menaruh password, API key, atau token rahasia di repository maupun log.

## 5. Perbandingan dengan Repository Referensi

Repository referensi yang diperiksa adalah [Alkyy4/praktikum-basis-data-crud](https://github.com/Alkyy4/praktikum-basis-data-crud). Pemeriksaan beberapa file menunjukkan bahwa repository referensi tersebut juga merupakan aplikasi CRUD perpustakaan, tetapi bagian yang diperiksa tidak menunjukkan autentikasi pengguna:

- **Flask:** `perpus-flask/app.py` berisi route CRUD buku dan peminjaman. Tidak ditemukan route login atau pemeriksaan identitas pengguna. `app.secret_key` digunakan oleh Flask untuk fitur flash/session, bukan bukti bahwa login sudah tersedia.
- **Node.js/Express:** `perpus-js/app.js` mengatur route buku dan peminjaman serta pesan flash melalui cookie. Cookie flash tersebut hanya menyimpan pesan sementara; itu bukan token login atau mekanisme otorisasi.
- **PHP:** `perpus-php/includes/functions.php` memanggil `session_start()` dan memakai session untuk menyimpan pesan flash sementara. Tidak ditemukan proses login atau pemeriksaan hak akses pada file yang diperiksa. `config/config.php` mengatur koneksi database, bukan autentikasi pengguna.

Jadi, session atau cookie yang dipakai untuk pesan flash tidak boleh disamakan dengan session/token autentikasi. Kredensial database juga berbeda dari kredensial akun pengguna aplikasi.

## 6. Kesimpulan

Berdasarkan file yang tersedia, repository milik Muthia saat ini belum berisi source code aplikasi dan belum mengimplementasikan autentikasi yang dapat dianalisis. Repository referensi juga memiliki fitur CRUD, tetapi file-file yang diperiksa tidak memperlihatkan fitur login atau token autentikasi; session/cookie yang ditemukan digunakan untuk pesan flash.

Agar analisis autentikasi aktual dapat dilakukan, source code aplikasi dan skema database perlu diunggah terlebih dahulu. Setelah itu, komponen, alur request, serta pengelolaan kredensial/token dapat dijelaskan berdasarkan implementasi nyata, bukan asumsi.
