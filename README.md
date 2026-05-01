# 🔐 SecureCLI Vault

A simple yet secure **Command-Line Password Manager** built with Python.
SecureCLI Vault allows users to safely store, retrieve, and manage credentials using encryption.

---

## 🚀 Features

* 🔑 Master password authentication
* 🔒 Encrypted storage using Fernet (AES-based encryption)
* ➕ Add new credentials (site, username, password)
* 📂 View stored credentials
* 🔍 Search for specific credentials
* 🎲 Built-in strong password generator
* 🙈 Hidden password input (secure CLI interaction)

---

## 🧠 How It Works

* Your **master password** is used to generate a secure encryption key.
* All sensitive data (usernames & passwords) are:

  * Encrypted before being saved
  * Decrypted only when accessed
* Data is stored locally in a JSON file.

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/AlvinNdei/SecureCLI-Vault.git
cd SecureCLI-Vault
```

### 2. Install dependencies

```bash
pip install cryptography
```

---

## ▶️ Usage

Run the application:

```bash
python main.py
```

You will be prompted to:

* Enter your master password
* Choose from the available menu options

---

## 📁 Project Structure

```
SecureCLI_Vault/
│── main.py          # CLI interface
│── vault.py         # Data storage & retrieval
│── encryption.py    # Encryption logic
│── utils.py         # Password generator
```

---

## ⚠️ Security Notes

* This is an **educational/intermediate project**, not production-ready.
* The master password is used directly to derive the encryption key.
* No password recovery mechanism exists — if you forget it, your data is lost.
* For real-world applications, stronger key derivation (e.g. PBKDF2, bcrypt) should be used.

---

## 🔥 Future Improvements

* ✅ Master password verification system
* 📋 Clipboard copy functionality
* ⏱ Auto-lock after inactivity
* 📤 Import/Export encrypted vault
* 🖥 GUI version (Tkinter / PyQt)
* 🌐 Web-based version (Flask)

---

## 🤝 Contributing

Contributions are welcome. Feel free to fork this repo and submit a pull request.

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

Developed by Alvin Ndei

---

## ⭐ Support

If you like this project:

* Give it a star ⭐
* Share it with others

---
