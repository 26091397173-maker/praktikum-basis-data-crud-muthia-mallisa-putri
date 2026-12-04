# Praktikum Basis Data — CRUD Sistem Informasi Perpustakaan

**Nama:** Muthia Mallisa Putri  
**NIM:** 26091397173  
**Kelas:** 2026E

---

## Deskripsi Proyek

Repositori ini berisi aplikasi Sistem Informasi Perpustakaan untuk mengelola data buku serta transaksi peminjaman dan pengembalian buku. Aplikasi menggunakan database MySQL bernama `db_perpustakaan` dan dibuat dalam tiga implementasi bahasa pemrograman yang berbeda:

1. **PHP Native** (`perpus-php/`) — menggunakan PHP dan PDO untuk menghubungkan aplikasi dengan database MySQL.
2. **Python Flask** (`perpus-flask/`) — menggunakan Flask sebagai framework web Python, template Jinja, dan MySQL Connector.
3. **JavaScript / Node.js Express** (`perpus-js/`) — menggunakan Express sebagai framework server, EJS sebagai template, dan MySQL2 untuk koneksi database.

Setiap implementasi menyediakan pengelolaan data buku dan transaksi peminjaman/pengembalian dengan konsep CRUD (*Create, Read, Update, Delete*).

---

## Struktur Repositori

```text
praktikum-basis-data-crud/
├── perpus-php/                    # Implementasi PHP Native
│   ├── assets/css/style.css       # Tampilan dan desain aplikasi
│   ├── buku/
│   │   ├── index.php              # Menampilkan daftar buku
│   │   ├── _form.php              # Form tambah dan edit buku
│   │   ├── tambah.php              # Menambahkan data buku
│   │   ├── edit.php                # Mengubah data buku
│   │   └── hapus.php               # Menghapus data buku
│   ├── config/config.php          # Konfigurasi koneksi database
│   ├── includes/
│   │   ├── functions.php           # Fungsi bantuan dan validasi
│   │   ├── header.php              # Bagian header halaman
│   │   └── footer.php              # Bagian footer halaman
│   ├── peminjaman/
│   │   ├── index.php               # Daftar transaksi peminjaman
│   │   ├── tambah.php              # Menambah transaksi peminjaman
│   │   ├── kembalikan.php          # Memproses pengembalian buku
│   │   └── hapus.php               # Menghapus transaksi
│   └── index.php                   # Halaman utama PHP
│
├── perpus-flask/                   # Implementasi Python Flask
│   ├── app.py                      # Routing dan proses aplikasi
│   ├── db.py                       # Koneksi dan transaksi database
│   ├── validators.py               # Validasi input
│   ├── requirements.txt            # Daftar dependensi Python
│   ├── static/css/style.css        # Tampilan dan desain aplikasi
│   └── templates/
│       ├── base.html               # Template dasar halaman
│       ├── buku/
│       │   ├── index.html          # Daftar buku
│       │   └── form.html           # Form tambah/edit buku
│       └── peminjaman/
│           ├── index.html          # Daftar transaksi
│           └── tambah.html         # Form peminjaman
│
├── perpus-js/                      # Implementasi JavaScript / Express
│   ├── app.js                      # Server dan konfigurasi Express
│   ├── db.js                       # Koneksi database dan transaksi
│   ├── validators.js               # Validasi input
│   ├── package.json                # Konfigurasi dan dependensi Node.js
│   ├── package-lock.json           # Versi dependensi yang terkunci
│   ├── public/css/style.css        # Tampilan dan desain aplikasi
│   ├── routes/
│   │   ├── buku.js                 # Routing CRUD buku
│   │   └── peminjaman.js           # Routing transaksi peminjaman
│   └── views/
│       ├── buku/
│       │   ├── index.ejs           # Daftar buku
│       │   └── form.ejs            # Form tambah/edit buku
│       ├── peminjaman/
│       │   ├── index.ejs           # Daftar transaksi
│       │   └── tambah.ejs          # Form peminjaman
│       └── partials/
│           ├── header.ejs          # Header halaman
│           └── footer.ejs          # Footer halaman
│
├── screenshot/
│   ├── php/                        # Dokumentasi tampilan PHP
│   ├── flask/                      # Dokumentasi tampilan Flask
│   └── js/                         # Dokumentasi tampilan JavaScript
├── docs/                           # Dokumen analisis dan penjelasan program
├── db_perpustakaan.sql             # Struktur tabel dan data awal MySQL
├── .gitattributes                  # Pengaturan deteksi bahasa GitHub
├── .gitignore                      # Daftar file yang diabaikan Git
└── README.md                       # Dokumentasi repositori
```

---

## Teknologi yang Digunakan

- **PHP Native** — bahasa pemrograman untuk membangun aplikasi versi PHP.
- **Python Flask** — framework Python untuk menangani routing dan proses aplikasi web.
- **JavaScript / Node.js Express** — JavaScript pada sisi server untuk membangun aplikasi web.
- **MySQL** — DBMS untuk menyimpan data buku, anggota, dan peminjaman.
- **HTML, CSS, dan EJS/Jinja** — teknologi untuk menyusun tampilan aplikasi.

---

## Fitur Aplikasi

1. Menampilkan daftar buku dari database.
2. Menambahkan data buku baru.
3. Mengubah data buku.
4. Menghapus data buku.
5. Menampilkan daftar transaksi peminjaman.
6. Menambahkan transaksi peminjaman buku.
7. Memproses pengembalian buku dan memperbarui stok.
8. Melakukan validasi data sebelum disimpan.

---

## Database

Database yang digunakan bernama `db_perpustakaan`. Jalankan file `db_perpustakaan.sql` melalui MySQL atau phpMyAdmin sebelum menjalankan aplikasi. File tersebut berisi pembuatan database, tabel anggota, tabel buku, tabel peminjaman, serta data awal untuk pengujian.

---

## Cara Menjalankan Aplikasi

### 1. Persiapan Database
1. Jalankan MySQL melalui XAMPP atau layanan MySQL yang digunakan.
2. Buka phpMyAdmin.
3. Import file `db_perpustakaan.sql`.

### 2. PHP Native
1. Letakkan folder `perpus-php` di dalam folder `htdocs`.
2. Pastikan pengaturan database pada `perpus-php/config/config.php sesuai dengan komputer.
3. Buka `http://localhost/perpus-php/` melalui browser.

### 3. Python Flask
1. Masuk ke folder `perpus-flask`.
2. Install dependensi dengan `pip install -r requirements.txt`.
3. Atur variabel database jika konfigurasi lokal berbeda.
4. Jalankan `python app.py`.
5. Buka alamat lokal yang ditampilkan terminal (umumnya `http://127.0.0.1:5000`).

### 4. JavaScript / Node.js Express
1. Masuk ke folder `perpus-js`.
2. Install dependensi dengan `npm install`.
3. Atur variabel database jika konfigurasi lokal berbeda.
4. Jalankan `npm start`.
5. Buka `http://localhost:3000` melalui browser.

---

## Dokumentasi

Folder `screenshot/` mengelompokkan dokumentasi gambar berdasarkan implementasi PHP, Flask, dan JavaScript. Folder `docs/` berisi analisis autentikasi serta penjelasan alur program.
