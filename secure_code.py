import hashlib
import secrets

def hash_password(password):
    salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        100000
    )

    return salt, hashed.hex()


def verify_password(password, salt, stored_hash):
    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        100000
    )

    return secrets.compare_digest(new_hash.hex(), stored_hash)


password = input("Enter password: ")

salt, stored_hash = hash_password(password)

print("\nPassword securely processed.")
print("Salt:", salt)
print("Stored Hash:", stored_hash)

check = input("\nEnter password again for verification: ")

if verify_password(check, salt, stored_hash):
    print("Password verification successful.")
else:
    print("Invalid password.")