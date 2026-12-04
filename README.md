# Praktikum Basis Data CRUD — Muthia Mallisa Putri

**Nama:** Muthia Mallisa Putri  
**NIM:** 26091397173  
**Kelas:** 2026E

## Deskripsi Proyek
Proyek ini berisi contoh sistem informasi perpustakaan untuk mengelola data buku, anggota, dan transaksi peminjaman. Data disimpan menggunakan MySQL, sedangkan aplikasi disediakan dalam tiga implementasi, yaitu PHP Native, Python Flask, dan Node.js/Express. Ketiganya menerapkan kebutuhan pengelolaan data yang serupa dengan pendekatan pemrograman yang berbeda.

## Tujuan
- Menerapkan operasi CRUD pada data perpustakaan.
- Memahami penggunaan primary key dan foreign key dalam relasi tabel.
- Mengolah input menggunakan query database yang terparameter.
- Mengelola transaksi peminjaman dan pengembalian serta perubahan stok buku.
- Membandingkan penerapan akses basis data pada PHP, Flask, dan Express.

## Struktur Repositori
```text
praktikum-basis-data-crud/
├── perpus-php/          # Implementasi PHP Native
├── perpus-flask/        # Implementasi Python Flask
├── perpus-js/           # Implementasi Node.js / Express
├── screenshot/
│   ├── php/             # Dokumentasi visual versi PHP
│   ├── flask/           # Dokumentasi visual versi Flask
│   └── js/              # Dokumentasi visual versi Node.js
├── db_perpustakaan.sql  # Skema dan data awal MySQL
├── docs/                # Analisis dan penjelasan program
└── README.md
```

## Teknologi yang Digunakan
1. **PHP Native** — mengolah permintaan dari halaman dan menjalankan query MySQL menggunakan PDO.
2. **Python Flask** — mengatur halaman dan proses melalui route Flask serta koneksi MySQL.
3. **Node.js / Express** — menangani route aplikasi menggunakan Express dan koneksi database MySQL secara asynchronous.
4. **MySQL** — menyimpan data anggota, buku, dan peminjaman.

## Struktur Database
Database `db_perpustakaan` memiliki tiga tabel utama:
- **anggota** menyimpan informasi anggota perpustakaan.
- **buku** menyimpan informasi koleksi buku dan jumlah stok.
- **peminjaman** mencatat anggota, buku, tanggal transaksi, dan status pengembalian.

Tabel peminjaman terhubung dengan tabel anggota dan buku melalui foreign key. Relasi tersebut menghubungkan transaksi dengan data anggota serta koleksi yang dipinjam.

## Fitur Utama
1. Menampilkan daftar buku yang tersimpan di database.
2. Mencari buku berdasarkan informasi yang tersedia.
3. Menambahkan koleksi buku.
4. Mengubah informasi buku.
5. Menghapus data buku dengan memperhatikan relasi antartabel.
6. Mencatat transaksi peminjaman buku.
7. Memproses pengembalian dan memperbarui stok buku.

## Alur Program
Aplikasi mengambil data buku dari database untuk ditampilkan kepada pengguna. Ketika pengguna mengisi formulir, data diteruskan ke proses pada sisi server untuk divalidasi dan diproses. Perubahan data kemudian disimpan ke MySQL. Pada transaksi peminjaman, sistem perlu memeriksa ketersediaan stok sebelum mencatat transaksi. Saat pengembalian dilakukan, status transaksi diperbarui dan jumlah stok disesuaikan kembali.

## Menjalankan Aplikasi
1. Aktifkan server MySQL, misalnya melalui XAMPP.
2. Import file `db_perpustakaan.sql` melalui phpMyAdmin atau terminal MySQL.
3. Pastikan nama database yang digunakan adalah `db_perpustakaan`.
4. Sesuaikan konfigurasi host, nama database, username, dan password dengan pengaturan MySQL lokal.

### PHP
Letakkan folder `perpus-php` di dalam direktori `htdocs`, kemudian buka `http://localhost/perpus-php/` melalui browser.

### Flask
Masuk ke folder `perpus-flask`, jalankan `pip install -r requirements.txt`, kemudian jalankan `python app.py`. Alamat default aplikasi adalah `http://127.0.0.1:5000`.

### Node.js / Express
Masuk ke folder `perpus-js`, jalankan `npm install`, kemudian jalankan `npm start`. Alamat default aplikasi adalah `http://localhost:3000`.

## Dokumentasi
Folder `screenshot/` mengelompokkan gambar dokumentasi berdasarkan implementasi aplikasi, sedangkan folder `docs/` berisi uraian analisis dan alur program.
