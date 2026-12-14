from hashlib import sha256, scrypt
from os import urandom
from time import perf_counter

before, after = [int.from_bytes(sha256(text).digest(), "big") for text in (b"tere", b"Tere")]
print(f"Laviiniefekt: {(before ^ after).bit_count()} / 256 bitti")

salt = urandom(16)
password = b"Kevad2026!"
start = perf_counter()
for _ in range(100_000):
    sha256(salt + password).digest()
fast = 100_000 / (perf_counter() - start)

start = perf_counter()
for _ in range(5):
    scrypt(password, salt=salt, n=2**15, r=8, p=1, maxmem=64 * 1024 * 1024)
slow = 5 / (perf_counter() - start)
print(f"SHA-256: {fast:.0f} katset/s")
print(f"scrypt: {slow:.2f} katset/s")
print(f"Suhe: {fast / slow:.0f} korda")
print(f"26^8 = {26**8} varianti: {26**8 / slow / (365.25 * 86400):.1f} aastat")
