import requests

BASE_URL = "http://127.0.0.1:5000/mahasiswa"

def ambil_semua():
    try:
        respons = requests.get(BASE_URL, timeout=10)
        if respons.status_code == 200:
            data = respons.json()
            print("\n=== DAFTAR MAHASISWA ===")
            if not data:
                print("Belum ada data mahasiswa.")
            for mhs in data:
                print(f"ID: {mhs['id']} | NIM: {mhs['nim']} | Nama: {mhs['nama']} | Jurusan: {mhs['jurusan']}")
        else:
            print(f"Gagal mengambil data. Status code: {respons.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"\n[ERROR] Tidak dapat terhubung ke server API: {e}")

def ambil_satu(id_mhs):
    try:
        respons = requests.get(f"{BASE_URL}/{id_mhs}", timeout=10)
        if respons.status_code == 200:
            mhs = respons.json()
            print("\n=== DETAIL MAHASISWA ===")
            print(f"ID      : {mhs['id']}")
            print(f"Nama    : {mhs['nama']}")
            print(f"NIM     : {mhs['nim']}")
            print(f"Jurusan : {mhs['jurusan']}")
        elif respons.status_code == 404:
            print("\n[INFO] Data mahasiswa tidak ditemukan.")
        else:
            print(f"Terjadi kesalahan. Status code: {respons.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"\n[ERROR] Tidak dapat terhubung ke server API: {e}")

def tambah_data():
    nama = input("Masukkan Nama    : ").strip()
    nim = input("Masukkan NIM     : ").strip()
    jurusan = input("Masukkan Jurusan : ").strip()

    payload = {"nama": nama, "nim": nim, "jurusan": jurusan}
    try:
        respons = requests.post(BASE_URL, json=payload, timeout=10)
        if respons.status_code == 201:
            mhs = respons.json()
            print(f"\n[SUKSES] Mahasiswa berhasil ditambahkan dengan ID {mhs['id']}!")
        elif respons.status_code == 400:
            pesan = respons.json().get("pesan", "Input tidak valid")
            print(f"\n[GAGAL] {pesan}")
        else:
            print(f"Gagal menambah data. Status code: {respons.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"\n[ERROR] Tidak dapat terhubung ke server API: {e}")

def hapus_data(id_mhs):
    try:
        respons = requests.delete(f"{BASE_URL}/{id_mhs}", timeout=10)
        if respons.status_code == 200:
            print(f"\n[SUKSES] {respons.json().get('pesan')}")
        elif respons.status_code == 404:
            print("\n[INFO] Data mahasiswa tidak ditemukan.")
        else:
            print(f"Gagal menghapus data. Status code: {respons.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"\n[ERROR] Tidak dapat terhubung ke server API: {e}")

def main():
    while True:
        print("\n--- MENU KELOLA DATA MAHASISWA ---")
        print("1. Lihat semua mahasiswa (GET)")
        print("2. Cari mahasiswa berdasarkan id (GET)")
        print("3. Tambah mahasiswa (POST)")
        print("4. Hapus mahasiswa (DELETE)")
        print("5. Keluar")
        
        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            ambil_semua()
        elif pilihan == "2":
            id_mhs = input("Masukkan ID mahasiswa: ").strip()
            if id_mhs.isdigit():
                ambil_satu(int(id_mhs))
            else:
                print("[INFO] ID harus berupa angka.")
        elif pilihan == "3":
            tambah_data()
        elif pilihan == "4":
            id_mhs = input("Masukkan ID mahasiswa yang akan dihapus: ").strip()
            if id_mhs.isdigit():
                hapus_data(int(id_mhs))
            else:
                print("[INFO] ID harus berupa angka.")
        elif pilihan == "5":
            print("Keluar dari program.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")

if __name__ == "__main__":
    main()