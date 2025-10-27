import os, hashlib, time
from cryptography.fernet import Fernet

# Generate or load key
def load_key():
    if not os.path.exists("key.key"):
        key = Fernet.generate_key()
        with open("key.key", "wb") as f:
            f.write(key)
    else:
        with open("key.key", "rb") as f:
            key = f.read()
    return Fernet(key)

# Hash function
def get_hash(file_path):
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        sha256.update(f.read())
    return sha256.hexdigest()

# Encrypt file
def encrypt_file(file_path):
    fernet = load_key()
    with open(file_path, "rb") as f:
        data = f.read()
    encrypted = fernet.encrypt(data)
    enc_path = file_path + ".enc"
    with open(enc_path, "wb") as f:
        f.write(encrypted)
    metadata = f"{os.path.basename(file_path)}, {time.ctime()}, {get_hash(file_path)}\n"
    with open("metadata.txt", "a") as meta:
        meta.write(metadata)
    print(f"Encrypted and saved as {enc_path}")

# Decrypt file
def decrypt_file(enc_path):
    fernet = load_key()
    with open(enc_path, "rb") as f:
        encrypted = f.read()
    decrypted = fernet.decrypt(encrypted)
    orig_path = enc_path.replace(".enc", "_decrypted")
    with open(orig_path, "wb") as f:
        f.write(decrypted)
    print(f"Decrypted and saved as {orig_path}")

# CLI menu
def main():
    print("1. Encrypt File\n2. Decrypt File")
    choice = input("Choose: ")
    path = input("Enter file path: ")
    if choice == "1":
        encrypt_file(path)
    elif choice == "2":
        decrypt_file(path)
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()
