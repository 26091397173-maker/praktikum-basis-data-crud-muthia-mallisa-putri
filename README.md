# Praktikum Basis Data CRUD — Muthia Mallisa Putri

**Nama:** Muthia Mallisa Putri  
**NIM:** 26091397173  
**Kelas:** 2026E

Repository ini berisi implementasi sistem informasi perpustakaan dengan operasi **Create, Read, Update, Delete (CRUD)** serta pencatatan peminjaman dan pengembalian buku. Struktur dibuat dalam tiga pendekatan teknologi, dengan susunan dan penjelasan yang ditulis ulang untuk repository ini.

## Struktur proyek
- `db_perpustakaan.sql` — pembuatan database, tabel, relasi, dan data contoh.
- `perpus-php/` — aplikasi PHP menggunakan PDO.
- `perpus-flask/` — aplikasi Python Flask.
- `perpus-js/` — aplikasi Node.js dan Express.
- `docs/ANALISIS-AUTENTIKASI.md` — catatan analisis autentikasi dan perbedaannya dengan pesan session/flash.

## Fitur
1. Menampilkan dan mencari data buku.
2. Menambahkan, mengubah, dan menghapus buku.
3. Mencatat peminjaman berdasarkan anggota dan buku.
4. Mengurangi stok ketika buku dipinjam.
5. Mencatat pengembalian dan menambah stok kembali.
6. Menampilkan riwayat transaksi.

## Persiapan database
1. Jalankan MySQL melalui XAMPP atau layanan MySQL lain.
2. Import file `db_perpustakaan.sql` melalui phpMyAdmin atau terminal MySQL.
3. Database yang dibuat bernama `db_perpustakaan`.
4. Jika konfigurasi lokal berbeda, atur variabel `DB_HOST`, `DB_NAME`, `DB_USER`, dan `DB_PASS`.

## Menjalankan aplikasi
### PHP
Letakkan folder `perpus-php` di dalam `htdocs`, lalu buka `http://localhost/perpus-php/`.

### Flask
Masuk ke folder `perpus-flask`, buat virtual environment, jalankan `pip install -r requirements.txt`, lalu `python app.py`. Aplikasi berjalan pada `http://127.0.0.1:5000`.

### Node.js
Masuk ke folder `perpus-js`, jalankan `npm install`, kemudian `npm start`. Aplikasi berjalan pada `http://localhost:3000`.

> Catatan: jalankan satu implementasi pada satu waktu dan pastikan MySQL aktif. Kredensial database disesuaikan dengan konfigurasi komputer masing-masing. File ini merupakan source code; bukti tangkapan layar hasil pengujian perlu diambil setelah aplikasi dijalankan di lingkungan lokal.
