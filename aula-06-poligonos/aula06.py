"""Aula 6 - Polígonos: confere os exemplos e as questões e gera as figuras."""
from itertools import combinations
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


def polar(r, graus):
    return r * np.array([np.cos(np.radians(graus)), np.sin(np.radians(graus))])


def vira(p, q, r):
    """Positivo se o caminho p, q, r vira à esquerda."""
    (a, b), (c, d) = np.subtract(q, p), np.subtract(r, q)
    return float(a * d - b * c)


def convexo(P):
    s = [vira(P[i - 2], P[i - 1], P[i]) for i in range(len(P))]
    return all(k > 0 for k in s) or all(k < 0 for k in s)


def internos(P):
    """Ângulos internos de um polígono convexo."""
    n = len(P)
    return [ang(P[i - 1], P[i], P[(i + 1) % n]) for i in range(n)]


def diagonais(n):
    """Conta os pares de vértices que não pertencem a um mesmo lado."""
    return sum((j - i) % n not in (1, n - 1) for i, j in combinations(range(n), 2))


def lados(P):
    return [dist(P[i - 1], P[i]) for i in range(len(P))]


x, n = sp.symbols("x n", positive=True)
print("--- Resultados, testados em figuras sorteadas ---")
sorteio = np.random.default_rng(6)
confere("Proposição 1", all(diagonais(k) == k * (k - 3) // 2 for k in range(3, 40)), True)
soma = externos = True
for _ in range(1000):
    k = int(sorteio.integers(3, 12))
    t = np.sort(sorteio.uniform(0, 2 * np.pi, k))
    P = np.column_stack([3 * np.cos(t), 2 * np.sin(t)])  # vértices em uma elipse: polígono convexo
    if min(lados(P)) < 0.01:
        continue
    soma &= convexo(P) and np.isclose(sum(internos(P)), 180 * (k - 2), atol=1e-4)
    externos &= np.isclose(sum(180 - a for a in internos(P)), 360, atol=1e-4)
confere("Teorema 1", bool(soma), True)
confere("Teorema 2", bool(externos), True)
props = retang = losang = trap = True
for _ in range(1000):
    b, c, h, d = sorteio.uniform(1, 5, 4)
    A, B, D = np.zeros(2), np.array([b, 0]), np.array([c - 3, h])
    C = B + D  # paralelogramo
    u = internos([A, B, C, D])
    props &= np.isclose(dist(A, D), dist(B, C)) and np.isclose(u[0], u[2]) and np.isclose(u[0] + u[1], 180)
    props &= np.allclose((A + C) / 2, (B + D) / 2)
    retang &= np.isclose(dist((0, 0), (b, h)), dist((b, 0), (0, h)))
    L = polar(b, 20 * c)  # losango de lado b
    losang &= np.isclose(np.dot([b, 0] + L, L - [b, 0]), 0)
    T = [(0, 0), (b + 2 * d, 0), (b + d, h), (d, h)]  # trapézio isósceles
    v = internos(T)
    trap &= np.isclose(v[0], v[1]) and np.isclose(dist(T[0], T[2]), dist(T[1], T[3]))
confere("Teorema 3", bool(props), True)
confere("Teorema 5(a), diagonais do retângulo", bool(retang), True)
confere("Teorema 5(b), diagonais do losango", bool(losang), True)
confere("Proposição 3", bool(trap), True)

print("\n--- Exemplos ---")
k = sp.solve((n - 2) * 180 - 1440, n)[0]
confere("1", (k, diagonais(int(k))), (10, 35))
confere("2", sp.Rational(360, 180 - 156), 15)
confere("3", sp.solve(n * (n - 3) - 54, n), [9])
confere("4", 3 * sp.solve(3 * x + 10 - 5 * x + 30, x)[0] + 10, 70)
D = polar(5, 70)
E5, A5, B5 = D + [5, 0], np.zeros(2), np.array([8.0, 0])
confere("5. AE é bissetriz", bool(np.isclose(ang(D, A5, E5), ang(E5, A5, B5))), True)
confere("5. perímetro", 2 * (5 + 8), 26)
confere("6", dist((0, 0), polar(6, 60)), 6.0)
A, B, C, D, P = (0, 0), (2, 0), (2, -2), (0, -2), (1, 3 ** 0.5)
confere("7", ang(D, P, C), 30.0)
T = [(0, 0), (10, 0), (10 - 2, 2 * 3 ** 0.5), (2, 2 * 3 ** 0.5)]
confere("9", sum(lados(T)), 24.0)

print("\n--- Questões ---")
k = sp.solve((n - 2) * 180 - 1980, n)[0]
confere("2", (k, diagonais(int(k))), (13, 65))
confere("3", (360 // 20, diagonais(18)), (18, 135))
v = sp.solve(x + 2 * x + 3 * x - 10 + 2 * x + 50 - 360, x)[0]
confere("4", [v, 2 * v, 3 * v - 10, 2 * v + 50], [40, 80, 110, 130])
confere("5", sp.solve(2 * (2 * x + 4) - 44, x)[0], 9)
confere("6", (sp.Rational(180 - 50, 2), 90 - sp.Rational(180 - 50, 2)), (65, 25))
T = [(0, 0), (16, 0), (13, 3 * 3 ** 0.5), (3, 3 * 3 ** 0.5)]
confere("7", sum(lados(T)), 38.0)
k = sp.solve(n * (n - 3) / 2 - 3 * n, n)[0]
confere("8", (k, (k - 2) * 180), (9, 1260))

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


def reto(ax, v, p, q, r=0.28):
    """Marca o ângulo reto de vértice v."""
    v, p, q = [np.array(k, float) for k in (v, p, q)]
    a, b = r * (p - v) / dist(p, v), r * (q - v) / dist(q, v)
    ax.plot(*zip(v + a, v + a + b, v + b), color="black", lw=1.5)


def reto(ax, v, p, q, r=0.28):
    """Marca o ângulo reto de vértice v."""
    v, p, q = [np.array(k, float) for k in (v, p, q)]
    a, b = r * (p - v) / dist(p, v), r * (q - v) / dist(q, v)
    ax.plot(*zip(v + a, v + a + b, v + b), color="black", lw=1.5)


def poligono(ax, P, cor=AZUL, alfa=0.18):
    ax.fill(*zip(*P), color=cor, alpha=alfa)
    linha(ax, *P, P[0], cor=cor)


# Figura 1: convexo, não convexo e triangulação
fig1, eixos = plt.subplots(1, 3, figsize=(13, 4.4))
P = [(0.6, 0), (3, 0.2), (4, 2), (2.2, 3.4), (0, 2.2)]
poligono(eixos[0], P, VERDE)
linha(eixos[0], (0.7, 1.9), (3.2, 1.4), cor="black", marker="o", ms=5)
eixos[0].set_title("Convexo")
Q = [(0.2, 0), (3.8, 0), (3.6, 3.2), (2, 1.1), (0.3, 3)]
poligono(eixos[1], Q, VERM)
linha(eixos[1], (0.7, 2.2), (3.3, 2.4), cor="black", marker="o", ms=5)
eixos[1].set_title("Não convexo: o segmento sai do interior")
H = [polar(2, g) for g in (200, 260, 315, 10, 75, 140)]
confere("figura 1", (convexo(P), convexo(Q), convexo(H)), (True, False, True))
poligono(eixos[2], H)
for k in (2, 3, 4):
    linha(eixos[2], H[0], H[k], cor=VERM, ls="--")
nomeia(eixos[2], H[0], "A", -12, -4)
eixos[2].set_title("n = 6: 3 diagonais por A, 4 triângulos")
acaba(fig1, eixos)

# Figura 2: quadriláteros notáveis
fig2, eixos = plt.subplots(2, 3, figsize=(12, 6.4))
r3 = 3 ** 0.5
nomes = {
    "Trapézio": [(0, 0), (4, 0), (2.9, 2), (0.6, 2)],
    "Trapézio isósceles": [(0, 0), (4, 0), (3.1, 2), (0.9, 2)],
    "Paralelogramo": [(0, 0), (3, 0), (4, 2), (1, 2)],
    "Retângulo": [(0, 0), (3.8, 0), (3.8, 2), (0, 2)],
    "Losango": [(0, 0), (2.4, 0), (3.6, 1.2 * r3), (1.2, 1.2 * r3)],
    "Quadrado": [(0, 0), (2.1, 0), (2.1, 2.1), (0, 2.1)],
}
for ax, (nome, P), cor in zip(eixos.flat, nomes.items(), [LARANJA, LARANJA, AZUL, VERDE, VERDE, VERM]):
    confere("figura 2: " + nome, convexo(P), True)
    poligono(ax, P, cor)
    linha(ax, P[0], P[2], cor="gray", ls="--", lw=1.3)
    linha(ax, P[1], P[3], cor="gray", ls="--", lw=1.3)
    if nome in ("Retângulo", "Quadrado"):
        for i in range(4):
            reto(ax, P[i], P[i - 1], P[(i + 1) % 4], 0.2)
    if nome in ("Losango", "Quadrado"):
        for i in range(4):
            marca(ax, P[i - 1], P[i], 1)
    elif nome in ("Paralelogramo", "Retângulo"):
        for i in range(4):
            marca(ax, P[i - 1], P[i], 1 + i % 2)
    elif nome == "Trapézio isósceles":
        marca(ax, P[1], P[2], 1)
        marca(ax, P[3], P[0], 1)
    ax.set_title(nome)
acaba(fig2, eixos.flat)

# Figura 3: Teorema 3 e Proposição 3
fig3, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 4.8))
A, B, C, D = [np.array(k, float) for k in [(0, 0), (4.2, 0), (5.6, 2.6), (1.4, 2.6)]]
O = (A + C) / 2
poligono(ax1, [A, B, C, D])
linha(ax1, A, C, cor=VERM)
linha(ax1, B, D, cor="gray", ls="--")
arco(ax1, B, A, C, 0.9, LARANJA)
arco(ax1, D, C, A, 0.9, LARANJA)
arco(ax1, C, A, D, 0.6, VERDE, 2)
arco(ax1, A, C, B, 0.6, VERDE, 2)
for p, k, dx, dy in [(A, "A", -10, -10), (B, "B", 9, -11), (C, "C", 10, 10), (D, "D", -9, 11), (O, "O", 2, 16)]:
    nomeia(ax1, p, k, dx, dy)
ax1.set_title("Teorema 3: ABC ≡ CDA por ALA")
A, B, C, D, E = [np.array(k, float) for k in [(0, 0), (5.4, 0), (4.2, 2.6), (1.2, 2.6), (2.4, 0)]]
poligono(ax2, [A, B, C, D])
ax2.fill(*zip(A, E, D), color=VERDE, alpha=0.2)
linha(ax2, D, E, cor=VERM, ls="--")
for p, q, k in [(A, D, 1), (D, E, 1), (C, B, 1), (D, C, 2), (E, B, 2)]:
    marca(ax2, p, q, k)
arco(ax2, E, A, D, 0.5, LARANJA)
arco(ax2, D, E, A, 0.5, LARANJA)
arco(ax2, A, B, C, 0.5, LARANJA)
for p, k, dx, dy in [(A, "A", -10, -10), (B, "B", 9, -11), (C, "C", 10, 10), (D, "D", -9, 11), (E, "E", 0, -14)]:
    nomeia(ax2, p, k, dx, dy)
ax2.set_title("Proposição 3: EBCD é paralelogramo, logo DE = AD")
acaba(fig3, (ax1, ax2))

# Figura 4: exemplos 5 e 7
fig4, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.4))
A, B, D, E = A5, B5, polar(5, 70), E5
C = B + D
poligono(ax1, [A, B, C, D])
linha(ax1, A, E, cor=VERM)
arco(ax1, B, A, E, 1.0, LARANJA)
arco(ax1, E, A, D, 1.2, LARANJA)
arco(ax1, D, E, A, 1.0, LARANJA)
for p, k, dx, dy in [(A, "A", -10, -10), (B, "B", 9, -11), (C, "C", 10, 10), (D, "D", -9, 11), (E, "E", 0, 13)]:
    nomeia(ax1, p, k, dx, dy)
ax1.text(*((D + E) / 2 + [0, 0.25]), "5", ha="center", fontsize=12)
ax1.text(*((C + E) / 2 + [0, 0.25]), "3", ha="center", fontsize=12)
ax1.set_title("Exemplo 5: ADE é isósceles", pad=16)
A, B, C, D, P = [np.array(k, float) for k in [(0, 0), (2, 0), (2, -2), (0, -2), (1, 3 ** 0.5)]]
poligono(ax2, [A, B, C, D])
poligono(ax2, [A, B, P], VERDE)
linha(ax2, D, P, C, cor=VERM)
arco(ax2, D, P, C, 0.6, LARANJA)
for p, k, dx, dy in [(A, "A", -12, 0), (B, "B", 12, 0), (C, "C", 10, -10), (D, "D", -10, -10), (P, "P", 0, 13)]:
    nomeia(ax2, p, k, dx, dy)
ax2.text(1, 0.93, "30°", ha="center", fontsize=11)
ax2.set_title("Exemplo 7: quadrado e triângulo equilátero")
acaba(fig4, (ax1, ax2))

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
plt.show()
