# Praktikum Basis Data CRUD — Muthia Mallisa Putri

**Nama:** Muthia Mallisa Putri  
**NIM:** 26091397173  
**Kelas:** 2026E

## Deskripsi Proyek
Proyek ini mengembangkan contoh sistem informasi perpustakaan untuk mengelola koleksi buku dan aktivitas peminjaman. Data disimpan dalam MySQL, sedangkan proses pengelolaan dibuat dalam tiga versi aplikasi: PHP, Python Flask, dan JavaScript menggunakan Node.js/Express. Ketiga versi memiliki kebutuhan fungsi yang sama, tetapi cara menangani request dan mengakses database disesuaikan dengan teknologi yang digunakan.

## Tujuan
- Mempraktikkan operasi CRUD pada data buku.
- Menghubungkan tabel melalui primary key dan foreign key.
- Menggunakan query terparameter untuk memproses input.
- Mengelola peminjaman dan pengembalian dengan memperhatikan jumlah stok.
- Membandingkan penerapan fungsi basis data pada tiga lingkungan pemrograman.

## Susunan Folder
- `db_perpustakaan.sql` — membuat database, tabel, relasi, dan data awal.
- `perpus-php/` — versi PHP yang memproses formulir dan query MySQL dari sisi server.
- `perpus-flask/` — versi Python Flask; setiap URL diarahkan ke fungsi route yang memproses request dan hasil query.
- `perpus-js/` — versi Node.js/Express; route menerima request dan mengakses MySQL menggunakan library mysql2 secara asynchronous.
- `docs/` — berisi penjelasan alur kerja dan catatan analisis fitur.
- `screenshot/referensi-rizky/` — berisi gambar dari repository Rizky sebagai bahan referensi, bukan bukti pengujian aplikasi milik repository ini.

## Struktur Database
Database `db_perpustakaan` menggunakan tiga tabel utama:
1. **anggota** menyimpan identitas peminjam.
2. **buku** menyimpan informasi koleksi, seperti judul, pengarang, penerbit, tahun terbit, dan stok.
3. **peminjaman** mencatat anggota yang meminjam buku, tanggal transaksi, dan status pengembalian.

Tabel peminjaman memiliki hubungan ke tabel anggota dan buku melalui foreign key. Hubungan ini memungkinkan riwayat transaksi ditampilkan bersama nama anggota dan judul buku, sekaligus menjaga agar referensi data tetap konsisten.

## Fitur
1. **Menampilkan data:** mengambil daftar buku dan riwayat peminjaman dari database.
2. **Pencarian:** menyaring buku berdasarkan judul atau pengarang.
3. **Menambah data:** menyimpan koleksi buku baru dan transaksi peminjaman.
4. **Mengubah data:** memperbarui informasi buku yang sudah tersimpan.
5. **Menghapus data:** menghapus buku dengan tetap mengikuti aturan relasi database.
6. **Pengelolaan stok:** mengurangi stok saat peminjaman berhasil dan menambahnya kembali ketika buku dikembalikan.

## Alur Kerja
Ketika halaman daftar buku dibuka, aplikasi mengambil isi tabel buku lalu menyajikannya dalam bentuk tabel. Jika pencarian digunakan, kata kunci membatasi data yang ditampilkan. Data dari formulir tambah atau ubah diteruskan ke bagian server untuk disimpan ke MySQL. Pada peminjaman, ketersediaan stok diperiksa sebelum transaksi dicatat. Pengembalian mengubah status transaksi dan memulihkan jumlah stok.

## Menjalankan Aplikasi
1. Aktifkan MySQL, misalnya melalui XAMPP.
2. Import `db_perpustakaan.sql` melalui phpMyAdmin atau terminal MySQL.
3. Pastikan database bernama `db_perpustakaan`.
4. Sesuaikan `DB_HOST`, `DB_NAME`, `DB_USER`, dan `DB_PASS` jika pengaturan MySQL lokal berbeda.

### PHP
Simpan folder `perpus-php` di dalam `htdocs`, lalu akses `http://localhost/perpus-php/`.

### Flask
Masuk ke folder `perpus-flask`, pasang dependensi dengan `pip install -r requirements.txt`, lalu jalankan `python app.py`. Alamat default: `http://127.0.0.1:5000`.

### Node.js/Express
Masuk ke folder `perpus-js`, jalankan `npm install`, kemudian `npm start`. Alamat default: `http://localhost:3000`.

## Catatan Pengujian
Source code sudah disusun di repository, tetapi gambar dalam folder referensi berasal dari repository Rizky. Untuk dijadikan bukti pengujian pribadi, aplikasi perlu dijalankan pada komputer sendiri dan screenshot diambil dari hasil percobaan tersebut.
