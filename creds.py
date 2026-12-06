import base64, getpass, json, os
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def key_from(pw: str, salt: bytes) -> bytes:
    kdf = Scrypt(salt=salt, length=32, n=2**15, r=8, p=1)
    return base64.urlsafe_b64encode(kdf.derive(pw.encode()))

data = json.dumps({
    "id": input("ID: "),
    "pw": getpass.getpass("PW: "),
    "seed": getpass.getpass("OTP seed: "),
}).encode()

salt = os.urandom(16)
token = Fernet(key_from(getpass.getpass("save password: "), salt)).encrypt(data)
print(base64.b64encode(salt + token).decode())
input("enter to exit")
