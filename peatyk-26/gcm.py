import os

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

aes = AESGCM(AESGCM.generate_key(bit_length=256))
nonce = os.urandom(12)
sifr = aes.encrypt(nonce, b"Ylekanne: 100 eurot", None)
print(aes.decrypt(nonce, sifr, None))

muudetud = bytearray(sifr)
muudetud[12] ^= 1
try:
    aes.decrypt(nonce, bytes(muudetud), None)
except InvalidTag as error:
    print("Muudatus avastati:", type(error).__name__)
else:
    raise AssertionError("Muudetud šifritekst läbis kontrolli")
