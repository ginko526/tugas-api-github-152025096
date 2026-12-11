
* **Nama:** Fadhlan Izzatur Rahman
* **NIM:** 152025096

Proyek ini adalah implementasi REST API sederhana menggunakan Python (Flask) untuk mengelola data mahasiswa yang disimpan secara lokal di dalam list Python, dilengkapi dengan program *client* berbasis CLI menggunakan library `requests`.

## Daftar Endpoint API

| Method | URL | Fungsi | Status Code |
| :--- | :--- | :--- | :--- |
| `GET` | `/mahasiswa` | Menampilkan seluruh data mahasiswa | `200` |
| `GET` | `/mahasiswa/<id>` | Menampilkan detail satu mahasiswa berdasarkan ID | `200`, `404` |
| `POST` | `/mahasiswa` | Menambahkan data mahasiswa baru dari JSON body | `201`, `400` |
| `PUT` | `/mahasiswa/<id>` | Memperbarui data mahasiswa berdasarkan ID | `200`, `404` |
| `DELETE` | `/mahasiswa/<id>` | Menghapus data mahasiswa berdasarkan ID | `200`, `404` |

![API browser](image.png)
![Client](image-1.png)