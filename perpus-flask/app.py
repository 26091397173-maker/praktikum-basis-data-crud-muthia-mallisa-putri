"""Aplikasi CRUD perpustakaan - versi Flask."""
import os
from datetime import date
from flask import Flask, request, redirect, url_for, render_template_string, flash
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "ubah-kunci-rahasia-lokal")

def koneksi():
    return mysql.connector.connect(host=os.getenv("DB_HOST","localhost"), user=os.getenv("DB_USER","root"), password=os.getenv("DB_PASS",""), database=os.getenv("DB_NAME","db_perpustakaan"))

LAYOUT = """<!doctype html><html lang='id'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{{ title }}</title><style>body{font:15px Arial;margin:35px auto;max-width:1050px;padding:0 18px;color:#243247}nav a,button,.btn{background:#245b80;color:white;padding:9px 13px;text-decoration:none;border:0;border-radius:5px;margin-right:6px}table{border-collapse:collapse;width:100%;margin-top:18px}td,th{border:1px solid #ccd5df;padding:9px;text-align:left}th{background:#eaf1f6}input{padding:9px;margin:5px 0;width:95%;max-width:450px} .msg{background:#eef7e9;padding:10px}</style></head><body><h1>Sistem Informasi Perpustakaan</h1><nav><a href='/'>Data Buku</a><a href='/peminjaman'>Peminjaman</a></nav>{% with messages=get_flashed_messages() %}{% for m in messages %}<p class='msg'>{{m}}</p>{% endfor %}{% endwith %}{{ body|safe }}</body></html>"""

def halaman(title, body, **data):
    # Render isi halaman terlebih dahulu agar perulangan dan variabel Jinja
    # di dalam tabel/form benar-benar diproses sebelum dimasukkan ke layout.
    isi = render_template_string(body, **data)
    return render_template_string(LAYOUT, title=title, body=isi)

@app.route("/")
def index():
    q=request.args.get("q","")
    db=koneksi(); cur=db.cursor(dictionary=True)
    cur.execute("SELECT * FROM buku WHERE judul LIKE %s OR pengarang LIKE %s ORDER BY id_buku", (f"%{q}%",f"%{q}%"))
    rows=cur.fetchall(); cur.close(); db.close()
    body="""<h2>Daftar Buku</h2><form><input name='q' placeholder='Cari judul atau pengarang'><button>Cari</button></form><p><a class='btn' href='/buku/tambah'>Tambah Buku</a></p><table><tr><th>ID</th><th>Judul</th><th>Pengarang</th><th>Penerbit</th><th>Tahun</th><th>Stok</th><th>Aksi</th></tr>{% for b in rows %}<tr><td>{{b.id_buku}}</td><td>{{b.judul}}</td><td>{{b.pengarang}}</td><td>{{b.penerbit or '-'}}</td><td>{{b.tahun_terbit or '-'}}</td><td>{{b.stok}}</td><td><a href='/buku/edit/{{b.id_buku}}'>Edit</a> | <a href='/buku/hapus/{{b.id_buku}}' onclick=\"return confirm('Hapus buku?')\">Hapus</a></td></tr>{% endfor %}</table>"""
    return halaman("Data Buku",body,rows=rows)

FORM="""<h2>{{heading}}</h2><form method='post'><label>ID Buku</label><br><input name='id_buku' value='{{b.id_buku if b else ""}}' {% if b %}readonly{% endif %} required><br><label>Judul</label><br><input name='judul' value='{{b.judul if b else ""}}' required><br><label>Pengarang</label><br><input name='pengarang' value='{{b.pengarang if b else ""}}' required><br><label>Penerbit</label><br><input name='penerbit' value='{{b.penerbit if b else ""}}'><br><label>Tahun terbit</label><br><input type='number' name='tahun_terbit' value='{{b.tahun_terbit if b else ""}}'><br><label>Stok</label><br><input type='number' min='0' name='stok' value='{{b.stok if b else 0}}' required><br><button>Simpan</button> <a href='/'>Batal</a></form>"""

@app.route("/buku/tambah", methods=["GET","POST"])
@app.route("/buku/edit/<id_buku>", methods=["GET","POST"])
def form_buku(id_buku=None):
    db=koneksi(); cur=db.cursor(dictionary=True); b=None
    if id_buku: cur.execute("SELECT * FROM buku WHERE id_buku=%s",(id_buku,)); b=cur.fetchone()
    if request.method=="POST":
        d=(request.form["id_buku"].strip().upper(),request.form["judul"].strip(),request.form["pengarang"].strip(),request.form.get("penerbit"),request.form.get("tahun_terbit") or None,int(request.form["stok"]))
        try:
            if id_buku: cur.execute("UPDATE buku SET judul=%s,pengarang=%s,penerbit=%s,tahun_terbit=%s,stok=%s WHERE id_buku=%s",d[1:]+(id_buku,))
            else: cur.execute("INSERT INTO buku VALUES (%s,%s,%s,%s,%s,%s)",d)
            db.commit(); flash("Data buku berhasil disimpan."); return redirect(url_for("index"))
        except Error as e: db.rollback(); flash(f"Data belum tersimpan: {e}")
    cur.close(); db.close()
    return halaman("Form Buku",FORM,heading="Ubah Buku" if id_buku else "Tambah Buku",b=b)

@app.route("/buku/hapus/<id_buku>")
def hapus_buku(id_buku):
    db=koneksi(); cur=db.cursor()
    try: cur.execute("DELETE FROM buku WHERE id_buku=%s",(id_buku,)); db.commit(); flash("Data buku dihapus.")
    except Error: db.rollback(); flash("Buku tidak dapat dihapus karena masih memiliki transaksi peminjaman.")
    cur.close(); db.close(); return redirect(url_for("index"))

@app.route("/peminjaman")
def peminjaman():
    db=koneksi(); cur=db.cursor(dictionary=True)
    cur.execute("SELECT p.*,a.nama,b.judul FROM peminjaman p JOIN anggota a ON a.id_anggota=p.id_anggota JOIN buku b ON b.id_buku=p.id_buku ORDER BY p.id_pinjam DESC")
    rows=cur.fetchall(); cur.close(); db.close()
    body="""<h2>Riwayat Peminjaman</h2><p><a class='btn' href='/peminjaman/tambah'>Catat Peminjaman</a></p><table><tr><th>ID</th><th>Anggota</th><th>Buku</th><th>Tanggal Pinjam</th><th>Tanggal Kembali</th><th>Status</th><th>Aksi</th></tr>{% for p in rows %}<tr><td>{{p.id_pinjam}}</td><td>{{p.nama}}</td><td>{{p.judul}}</td><td>{{p.tgl_pinjam}}</td><td>{{p.tgl_kembali or '-'}}</td><td>{{p.status}}</td><td>{% if p.status=='dipinjam' %}<a href='/peminjaman/kembali/{{p.id_pinjam}}'>Kembalikan</a>{% endif %}</td></tr>{% endfor %}</table>"""
    return halaman("Peminjaman",body,rows=rows)

@app.route("/peminjaman/tambah",methods=["GET","POST"])
def tambah_pinjam():
    db=koneksi(); cur=db.cursor(dictionary=True)
    cur.execute("SELECT id_anggota,nama FROM anggota ORDER BY nama"); anggota=cur.fetchall()
    cur.execute("SELECT id_buku,judul,stok FROM buku WHERE stok>0 ORDER BY judul"); buku=cur.fetchall()
    if request.method=="POST":
        try:
            cur.execute("UPDATE buku SET stok=stok-1 WHERE id_buku=%s AND stok>0",(request.form["id_buku"],))
            if cur.rowcount!=1: raise ValueError("Stok buku tidak tersedia.")
            cur.execute("INSERT INTO peminjaman(id_anggota,id_buku,tgl_pinjam) VALUES(%s,%s,%s)",(request.form["id_anggota"],request.form["id_buku"],request.form["tgl_pinjam"]))
            db.commit(); flash("Peminjaman berhasil dicatat."); return redirect(url_for("peminjaman"))
        except Exception as e: db.rollback(); flash(str(e))
    cur.close(); db.close()
    body="""<h2>Catat Peminjaman</h2><form method='post'>Anggota<br><select name='id_anggota'>{% for a in anggota %}<option value='{{a.id_anggota}}'>{{a.nama}} ({{a.id_anggota}})</option>{% endfor %}</select><br>Buku<br><select name='id_buku'>{% for b in buku %}<option value='{{b.id_buku}}'>{{b.judul}} - stok {{b.stok}}</option>{% endfor %}</select><br>Tanggal pinjam<br><input type='date' name='tgl_pinjam' value='{{today}}' required><br><button>Simpan</button></form>"""
    return halaman("Tambah Peminjaman",body,anggota=anggota,buku=buku,today=date.today().isoformat())

@app.route("/peminjaman/kembali/<int:id_pinjam>")
def kembali(id_pinjam):
    db=koneksi(); cur=db.cursor()
    cur.execute("SELECT id_buku FROM peminjaman WHERE id_pinjam=%s AND status='dipinjam'",(id_pinjam,)); row=cur.fetchone()
    if row:
        cur.execute("UPDATE peminjaman SET status='kembali',tgl_kembali=%s WHERE id_pinjam=%s",(date.today(),id_pinjam))
        cur.execute("UPDATE buku SET stok=stok+1 WHERE id_buku=%s",(row[0],)); db.commit(); flash("Buku berhasil dikembalikan.")
    cur.close(); db.close(); return redirect(url_for("peminjaman"))

if __name__=="__main__": app.run(debug=True)
