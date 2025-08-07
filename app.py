import os
from flask import Flask, request, send_file, render_template, jsonify
from werkzeug.utils import secure_filename
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from io import BytesIO

UPLOAD_FOLDER = "encrypted_files"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
AES_KEY = b"this_is_a_32byte_key_for_aes256!"  # 32 bytes (256 bits) for AES-256

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

def encrypt_file(file_data, key):
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CFB, iv)
    encrypted = cipher.encrypt(file_data)
    return iv + encrypted  # Prepend IV to the ciphertext

def decrypt_file(encrypted_data, key):
    iv = encrypted_data[:16]
    cipher = AES.new(key, AES.MODE_CFB, iv)
    decrypted = cipher.decrypt(encrypted_data[16:])
    return decrypted

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400
    filename = secure_filename(file.filename)
    file_data = file.read()
    encrypted_data = encrypt_file(file_data, AES_KEY)
    save_path = os.path.join(app.config["UPLOAD_FOLDER"], filename + ".enc")
    with open(save_path, "wb") as f:
        f.write(encrypted_data)
    return jsonify({"message": "File uploaded and encrypted!", "filename": filename})

@app.route("/download/<filename>", methods=["GET"])
def download(filename):
    enc_path = os.path.join(app.config["UPLOAD_FOLDER"], secure_filename(filename) + ".enc")
    if not os.path.exists(enc_path):
        return jsonify({"error": "File not found"}), 404
    with open(enc_path, "rb") as f:
        encrypted_data = f.read()
    decrypted_data = decrypt_file(encrypted_data, AES_KEY)
    # Use BytesIO for in-memory file
    return send_file(
        BytesIO(decrypted_data),
        as_attachment=True,
        download_name=filename
    )

if __name__ == "__main__":
    app.run(debug=True)