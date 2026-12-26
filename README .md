# SISTEM MANAJEMEN PERPUSTAKAAN

## Deskripsi

Sistem Manajemen Perpustakaan merupakan aplikasi berbasis REST API yang dibuat menggunakan bahasa pemrograman Python dengan menerapkan konsep Object Oriented Programming (OOP).

Aplikasi ini digunakan untuk mengelola data buku perpustakaan melalui operasi CRUD.

## Tujuan

Menerapkan konsep OOP dan REST API dalam pembuatan aplikasi pengelolaan data.

## Teknologi

- Python 3
- Flask
- SQLite
- Visual Studio Code

## Konsep OOP

1. Class: Buku dan DatabaseBuku.
2. Object: Objek database dan objek buku.
3. Constructor: Method **init**().
4. Attribute: Judul, pengarang, penerbit, dan tahun.
5. Method: Tambah, tampil, ubah, dan hapus buku.

## Fitur CRUD

| Operasi | HTTP Method | Fungsi           |
| ------- | ----------- | ---------------- |
| Create  | POST        | Menambahkan buku |
| Read    | GET         | Menampilkan buku |
| Update  | PUT         | Mengubah buku    |
| Delete  | DELETE      | Menghapus buku   |

## Endpoint REST API

- GET /api/buku
- GET /api/buku/1
- POST /api/buku
- PUT /api/buku/1
- DELETE /api/buku/1

## Cara Menjalankan

1. Instal Flask menggunakan pip install flask.
2. Aktifkan virtual environment.
3. Jalankan python app.py.
4. Buka [http://127.0.0.1:5000/api/buku](http://127.0.0.1:5000/api/buku).

## Database

Menggunakan SQLite dengan nama database perpustakaan.db dan tabel buku.

## Pengembang

Nama: Ikhfan Maulana
NIM: SSI202202952