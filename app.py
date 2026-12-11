from flask import Flask, jsonify, request

app = Flask(__name__)

mahasiswa = [
    {"id": 1, "nama": "Budi", "nim": "152024001", "jurusan": "Informatika"},
    {"id": 2, "nama": "Sari", "nim": "152024002", "jurusan": "Informatika"},
]

@app.route("/mahasiswa", methods=["GET"])
def semua_mahasiswa():
    return jsonify(mahasiswa), 200

@app.route("/mahasiswa/<int:id>", methods=["GET"])
def satu_mahasiswa(id):
    mhs = next((m for m in mahasiswa if m["id"] == id), None)
    if mhs is None:
        return jsonify({"pesan": "Mahasiswa tidak ditemukan"}), 404
    return jsonify(mhs), 200


@app.route("/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
    data = request.get_json()
    

    if not data or not data.get("nama") or not data.get("nim"):
        return jsonify({"pesan": "Nama dan NIM wajib diisi"}), 400


    id_baru = max([m["id"] for m in mahasiswa], default=0) + 1
    
    mhs_baru = {
        "id": id_baru,
        "nama": data["nama"].strip(),
        "nim": data["nim"].strip(),
        "jurusan": data.get("jurusan", "Umum").strip()
    }
    mahasiswa.append(mhs_baru)
    return jsonify(mhs_baru), 201

# 4. PUT /mahasiswa/<id> - Memperbarui data
@app.route("/mahasiswa/<int:id>", methods=["PUT"])
def perbarui_mahasiswa(id):
    mhs = next((m for m in mahasiswa if m["id"] == id), None)
    if mhs is None:
        return jsonify({"pesan": "Mahasiswa tidak ditemukan"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"pesan": "Data JSON tidak valid"}), 400

    mhs["nama"] = data.get("nama", mhs["nama"])
    mhs["nim"] = data.get("nim", mhs["nim"])
    mhs["jurusan"] = data.get("jurusan", mhs["jurusan"])
    
    return jsonify(mhs), 200

# 5. DELETE /mahasiswa/<id> - Menghapus data
@app.route("/mahasiswa/<int:id>", methods=["DELETE"])
def hapus_mahasiswa(id):
    global mahasiswa
    mhs = next((m for m in mahasiswa if m["id"] == id), None)
    if mhs is None:
        return jsonify({"pesan": "Mahasiswa tidak ditemukan"}), 404

    mahasiswa = [m for m in mahasiswa if m["id"] != id]
    return jsonify({"pesan": f"Mahasiswa dengan ID {id} berhasil dihapus"}), 200

if __name__ == "__main__":
    app.run(debug=True)