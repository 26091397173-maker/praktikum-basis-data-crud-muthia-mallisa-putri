# Penjelasan Alur Program

Dokumen ini menerangkan alur kerja sistem perpustakaan dengan susunan penjelasan yang dibuat untuk repository ini. Pembahasan berfokus pada hubungan antara formulir, proses di sisi server, dan penyimpanan data MySQL.

## 1. Menyiapkan Database
File SQL digunakan untuk membentuk database dan tabel yang diperlukan. Tabel anggota berisi data calon peminjam, tabel buku menyimpan koleksi beserta stoknya, sedangkan tabel peminjaman mencatat buku yang dipinjam, siapa peminjamnya, tanggal transaksi, dan status pengembalian. Foreign key menghubungkan transaksi dengan data anggota serta buku yang terkait.

## 2. Menampilkan Koleksi Buku
Ketika halaman awal diakses, program menjalankan query untuk membaca data buku. Hasil pembacaan kemudian disusun menjadi tabel agar informasi koleksi dapat diperiksa. Pada Flask, fungsi route mengambil hasil query dari konektor MySQL lalu mengirimkannya ke template. Pada Express, route menjalankan query asynchronous melalui mysql2 dan menyusun hasilnya menjadi tampilan HTML. Pada PHP, proses pembacaan dilakukan oleh kode server sebelum halaman dikirim ke browser.

## 3. Melakukan Pencarian
Pengguna dapat mengisi kata kunci untuk mencari judul atau nama pengarang. Program menggunakan nilai tersebut sebagai parameter query sehingga hasil yang ditampilkan hanya data yang sesuai. Cara ini juga lebih baik daripada menyisipkan input pengguna secara langsung ke dalam teks perintah SQL.

## 4. Menambah dan Mengubah Buku
Formulir penambahan meminta informasi buku seperti ID, judul, pengarang, penerbit, tahun terbit, dan stok. Setelah formulir dikirim, server menjalankan perintah INSERT untuk membuat catatan baru. Pada proses perubahan, data buku diambil terlebih dahulu berdasarkan ID. Nilai lama ditampilkan kembali di formulir, kemudian perintah UPDATE menyimpan perubahan pada catatan yang sama.

## 5. Menghapus Data Buku
Penghapusan dilakukan dengan memilih ID buku yang akan dihapus. Database dapat menolak proses ini jika buku masih digunakan dalam catatan peminjaman. Penolakan tersebut terjadi karena foreign key menjaga agar data transaksi tidak kehilangan referensi ke buku yang pernah dipinjam.

## 6. Mencatat Peminjaman
Program menampilkan pilihan anggota dan buku yang masih tersedia. Setelah pengguna mengirim formulir, stok buku diperiksa dan dikurangi. Jika pengurangan stok berhasil, sistem menyimpan transaksi peminjaman. Penggunaan transaksi database membantu menjaga agar perubahan stok dan pencatatan pinjaman tidak terpisah apabila terjadi kesalahan di tengah proses.

## 7. Memproses Pengembalian
Transaksi yang masih berstatus dipinjam dapat diproses sebagai pengembalian. Sistem mengubah status menjadi kembali, mengisi tanggal pengembalian, dan menambah stok buku. Status transaksi perlu diperiksa agar satu transaksi tidak diproses sebagai pengembalian berulang kali.

## 8. Perbedaan Penerapan Teknologi
- **PHP:** server PHP menerima data formulir, menjalankan logika program dan query MySQL, kemudian mengirimkan halaman hasil ke browser.
- **Flask:** URL dihubungkan dengan fungsi route. Fungsi tersebut membaca request, menjalankan operasi database, dan merender halaman.
- **Node.js/Express:** route Express menangani request dan mengakses database dengan mysql2. Operasi database dijalankan secara asynchronous.

Ketiganya mempunyai tujuan pengolahan data yang sama, tetapi struktur kode dan cara menangani request mengikuti karakteristik masing-masing framework.

## 9. Catatan
Dokumen ini merupakan penjelasan atas struktur dan alur source code. Pengujian langsung tetap perlu dilakukan dengan menjalankan aplikasi bersama MySQL di komputer sendiri. Pengujian langsung tetap perlu didokumentasikan menggunakan hasil percobaan pada lingkungan sendiri.
