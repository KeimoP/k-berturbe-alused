import secrets


def xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b, strict=True))


p1 = b"RYNNAK KELL 6"
p2 = b"TAGANE KELL 9"
voti = secrets.token_bytes(len(p1))
c1 = xor(p1, voti)
c2 = xor(p2, voti)
sifrite_xor = xor(c1, c2)
tekstide_xor = xor(p1, p2)

assert xor(c1, voti) == p1
assert sifrite_xor == tekstide_xor
print("c1 XOR c2:", sifrite_xor.hex())
print("p1 XOR p2:", tekstide_xor.hex())
print("p1 taastatud võtmega:", xor(c1, voti).decode())
print("p2 taastatud teadaoleva p1 abil:", xor(sifrite_xor, p1).decode())
