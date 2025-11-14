from flask import Flask, jsonify, request
from supabase import create_client, Client
import os  # untuk ambil variabel lingkungan (env)

# ===== KONFIGURASI SUPABASE =====
url = os.getenv("SUPABASE_URL") or "https://waxnzsnjshsrdisiurmt.supabase.co"
key = os.getenv("SUPABASE_KEY") or "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6IndheG56c25qc2hzcmRpc2l1cm10Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjMwMDU1NDYsImV4cCI6MjA3ODU4MTU0Nn0.imD5_53aEJ6ex2D9U6glae7EN2PHbpNKIBinzm2sbq0"

supabase: Client = create_client(url, key)

# ===== BUAT APP =====
app = Flask(__name__)

# ===== ROUTE GET SEMUA BUKU =====
@app.route("/books", methods=["GET"])
def get_books():
    response = supabase.table("books").select("*").execute()
    return jsonify(response.data)

# ===== ROUTE GET DETAIL BUKU =====
@app.route("/books/<int:id>", methods=["GET"])
def get_book(id):
    response = supabase.table("books").select("*").eq("id", id).execute()
    if response.data:
        return jsonify(response.data[0])
    return jsonify({"message": "Buku tidak ditemukan"}), 404

# ===== ROUTE TAMBAH BUKU =====
@app.route("/books", methods=["POST"])
def add_book():
    new_book = request.get_json()
    response = supabase.table("books").insert(new_book).execute()
    return jsonify({"message": "Buku berhasil ditambahkan", "data": response.data}), 201

# ===== ROUTE UPDATE BUKU =====
@app.route("/books/<int:id>", methods=["PUT"])
def update_book(id):
    data = request.get_json()
    response = supabase.table("books").update(data).eq("id", id).execute()
    if response.data:
        return jsonify({"message": "Buku berhasil diperbarui", "data": response.data})
    return jsonify({"message": "Buku tidak ditemukan"}), 404

# ===== ROUTE HAPUS BUKU =====
@app.route("/books/<int:id>", methods=["DELETE"])
def delete_book(id):
    response = supabase.table("books").delete().eq("id", id).execute()
    if response.data:
        return jsonify({"message": f"Buku dengan id {id} berhasil dihapus"})
    return jsonify({"message": "Buku tidak ditemukan"}), 404


if __name__ == "__main__":
    app.run(debug=True)
