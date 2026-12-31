"""Aula 8 - Teorema de Tales: confere os exemplos e as questões e gera as figuras."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp


def confere(nome, obtido, esperado):
    """Mostra o resultado e interrompe se ele não coincidir com o do texto."""
    if isinstance(obtido, float) or isinstance(esperado, float):
        ok = abs(obtido - esperado) < 1e-9
    else:
        ok = obtido == esperado or sp.simplify(obtido - esperado) == 0
    print(f"{nome}: {'ok' if esperado is True else esperado}")
    assert ok, f"{nome}: obtido {obtido}, esperado {esperado}"


def dist(p, q):
    return float(np.hypot(*np.subtract(p, q)))


def corta(p, u, q, v):
    """Encontro das retas p + a u e q + b v."""
    p, u, q, v = [np.array(k, float) for k in (p, u, q, v)]
    return p + np.linalg.solve(np.column_stack([u, -v]), q - p)[0] * u


def medio(p, q):
    return (np.array(p, float) + np.array(q, float)) / 2


def paralelas(u, v):
    return abs(u[0] * v[1] - u[1] * v[0]) < 1e-9


R = sp.Rational
x = sp.symbols("x")
print("--- Resultados, testados em 1000 figuras sorteadas ---")
sorteio = np.random.default_rng(8)
tales = triangulo = media = trapezio = varignon = q11 = q12 = True
for _ in range(1000):
    alturas = np.cumsum(sorteio.uniform(0.3, 2, 3))  # três paralelas horizontais
    dirs = [np.array([sorteio.uniform(-1.5, 1.5), 1.0]) for _ in range(2)]
    pts = [[corta((x0, 0), d, (0, h), (1, 0)) for h in alturas] for x0, d in zip((0, 5), dirs)]
    (A, B, C), (E, F, G) = pts
    tales &= np.isclose(dist(A, B) / dist(B, C), dist(E, F) / dist(F, G))
    A, B, C = [sorteio.uniform(-3, 3, 2) for _ in range(3)]
    if abs(np.linalg.det(np.column_stack([B - A, C - A]))) < 1:
        continue
    k = sorteio.uniform(0.1, 0.9)
    D = A + k * (B - A)
    E = corta(D, C - B, A, C - A)
    triangulo &= np.isclose(dist(A, E) / dist(A, C), k) and np.isclose(dist(D, E) / dist(B, C), k)
    M, N = medio(A, B), medio(A, C)
    media &= paralelas(N - M, C - B) and np.isclose(dist(M, N), dist(B, C) / 2)
    D = C + sorteio.uniform(0.2, 3) * (A - B)  # trapézio ABCD, com AB paralelo a CD
    M, N = medio(A, D), medio(B, C)
    trapezio &= paralelas(N - M, B - A) and np.isclose(dist(M, N), (dist(A, B) + dist(C, D)) / 2)
    lados = [medio(p, q) for p, q in ((A, B), (B, C), (C, D), (D, A))]
    varignon &= np.allclose(lados[1] - lados[0], lados[2] - lados[3])
    F, M = medio(A, B), medio(B, C)
    q11 &= np.allclose(corta(F, C - B, A, M - A), medio(F, corta(F, C - B, A, C - A)))
    D = A + C - B  # paralelogramo ABCD
    X, Y = corta(D, medio(A, B) - D, A, C - A), corta(B, medio(C, D) - B, A, C - A)
    q12 &= np.allclose(X, A + (C - A) / 3) and np.allclose(Y, A + 2 * (C - A) / 3)
confere("Teorema 1", bool(tales), True)
confere("Corolário 2 e Exemplo 9", bool(triangulo), True)
confere("Proposição 2", bool(media), True)
confere("Proposição 3", bool(trapezio), True)
confere("Exemplo 8", bool(varignon), True)

print("\n--- A ideia da demonstração, com razão irracional ---")
AC_AB = 2 ** 0.5  # AB = 1 e AC igual à diagonal do quadrado de lado 1
for n in (1, 10, 100, 1000, 10**6):
    k = int(AC_AB * n)
    print(f"n = {n}: {k}/{n} <= AC/AB < {k + 1}/{n}")
    confere("  intervalo", k / n <= AC_AB < (k + 1) / n, True)

print("\n--- Exemplos ---")
confere("1", R(5 * 6, 4), R(15, 2))
confere("2", sp.solve(sp.Eq(x / (x + 2), R(6, 9)), x)[0], 4)
confere("3", (12 * R(3, 8), 12 - 12 * R(3, 8)), (R(9, 2), R(15, 2)))
confere("4", (R(4, 10), 5 / (5 + R(15, 2))), (R(2, 5), R(2, 5)))
confere("5", [f * R(90, 75) for f in (20, 30, 25)], [24, 36, 30])
confere("6", R(7 + 9 + 12, 2), 14)
A, B, C, D = (0, 0), (14, 0), (10, 5), (2, 5)
confere("7", (dist(medio(A, D), medio(B, C)), dist(medio(A, C), medio(B, D))), (11.0, 3.0))
confere("9", 18 * R(1, 3), 6)

print("\n--- Questões ---")
A, C = np.zeros(2), np.array([8.0, 0])  # 1(e): AB = 6, BC = 5, CA = 8
xb = (36 + 64 - 25) / 16
B = np.array([xb, (36 - xb**2) ** 0.5])
M, N = medio(A, B), medio(A, C)
N2 = np.array([2 * M[0] - N[0], 0])
confere("1(e)", (0 < N2[0] < 8, bool(np.isclose(dist(M, N2), dist(B, C) / 2)), bool(np.allclose(N, N2))), (True, True, False))
confere("2", 4 * R(9, 2) / 3, 6)
confere("5", sorted(sp.solve(sp.Eq((x + 1) * (x + 3), 24), x)), [-7, 3])
confere("6", sp.solve((x + x + 4) / 2 - 10, x)[0], 8)
confere("7", [q * R(540, 450) for q in (120, 180, 150)], [144, 216, 180])
confere("8", 2 * R(10, 2) + 2 * R(16, 2), 26)
CE, AF = 15 * R(8, 20), 10 * R(12, 20)
confere("9", (CE, 15 - CE, AF, 10 - AF), (6, 9, 6, 4))
confere("11", bool(q11), True)
confere("12", bool(q12), True)

AZUL, VERM, VERDE, LARANJA = "tab:blue", "tab:red", "tab:green", "tab:orange"


def linha(ax, *pontos, cor=AZUL, **kw):
    ax.plot(*zip(*pontos), **{"color": cor, "lw": 2, **kw})


def arco(ax, p, v, q, r, cor, n=1):
    """Marca o ângulo pvq com n arcos."""
    a, b = [np.arctan2(*np.subtract(k, v)[::-1]) for k in (p, q)]
    if (b - a) % (2 * np.pi) > np.pi:
        a, b = b, a
    t = np.linspace(a, a + (b - a) % (2 * np.pi), 60)
    for k in range(n):
        ax.plot(v[0] + (r + 0.13 * k) * np.cos(t), v[1] + (r + 0.13 * k) * np.sin(t), color=cor, lw=2)


def marca(ax, p, q, n):
    """n tracinhos no meio do segmento pq."""
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.hypot(*(q - p))
    for k in range(n):
        c = (p + q) / 2 + u * 0.13 * (k - (n - 1) / 2)
        v = np.array([-u[1], u[0]]) * 0.14
        ax.plot(*zip(c - v, c + v), color="black", lw=1.6)


def nomeia(ax, p, nome, dx, dy):
    ax.plot(*p, "o", color="black", ms=5, zorder=4)
    ax.annotate(nome, p, textcoords="offset points", xytext=(dx, dy), ha="center", va="center", fontsize=12)


def acaba(fig, eixos):
    for ax in eixos:
        ax.set_aspect("equal")
        ax.axis("off")
        ax.margins(0.09)
    fig.tight_layout()


def feixe(ax, alturas, x0, x1, nomes, cor="gray", **kw):
    for h, nome in zip(alturas, nomes):
        linha(ax, (x0, h), (x1, h), cor=cor, **{"lw": 1.4, **kw})
        ax.text(x1 + 0.15, h, nome, va="center", fontsize=12, style="italic")


# Figura 1: a proposição 1 e um feixe
fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.2))
feixe(ax1, (4, 2, 0), -0.6, 7.2, "rmn")
A, B, C = [np.array([0.4 + 0.25 * (4 - h), h]) for h in (4, 2, 0)]
E, F, G = [np.array([3.0 + 0.8 * (4 - h), h]) for h in (4, 2, 0)]
H, L = E + (B - A), F + (C - B)
linha(ax1, A - 0.25 * (B - A), C + 0.25 * (B - A))
linha(ax1, E - 0.25 * (F - E), G + 0.25 * (F - E), cor=VERM)
linha(ax1, E, H, cor=VERDE, ls="--")
linha(ax1, F, L, cor=VERDE, ls="--")
for p, q in ((A, B), (B, C), (E, H), (F, L)):
    marca(ax1, p, q, 1)
arco(ax1, H, E, F, 0.55, LARANJA)
arco(ax1, L, F, G, 0.55, LARANJA)
arco(ax1, E, F, H, 0.5, VERDE, 2)
arco(ax1, F, G, L, 0.5, VERDE, 2)
for p, k, dx, dy in [(A, "A", -12, 9), (B, "B", -12, 9), (C, "C", -12, 9), (E, "E", 12, 9), (F, "F", 13, 9), (G, "G", 13, 9),
                     (H, "H", -5, -12), (L, "L", -5, -12)]:
    nomeia(ax1, p, k, dx, dy)
ax1.set_title("AB = BC, então EF = FG")
hs = [4, 3, 2, 1, 0]
feixe(ax2, hs, -0.6, 7.2, [""] * 5)
s = [np.array([0.3 + 0.3 * (4 - h), h]) for h in hs]
t = [np.array([6.4 - 0.85 * (4 - h), h]) for h in hs]
linha(ax2, s[0], s[-1])
linha(ax2, t[0], t[-1], cor=VERM)
for p, q in zip(s, s[1:]):
    marca(ax2, p, q, 1)
for p, q in zip(t, t[1:]):
    marca(ax2, p, q, 2)
ax2.set_title("Partes iguais em uma, partes iguais na outra")
acaba(fig1, (ax1, ax2))

# Figura 2: demonstração do teorema de Tales
fig2, ax = plt.subplots(figsize=(9, 7))
n, U, AC = 4, 1.0, 6.6
ps = [np.array([0.5 + 0.2 * k * U, 7 - k * U]) for k in range(8)]
qs = [np.array([4.6 + 0.55 * k * U, 7 - k * U]) for k in range(8)]
for k in range(8):
    linha(ax, (-0.8, 7 - k), (9.6, 7 - k), cor="gray", lw=1, ls=":")
for h in (0, n, AC):
    linha(ax, (-0.8, 7 - h), (9.6, 7 - h), cor="black", lw=1.8)
linha(ax, ps[0], ps[-1])
linha(ax, qs[0], qs[-1], cor=VERM)
for lista, letra, lado in ((ps, "P", -1), (qs, "Q", 1)):
    for k, p in enumerate(lista):
        ax.plot(*p, "o", color="black", ms=4, zorder=4)
        ax.annotate(f"${letra}_{k}$", p, textcoords="offset points", xytext=(18 * lado, 9), ha="center", va="center", fontsize=11)
for p0, d, k, lado in ((ps[0], (0.2, -1), "ABC", 1), (qs[0], (0.55, -1), "EFG", -1)):
    for nome, h in zip(k, (0, n, AC)):
        p = p0 + h * np.array(d)
        ax.plot(*p, "s", color=LARANJA, ms=8, zorder=5)
        ax.annotate(nome, p, textcoords="offset points", xytext=(15 * lado, 10), ha="center", va="center", fontsize=13, color=LARANJA, weight="bold")
confere("figura 2: k = 6", 6 * U <= AC < 7 * U, True)
ax.set_title("n = 4 partes em AB; C fica entre $P_6$ e $P_7$, e G, entre $Q_6$ e $Q_7$")
acaba(fig2, (ax,))

# Figura 3: bases médias
fig3, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.8))
A, B, C = np.array([2, 4.0]), np.array([0, 0.0]), np.array([6, 0.0])
M, N, P = medio(A, B), medio(A, C), medio(B, C)
linha(ax1, A, B, C, A)
linha(ax1, M, N, cor=VERM, lw=3)
linha(ax1, N, P, cor=VERDE, ls="--")
for p, q, k in ((A, M, 1), (M, B, 1), (A, N, 2), (N, C, 2), (B, P, 3), (P, C, 3), (M, N, 3)):
    marca(ax1, p, q, k)
for p, k, dx, dy in [(A, "A", 0, 13), (B, "B", -12, -4), (C, "C", 12, -4), (M, "M", -13, 5), (N, "N", 13, 5), (P, "P", 0, -14)]:
    nomeia(ax1, p, k, dx, dy)
ax1.set_title("Triângulo: MN = BC/2")
A, B, C, D = [np.array(p, float) for p in ((0, 0), (7, 0), (5, 3.6), (1.4, 3.6))]
M, N, P = medio(A, D), medio(B, C), medio(A, C)
linha(ax2, A, B, C, D, A)
linha(ax2, A, C, cor="gray", ls="--")
linha(ax2, M, P, cor=VERM, lw=3)
linha(ax2, P, N, cor=LARANJA, lw=3)
for p, q, k in ((A, M, 1), (M, D, 1), (B, N, 2), (N, C, 2)):
    marca(ax2, p, q, k)
ax2.text(*(medio(M, P) + (0, 0.25)), "CD/2", ha="center", color=VERM, fontsize=11)
ax2.text(*(medio(P, N) + (0, 0.25)), "AB/2", ha="center", color=LARANJA, fontsize=11)
for p, k, dx, dy in [(A, "A", -12, -4), (B, "B", 12, -4), (C, "C", 8, 12), (D, "D", -8, 12), (M, "M", -13, 5), (N, "N", 13, 5), (P, "P", 5, -13)]:
    nomeia(ax2, p, k, dx, dy)
ax2.set_title("Trapézio: MN = (AB + CD)/2")
acaba(fig3, (ax1, ax2))

# Figura 4: divisão em cinco partes
fig4, ax = plt.subplots(figsize=(9, 4.6))
A, B = np.zeros(2), np.array([8.0, 0])
u = 1.25 * np.array([np.cos(np.radians(32)), np.sin(np.radians(32))])
ds = [k * u for k in range(6)]
linha(ax, A, 5.5 * u, cor=VERDE)
linha(ax, A, B)
for k in range(1, 6):
    e = corta(ds[k], B - ds[5], A, B)
    linha(ax, ds[k], e, cor=VERM, ls="-" if k == 5 else "--", lw=1.6)
    confere(f"figura 4: ponto {k}", float(e[0]), 8 * k / 5)
    nomeia(ax, ds[k], f"$D_{k}$", -5, 14)
    if k < 5:
        nomeia(ax, e, f"$E_{k}$", 0, -15)
nomeia(ax, A, "A", -12, -4)
nomeia(ax, B, "B", 12, -4)
ax.set_title("As paralelas a $D_5B$ dividem AB em cinco partes congruentes")
acaba(fig4, (ax,))

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
plt.show()
