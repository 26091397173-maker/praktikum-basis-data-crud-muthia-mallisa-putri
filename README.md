# Praktikum Basis Data — Sistem Informasi Perpustakaan (CRUD Multi-Stack)

**Identitas Mahasiswa:**
- **Nama:** Muthia Mallisa Putri
- **NIM:** 26091397173
- **Kelas:** 2026E

---

## Deskripsi Proyek
Repositori ini berisi implementasi aplikasi **Sistem Informasi Perpustakaan** untuk mengelola data buku serta transaksi peminjaman dan pengembalian buku menggunakan database MySQL (`db_perpustakaan`). Aplikasi dibuat menggunakan tiga *tech stack* berbeda agar proses pengelolaan data dapat dipelajari melalui beberapa bahasa dan framework:

1. **PHP Native** (`perpus-php/`) — implementasi aplikasi menggunakan PHP dan PDO untuk mengakses database MySQL.
2. **Python Flask** (`perpus-flask/`) — implementasi aplikasi menggunakan Flask sebagai web framework Python.
3. **JavaScript / Node.js Express** (`perpus-js/`) — implementasi aplikasi menggunakan JavaScript pada sisi server dengan Express.

Ketiga implementasi memiliki tujuan yang sama, yaitu menerapkan operasi CRUD (*Create, Read, Update, Delete*) pada sistem perpustakaan. Data utama yang dikelola meliputi data buku, anggota, dan peminjaman.

---

## Struktur Repositori
```text
praktikum-basis-data-crud/
├── perpus-php/          # Implementasi aplikasi menggunakan PHP Native
├── perpus-flask/        # Implementasi aplikasi menggunakan Python Flask
├── perpus-js/           # Implementasi aplikasi menggunakan JavaScript / Express
├── screenshot/
│   ├── php/             # 15 file dokumentasi tampilan PHP
│   ├── flask/           # 15 file dokumentasi tampilan Flask
│   └── js/              # 15 file dokumentasi tampilan JavaScript
├── docs/                # Analisis autentikasi dan penjelasan alur program
├── db_perpustakaan.sql  # Struktur tabel dan data awal database MySQL
├── .gitattributes       # Pengaturan deteksi bahasa pada GitHub
└── README.md            # Dokumentasi utama repositori
```

---

## Teknologi yang Digunakan
- **PHP** — bahasa pemrograman untuk implementasi aplikasi PHP Native.
- **Python** — bahasa pemrograman yang digunakan bersama framework Flask.
- **JavaScript** — digunakan pada implementasi server Node.js dengan Express.
- **MySQL** — sistem manajemen basis data untuk menyimpan data perpustakaan.

---

## Gambaran Fitur
1. Menampilkan data buku yang tersimpan di database.
2. Menambahkan data buku baru.
3. Mengubah informasi buku.
4. Menghapus data buku.
5. Mengelola data anggota dan transaksi peminjaman sesuai implementasi aplikasi.
6. Mencatat proses pengembalian buku dan perubahan status transaksi.

---

## Database
Database yang digunakan bernama `db_perpustakaan`. File `db_perpustakaan.sql` berisi perintah untuk membuat struktur database dan mengisi data awal. Database menjadi tempat penyimpanan data yang digunakan oleh aplikasi.

---

## Dokumentasi
Folder `screenshot/` berisi gambar tampilan aplikasi yang dikelompokkan berdasarkan implementasi PHP, Flask, dan JavaScript. Folder `docs/` berisi dokumen analisis serta penjelasan alur program.
