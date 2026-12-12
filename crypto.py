from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import base64

# 32-byte key (AES-256)
SECRET_KEY = b"12345678901234567890123456789012"


def encrypt_message(message):
    """
    Encrypt a message using AES-CBC.
    Returns Base64 encoded IV + ciphertext.
    """
    cipher = AES.new(SECRET_KEY, AES.MODE_CBC)

    iv = cipher.iv
    encrypted = cipher.encrypt(pad(message.encode(), AES.block_size))

    return base64.b64encode(iv + encrypted).decode()


def decrypt_message(encrypted_message):
    """
    Decrypt a Base64 encoded AES message.
    """
    data = base64.b64decode(encrypted_message)

    iv = data[:16]
    ciphertext = data[16:]

    cipher = AES.new(SECRET_KEY, AES.MODE_CBC, iv)

    decrypted = unpad(cipher.decrypt(ciphertext), AES.block_size)

    return decrypted.decode()
