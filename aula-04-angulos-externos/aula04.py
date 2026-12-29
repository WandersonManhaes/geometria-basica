"""Aula 4 - Ângulos externos de um triângulo: confere os exemplos e as questões e gera as figuras."""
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


def ang(p, v, q):
    """Medida, em graus, do ângulo de vértice v e lados vp e vq."""
    a, b = np.subtract(p, v), np.subtract(q, v)
    return float(np.degrees(np.arccos(np.dot(a, b) / (np.hypot(*a) * np.hypot(*b)))))


def existe(a, b, c):
    """Existe triângulo de lados a, b e c?"""
    return 2 * max(a, b, c) < a + b + c


x = sp.symbols("x")
print("--- Teoremas, testados em 2000 triângulos sorteados ---")
sorteio = np.random.default_rng(4)
ok1 = ok2 = ok3 = ok8 = ok9 = ok10 = ok12 = True
for _ in range(2000):
    A, B, C = sorteio.uniform(0, 10, (3, 2))
    a, b, c = dist(B, C), dist(A, C), dist(A, B)
    if a + b + c - 2 * max(a, b, c) < 0.05 or abs(b - c) < 0.01:
        continue  # descarta triângulos quase degenerados ou quase isósceles
    D = 2 * C - B
    ok1 &= ang(A, C, D) > max(ang(B, A, C), ang(A, B, C))
    ok2 &= (b > c) == (ang(A, B, C) > ang(A, C, B))
    ok3 &= existe(a, b, c)
    P = sorteio.dirichlet([1, 1, 1]) @ np.array([A, B, C])
    ok8 &= ang(B, P, C) > ang(B, A, C)
    ok9 &= dist(A, (B + C) / 2) < (b + c) / 2
    ok10 &= dist(P, A) + dist(P, B) + dist(P, C) > (a + b + c) / 2
    u = (B - A) / c + (C - A) / b  # direção da bissetriz de A
    s = np.linalg.solve(np.column_stack([u, B - C]), B - A)[0]
    ok12 &= (ang(A, A + s * u, C) > 90) == (b > c)
confere("Teorema 1", bool(ok1), True)
confere("Teorema 2", bool(ok2), True)
confere("Teorema 3", bool(ok3), True)
confere("Exemplo 8", bool(ok8), True)
confere("Exemplo 9", bool(ok9), True)
confere("Questão 10", bool(ok10), True)
confere("Questão 12", bool(ok12), True)

print("\n--- Exemplos ---")
confere("1", 3 * sp.solve(3 * x + 10 - 5 * x + 30, x)[0] + 10, 70)
confere("5", [existe(5, 6, k) for k in (10, 11, 12)], [True, False, False])
terceiro = [k for k in range(1, 40) if existe(7, 12, k)]
confere("6", (terceiro[0], terceiro[-1], len(terceiro)), (6, 18, 13))
confere("7", [4 + 9 + k for k in (4, 9) if existe(4, 9, k)], [22])

print("\n--- Questões ---")
confere("2", 4 * sp.solve(4 * x + 5 - 6 * x + 35, x)[0] + 5, 85)
confere("3", 2 * (3 * sp.solve(3 * x + 4 - 5 * x + 18, x)[0] + 4), 74)
confere("4. existe", existe(8, 5, 10), True)
terceiro = [k for k in range(1, 40) if existe(6, 10, k)]
confere("5", (len(terceiro), 16 + terceiro[0], 16 + terceiro[-1]), (11, 21, 31))
confere("6", [(20 - 2 * k, k) for k in range(1, 10) if existe(k, k, 20 - 2 * k)], [(8, 6), (6, 7), (4, 8), (2, 9)])
confere("7", (30 - 18, 30 + 18), (12, 48))
A, B, C, D = (0, 0), (5, -1), (6, 4), (1, 3)
p = dist(A, B) + dist(B, C) + dist(C, D) + dist(D, A)
confere("11", p / 2 < dist(A, C) + dist(B, D) < p, True)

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


# Figura 1: bissetriz e opostos pelo vértice
fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.6))
A, t = np.array([0, 0]), np.radians([10, 70])
B, C = 3.2 * np.array([np.cos(t[1]), np.sin(t[1])]), 3.2 * np.array([np.cos(t[0]), np.sin(t[0])])
D = (B + C) / 2
linha(ax1, 1.35 * B, A, 1.35 * C)
linha(ax1, A, 1.5 * D, cor=VERM)
linha(ax1, B, C, cor="gray", ls="--")
marca(ax1, A, B, 1)
marca(ax1, A, C, 1)
marca(ax1, B, D, 2)
marca(ax1, D, C, 2)
arco(ax1, B, A, D, 0.75, VERDE)
arco(ax1, D, A, C, 0.85, VERDE)
for p, k, dx, dy in [(A, "A", -13, -4), (B, "B", -13, 6), (C, "C", 6, -14), (D, "D", 14, -2)]:
    nomeia(ax1, p, k, dx, dy)
ax1.set_title("Bissetriz: AB = AC e D é ponto médio de BC")
O, A, B = np.array([0, 0]), np.array([-2.6, -0.9]), np.array([-1.3, 2.1])
C, D = -A, -B
linha(ax2, A, C)
linha(ax2, B, D)
arco(ax2, A, O, B, 0.6, VERM)
arco(ax2, C, O, D, 0.6, VERM)
arco(ax2, B, O, C, 0.45, VERDE, 2)
arco(ax2, D, O, A, 0.45, VERDE, 2)
for p, k, dx, dy in [(A, "A", -13, 0), (B, "B", -12, 6), (C, "C", 13, 0), (D, "D", 12, -6), (O, "O", 2, -20)]:
    nomeia(ax2, p, k, dx, dy)
ax2.set_title("Opostos pelo vértice: dois pares congruentes")
acaba(fig1, (ax1, ax2))

# Figura 2: os seis ângulos externos e a demonstração do Teorema 1
fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 5))
T = [np.array(p, float) for p in [(0, 0), (4, 0), (1.3, 2.8)]]
ax1.fill(*zip(*T), color=AZUL, alpha=0.2)
for i, cor in enumerate([VERM, VERDE, LARANJA]):
    v, p, q = T[i], T[(i + 1) % 3], T[(i + 2) % 3]
    p2, q2 = v - (p - v) / dist(p, v) * 1.5, v - (q - v) / dist(q, v) * 1.5
    linha(ax1, p, p2)
    linha(ax1, q, q2)
    arco(ax1, p, v, q2, 0.5, cor)
    arco(ax1, q, v, p2, 0.62, cor)
for p, k, dx, dy in [(T[0], "A", 13, 9), (T[1], "B", -21, 8), (T[2], "C", 0, -20)]:
    nomeia(ax1, p, k, dx, dy)
ax1.set_title("Seis ângulos externos: dois congruentes por vértice")
A, B, C, D = [np.array(p, float) for p in [(1.2, 3), (0, 0), (3.4, 0), (6.2, 0)]]
M = (A + C) / 2
E = 2 * M - B
ax2.fill(*zip(A, M, B), color=VERDE, alpha=0.2)
ax2.fill(*zip(C, M, E), color=VERDE, alpha=0.2)
linha(ax2, D, B, A, C)
linha(ax2, B, E, C, cor=VERM, ls="--")
marca(ax2, A, M, 1)
marca(ax2, M, C, 1)
marca(ax2, B, M, 2)
marca(ax2, M, E, 2)
arco(ax2, B, A, C, 0.45, LARANJA)
arco(ax2, A, C, E, 0.45, LARANJA)
arco(ax2, A, C, D, 0.7, "black")
for p, k, dx, dy in [(A, "A", 0, 13), (B, "B", -8, -12), (C, "C", 0, -14), (D, "D", 0, -14), (M, "M", 0, 17), (E, "E", 12, 6)]:
    nomeia(ax2, p, k, dx, dy)
ax2.set_title("Teorema 1: Â = AĈE, que é parte de AĈD")
acaba(fig2, (ax1, ax2))

# Figura 3: Teoremas 2 e 3
fig3, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 5))
A, B, C = [np.array(p, float) for p in [(1, 2.8), (0, 0), (5.4, 0)]]
D = A + (C - A) * dist(A, B) / dist(A, C)
ax1.fill(*zip(A, B, C), color=AZUL, alpha=0.15)
linha(ax1, A, B, C, A)
linha(ax1, B, D, cor=VERM, ls="--")
marca(ax1, A, B, 1)
marca(ax1, A, D, 1)
arco(ax1, A, B, D, 0.6, LARANJA)
arco(ax1, A, D, B, 0.45, LARANJA)
arco(ax1, A, C, B, 0.8, VERDE, 2)
for p, k, dx, dy in [(A, "A", 0, 13), (B, "B", -10, -10), (C, "C", 11, -8), (D, "D", 10, 11)]:
    nomeia(ax1, p, k, dx, dy)
ax1.set_title("Teorema 2: AC > AB implica ângulo B > ângulo C")
A, B, C = [np.array(p, float) for p in [(1.6, 1.7), (0, 0), (4.6, 0)]]
D = A + (A - B) * dist(A, C) / dist(A, B)
ax2.fill(*zip(A, B, C), color=AZUL, alpha=0.15)
linha(ax2, A, B, C, A)
linha(ax2, A, D, C, cor=VERM, ls="--")
marca(ax2, A, C, 1)
marca(ax2, A, D, 1)
arco(ax2, A, C, D, 0.65, LARANJA)
arco(ax2, A, D, C, 0.65, LARANJA)
for p, k, dx, dy in [(A, "A", -12, 7), (B, "B", -10, -10), (C, "C", 11, -8), (D, "D", 0, 13)]:
    nomeia(ax2, p, k, dx, dy)
ax2.set_title("Teorema 3: BD = AB + AC > BC")
acaba(fig3, (ax1, ax2))

# Figura 4: exemplos 8 e 9
fig4, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
A, B, C, P = [np.array(p, float) for p in [(1.8, 3.6), (0, 0), (5, 0), (2.2, 1.2)]]
Q = B + (P - B) * np.linalg.solve(np.column_stack([P - B, A - C]), A - B)[0]
ax1.fill(*zip(A, B, C), color=AZUL, alpha=0.15)
linha(ax1, A, B, C, A)
linha(ax1, B, P, C, cor=VERM)
linha(ax1, P, Q, cor=VERM, ls="--")
arco(ax1, B, A, C, 0.45, VERDE)
arco(ax1, B, Q, C, 0.4, LARANJA)
arco(ax1, B, P, C, 0.35, VERM)
for p, k, dx, dy in [(A, "A", 0, 13), (B, "B", -10, -10), (C, "C", 11, -8), (P, "P", -2, 14), (Q, "Q", 12, 9)]:
    nomeia(ax1, p, k, dx, dy)
ax1.set_title("Exemplo 8: ângulo em P > ângulo em Q > ângulo em A")
A, B, C = [np.array(p, float) for p in [(1.2, 2.2), (0, 0), (5, 0)]]
M = (B + C) / 2
E = 2 * M - A
ax2.fill(*zip(A, M, B), color=VERDE, alpha=0.2)
ax2.fill(*zip(E, M, C), color=VERDE, alpha=0.2)
linha(ax2, A, B, C, A)
linha(ax2, A, E, C, cor=VERM, ls="--")
marca(ax2, B, M, 1)
marca(ax2, M, C, 1)
marca(ax2, A, M, 2)
marca(ax2, M, E, 2)
for p, k, dx, dy in [(A, "A", 0, 13), (B, "B", -10, -10), (C, "C", 11, 8), (M, "M", 10, 12), (E, "E", 0, -13)]:
    nomeia(ax2, p, k, dx, dy)
ax2.set_title("Exemplo 9: AE = 2·AM < AC + CE = AC + AB")
acaba(fig4, (ax1, ax2))

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
plt.show()
