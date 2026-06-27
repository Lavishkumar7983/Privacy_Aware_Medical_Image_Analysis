import base64

from cryptography.hazmat.primitives.ciphers import Cipher
from cryptography.hazmat.primitives.ciphers import algorithms
from cryptography.hazmat.primitives.ciphers import modes

from cryptography.hazmat.backends import default_backend

from config import Config

IV = b'1234567890123456'


def encrypt_data(data):

    cipher = Cipher(
        algorithms.AES(Config.AES_KEY),
        modes.CFB(IV),
        backend=default_backend()
    )

    encryptor = cipher.encryptor()

    encrypted = encryptor.update(
        data.encode()
    ) + encryptor.finalize()

    return base64.b64encode(encrypted).decode()


def decrypt_data(data):

    encrypted = base64.b64decode(data)

    cipher = Cipher(
        algorithms.AES(Config.AES_KEY),
        modes.CFB(IV),
        backend=default_backend()
    )

    decryptor = cipher.decryptor()

    decrypted = decryptor.update(
        encrypted
    ) + decryptor.finalize()

    return decrypted.decode()