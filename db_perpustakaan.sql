CREATE DATABASE IF NOT EXISTS db_perpustakaan CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE db_perpustakaan;
CREATE TABLE IF NOT EXISTS anggota (id_anggota CHAR(4) PRIMARY KEY, nama VARCHAR(80) NOT NULL, alamat VARCHAR(150), tgl_daftar DATE NOT NULL);
CREATE TABLE IF NOT EXISTS buku (id_buku CHAR(4) PRIMARY KEY, judul VARCHAR(120) NOT NULL, pengarang VARCHAR(80) NOT NULL, penerbit VARCHAR(80), tahun_terbit SMALLINT, stok INT NOT NULL DEFAULT 0 CHECK (stok >= 0));
CREATE TABLE IF NOT EXISTS peminjaman (id_pinjam INT AUTO_INCREMENT PRIMARY KEY, id_anggota CHAR(4) NOT NULL, id_buku CHAR(4) NOT NULL, tgl_pinjam DATE NOT NULL, tgl_kembali DATE NULL, status ENUM('dipinjam','kembali') NOT NULL DEFAULT 'dipinjam', CONSTRAINT fk_pinjam_anggota FOREIGN KEY(id_anggota) REFERENCES anggota(id_anggota), CONSTRAINT fk_pinjam_buku FOREIGN KEY(id_buku) REFERENCES buku(id_buku));
INSERT IGNORE INTO anggota VALUES ('A001','Andi Pratama','Surabaya','2026-01-10'),('A002','Siti Rahmawati','Sidoarjo','2026-01-12'),('A003','Dewi Lestari','Gresik','2026-02-01');
INSERT IGNORE INTO buku VALUES ('B001','Dasar-Dasar Basis Data','Muthia Learning','Informatika',2022,5),('B002','Algoritma Pemrograman','R. Munir','Informatika',2021,4),('B003','Pengantar Sistem Informasi','A. Kadir','Andi',2023,3);
