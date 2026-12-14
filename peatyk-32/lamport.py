from hashlib import sha256
from os import urandom


def hash_bytes(value):
    return sha256(value).digest()


def bits(message):
    for byte in hash_bytes(message):
        yield from ((byte >> shift) & 1 for shift in range(7, -1, -1))


secret = [(urandom(32), urandom(32)) for _ in range(256)]
public = [(hash_bytes(a), hash_bytes(b)) for a, b in secret]


def sign(message):
    return [pair[bit] for pair, bit in zip(secret, bits(message), strict=True)]


def verify(message, signature):
    return len(signature) == 256 and all(
        hash_bytes(item) == pair[bit]
        for item, pair, bit in zip(signature, public, bits(message), strict=True)
    )


first, second = b"Otsus nr 12", b"Otsus nr 13"
first_signature = sign(first)
print("Allkiri kehtib:", verify(first, first_signature))
print("Muudetud sõnum kehtib:", verify(second, first_signature))
second_signature = sign(second)
assert verify(second, second_signature)
both_revealed = sum(a != b for a, b in zip(bits(first), bits(second), strict=True))
print("Sama katsevõti, mõlemalt poolt avalikud paarid:", both_revealed)
print("Avalik võti:", 256 * 2 * 32, "B; allkiri:", 256 * 32, "B")
