# Secure File Portal 🔒

This project is a web-based file portal that allows users to securely upload and download files. It utilizes **AES-256 encryption** to protect files both at rest (stored on the server) and during transit. The application is built using the **Python Flask** framework for the backend and standard HTML, CSS, and JavaScript for the frontend.

## 🚀 Features

* **File Upload:** Users can upload a file through a simple web form.
* **Automatic Encryption:** Upon upload, the file is automatically encrypted using AES-256 with a randomly generated IV for each encryption.
* **Secure Storage:** The encrypted file is saved to a designated folder on the server. The original filename is preserved, with a `.enc` extension added to indicate its encrypted state.
* **File Download:** Users can download a file by providing its original filename.
* **Automatic Decryption:** When a file is downloaded, it is decrypted on the server and sent to the user as a temporary, in-memory file stream. The original file content is never stored unencrypted on the server, and the decrypted data is not written to disk.
* **User-Friendly Interface:** The frontend is designed to be clear and intuitive, providing immediate feedback on upload and download status.

---

## 🛠️ Skills Gained

* **Web Development:** Hands-on experience building a full-stack application using Python Flask for the backend and a modern, responsive frontend with HTML, CSS, and vanilla JavaScript.
* **Encryption Implementation:** Practical knowledge of implementing symmetric encryption using the `PyCryptodome` library. This includes understanding modes of operation like **CFB** (Cipher Feedback) and the importance of using a unique **IV** (Initialization Vector) for each encryption.
* **Secure File Handling:** Learning best practices for handling file uploads and downloads. This includes using `werkzeug.utils.secure_filename` to prevent directory traversal attacks and managing file data in memory (`io.BytesIO`) to avoid writing unencrypted data to disk.
* **Key Management:** Gaining an understanding of the critical role of a secret key in symmetric encryption. The project uses a hardcoded key for simplicity, but in a production environment, this key would need to be managed securely using environment variables or a dedicated key management system.

---

## 🔧 Tools and Technologies

* **Python:** The core programming language for the backend.
* **Flask:** A lightweight and flexible micro-framework for building the web application.
* **PyCryptodome:** A powerful and well-maintained Python library for cryptographic operations, used here for AES-256 encryption and decryption.
* **HTML, CSS, JavaScript:** Used for the frontend to create a responsive and interactive user interface.
* **Git & GitHub:** For version control and collaborative development.
* **Postman/curl:** Can be used to test the `/upload` and `/download` API endpoints directly.

---

## ⚙️ Setup and Installation

### Prerequisites

* Python 3.6+
* `pip` (Python package installer)

### Installation Steps

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/secure-file-portal.git](https://github.com/your-username/secure-file-portal.git)
    cd secure-file-portal
    ```

2.  **Install the required Python packages:**
    ```bash
    pip install Flask pycryptodome
    ```

3.  **Run the application:**
    ```bash
    python app.py
    ```
    The application will start on `http://127.0.0.1:5000` or a similar local address.

---

## 💡 How It Works

### Frontend (`index.html`)

The frontend consists of two main forms: one for uploading a file and one for downloading it.

* The **upload form** uses JavaScript's `fetch` API to asynchronously send the file data to the `/upload` endpoint, which prevents a full page reload and provides a smoother user experience.
* The **download form** also uses `fetch` to first check if a file exists. If it does, the browser is redirected to the `/download/<filename>` endpoint, which triggers the download.

### Backend (`app.py`)

1.  **Imports and Configuration:** The script imports necessary modules from `flask` and `PyCryptodome`. A hardcoded AES key is defined, and a folder (`encrypted_files`) is created to store the encrypted files.

2.  **`encrypt_file` and `decrypt_file` functions:**
    * `encrypt_file` generates a new 16-byte **IV** for each file. It then creates an **AES cipher** in **CFB** mode and encrypts the file's binary data. The IV is prepended to the ciphertext before being returned, as it's required for decryption.
    * `decrypt_file` extracts the IV from the beginning of the ciphertext, initializes the AES cipher with the same key and IV, and then decrypts the remaining data.

3.  **Routes:**
    * `GET /`: Renders the `index.html` template.
    * `POST /upload`: Handles file uploads. It reads the incoming file data, encrypts it using `encrypt_file`, and saves the encrypted data to the `encrypted_files` directory.
    * `GET /download/<filename>`: Handles file downloads. It reads the encrypted file from the server, decrypts it using `decrypt_file`, and sends the decrypted data back to the user using `flask.send_file` with `io.BytesIO`. This ensures the decrypted content is never saved to disk.

---

## ⚠️ Security Considerations (for production)

This project is an excellent educational tool, but it has some security limitations that should be addressed for a production environment:

* **Hardcoded AES Key:** The `AES_KEY` is hardcoded in the source code. This is highly insecure. In a real application, the key should be loaded from a secure source, such as an environment variable or a dedicated secrets management service.
* **File Listing:** The current implementation doesn't provide a way to list available files. In a production system, you would need a mechanism to securely manage and list files, potentially with user authentication and access controls.
* **Authentication:** The portal is publicly accessible. A production application would require a robust user authentication system to ensure only authorized users can upload, download, and manage files.

By addressing these points, you can build upon this foundation to create a more robust and production-ready secure file handling system.