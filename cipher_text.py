import string
from random import sample

def generate_key():
    "Generate a random key for encryption."
    
    chars = " " + string.ascii_letters + string.digits + string.punctuation
    key = "".join(sample(chars, len(chars)))

    return chars, key

def encrypt(plain_text, chars, key):
    "Encrypt the message using a translation table."

    encrypt_table = str.maketrans(chars, key)
    return plain_text.translate(encrypt_table)

def decrypt(cipher_text, chars, key):
    "Decrypt the message using the inverse translation table."

    decrypt_table = str.maketrans(key, chars)
    return cipher_text.translate(decrypt_table)

def main():

    chars, key = generate_key()

    message = input("Enter message you want to encrypt: ")

    cipher = encrypt(message, chars, key)
    print(f"\nEncrypted: {cipher}")

    decoded = decrypt(cipher, chars, key)
    print(f"Decrypted: {decoded}")


if __name__ == "__main__":
    main()