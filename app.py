from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# CLASS 1: Class Buku
class Buku:
    def __init__(self, judul, pengarang, penerbit, tahun):
        self.judul = judul
        self.pengarang = pengarang
        self.penerbit = penerbit
        self.tahun = tahun

    def to_dict(self):
        return {
            "judul": self.judul,
            "pengarang": self.pengarang,
            "penerbit": self.penerbit,
            "tahun": self.tahun
        }


# CLASS 2: Class DatabaseBuku
class DatabaseBuku:

    def __init__(self):
        self.nama_database = "perpustakaan.db"
        self.buat_tabel()

    def koneksi(self):
        conn = sqlite3.connect(self.nama_database)
        conn.row_factory = sqlite3.Row
        return conn

    def buat_tabel(self):
        conn = self.koneksi()
        conn.execute("""
            CREATE TABLE IF NOT EXISTS buku (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                judul TEXT NOT NULL,
                pengarang TEXT NOT NULL,
                penerbit TEXT NOT NULL,
                tahun INTEGER NOT NULL
            )
        """)
        conn.commit()
        conn.close()

    # CREATE
    def tambah_buku(self, buku):
        conn = self.koneksi()
        cursor = conn.execute("""
            INSERT INTO buku
            (judul, pengarang, penerbit, tahun)
            VALUES (?, ?, ?, ?)
        """, (
            buku.judul,
            buku.pengarang,
            buku.penerbit,
            buku.tahun
        ))
        conn.commit()
        buku_id = cursor.lastrowid
        conn.close()
        return buku_id

    # READ
    def semua_buku(self):
        conn = self.koneksi()
        data = conn.execute(
            "SELECT * FROM buku ORDER BY id"
        ).fetchall()
        conn.close()
        return [dict(row) for row in data]

    def cari_buku(self, buku_id):
        conn = self.koneksi()
        data = conn.execute(
            "SELECT * FROM buku WHERE id = ?",
            (buku_id,)
        ).fetchone()
        conn.close()
        return dict(data) if data else None

    # UPDATE
    def ubah_buku(self, buku_id, buku):
        conn = self.koneksi()
        cursor = conn.execute("""
            UPDATE buku
            SET judul = ?, pengarang = ?,
                penerbit = ?, tahun = ?
            WHERE id = ?
        """, (
            buku.judul,
            buku.pengarang,
            buku.penerbit,
            buku.tahun,
            buku_id
        ))
        conn.commit()
        berhasil = cursor.rowcount > 0
        conn.close()
        return berhasil

    # DELETE
    def hapus_buku(self, buku_id):
        conn = self.koneksi()
        cursor = conn.execute(
            "DELETE FROM buku WHERE id = ?",
            (buku_id,)
        )
        conn.commit()
        berhasil = cursor.rowcount > 0
        conn.close()
        return berhasil


# Membuat objek database
db = DatabaseBuku()


# Validasi data buku
def ambil_data_buku(data):
    if not isinstance(data, dict):
        raise ValueError("Data harus berupa JSON object.")

    judul = data.get("judul")
    pengarang = data.get("pengarang")
    penerbit = data.get("penerbit")
    tahun = data.get("tahun")

    if not all(
        isinstance(x, str) and x.strip()
        for x in [judul, pengarang, penerbit]
    ):
        raise ValueError("Semua data buku wajib diisi.")

    if isinstance(tahun, bool) or not isinstance(tahun, int):
        raise ValueError("Tahun harus berupa angka.")

    if tahun < 1 or tahun > 9999:
        raise ValueError("Tahun tidak valid.")

    return Buku(
        judul.strip(),
        pengarang.strip(),
        penerbit.strip(),
        tahun
    )


# READ: Menampilkan semua buku
@app.route("/api/buku", methods=["GET"])
def tampilkan_buku():
    return jsonify({
        "status": "success",
        "data": db.semua_buku()
    }), 200


# READ: Detail buku
@app.route("/api/buku/<int:buku_id>", methods=["GET"])
def detail_buku(buku_id):
    data = db.cari_buku(buku_id)

    if data is None:
        return jsonify({
            "status": "error",
            "pesan": "Buku tidak ditemukan"
        }), 404

    return jsonify({
        "status": "success",
        "data": data
    }), 200


# CREATE: Menambahkan buku
@app.route("/api/buku", methods=["POST"])
def tambah_buku():
    try:
        buku = ambil_data_buku(request.get_json())
        buku_id = db.tambah_buku(buku)

        return jsonify({
            "status": "success",
            "pesan": "Buku berhasil ditambahkan",
            "id": buku_id,
            "data": buku.to_dict()
        }), 201

    except ValueError as e:
        return jsonify({
            "status": "error",
            "pesan": str(e)
        }), 400


# UPDATE: Mengubah buku
@app.route("/api/buku/<int:buku_id>", methods=["PUT"])
def update_buku(buku_id):
    try:
        buku = ambil_data_buku(request.get_json())

        if not db.ubah_buku(buku_id, buku):
            return jsonify({
                "status": "error",
                "pesan": "Buku tidak ditemukan"
            }), 404

        return jsonify({
            "status": "success",
            "pesan": "Buku berhasil diperbarui"
        }), 200

    except ValueError as e:
        return jsonify({
            "status": "error",
            "pesan": str(e)
        }), 400


# DELETE: Menghapus buku
@app.route("/api/buku/<int:buku_id>", methods=["DELETE"])
def hapus_buku(buku_id):
    if not db.hapus_buku(buku_id):
        return jsonify({
            "status": "error",
            "pesan": "Buku tidak ditemukan"
        }), 404

    return jsonify({
        "status": "success",
        "pesan": "Buku berhasil dihapus"
    }), 200


# Menjalankan REST API
if __name__ == "__main__":
    app.run(debug=True)