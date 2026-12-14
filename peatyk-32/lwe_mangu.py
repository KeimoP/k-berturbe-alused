from random import Random

Q, N, M = 97, 8, 20
BITS = (0, 1, 1, 0, 1)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b)) % Q


def solve(matrix, values):
    rows = [list(row) + [value] for row, value in zip(matrix, values)]
    for i in range(N):
        pivot = next((j for j in range(i, N) if rows[j][i]), None)
        if pivot is None:
            return None
        rows[i], rows[pivot] = rows[pivot], rows[i]
        inverse = pow(rows[i][i], -1, Q)
        rows[i] = [value * inverse % Q for value in rows[i]]
        for j in range(N):
            if j != i:
                factor = rows[j][i]
                rows[j] = [(x - factor * y) % Q for x, y in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


def trial(rng, noise_choices):
    secret = [rng.randrange(Q) for _ in range(N)]
    matrix = [[rng.randrange(Q) for _ in range(N)] for _ in range(M)]
    exact = [dot(row, secret) for row in matrix]
    noisy = [(value + rng.choice(noise_choices)) % Q for value in exact]
    failures = 0

    for bit in BITS:
        selected = [i for i in range(M) if rng.getrandbits(1)]
        u = [sum(matrix[i][j] for i in selected) % Q for j in range(N)]
        v = (sum(noisy[i] for i in selected) + bit * (Q // 2)) % Q
        residual = (v - dot(u, secret)) % Q
        recovered = int(min(residual, Q - residual) >= Q // 4)
        failures += recovered != bit

    for start in range(M - N + 1):
        block = slice(start, start + N)
        clean = solve(matrix[block], exact[block])
        if clean is not None:
            guess = solve(matrix[block], noisy[block])
            return failures, clean == secret, guess == secret
    raise RuntimeError("No linearly independent subset")


def compare(label, noise):
    rng = Random(260032)  # Korratav mängukatse.
    trials = [trial(rng, noise) for _ in range(100)]
    print(f"{label}: {sum(t[0] for t in trials)} / 500 bitiviga")
    print(f"  Gauss ilma veata: {sum(t[1] for t in trials)} / 100")
    print(f"  Gauss veaga: {sum(t[2] for t in trials)} / 100")


compare("Väike müra", (-1, 0, 1))
compare("Suur müra", (-5, -3, 0, 3, 5))
