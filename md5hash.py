import hashlib
import os

FILE_NAME = "users.txt"

# Fungsi hash password menggunakan SHA-256
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Fungsi menyimpan user ke file
def save_user(username, password_hash):
    with open(FILE_NAME, "a") as file:
        file.write(f"{username},{password_hash}\n")

# Fungsi membaca data user
def load_users():
    users = {}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                username, password_hash = line.strip().split(",")
                users[username] = password_hash
    return users

# Registrasi user
def register():
    print("\n=== REGISTRASI ===")
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")

    users = load_users()

    if username in users:
        print("❌ Username sudah terdaftar!")
    else:
        password_hash = hash_password(password)
        save_user(username, password_hash)
        print("✅ Registrasi berhasil!")
        print("Hash Password:", password_hash)

# Login user
def login():
    print("\n=== LOGIN ===")
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")

    users = load_users()

    if username not in users:
        print("❌ Username tidak ditemukan!")
        return

    password_hash = hash_password(password)

    if users[username] == password_hash:
        print("✅ Login berhasil!")
        print("Status: LOGIN SUKSES")
    else:
        print("❌ Password salah!")
        print("Status: LOGIN GAGAL")

# Menu utama
def main():
    while True:
        print("\n=== MENU ===")
        print("1. Registrasi")
        print("2. Login")
        print("3. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            register()
        elif pilihan == "2":
            login()
        elif pilihan == "3":
            print("Terima kasih!")
            break
        else:
            print("❌ Pilihan tidak valid!")

if __name__ == "__main__":
    main()