"""Aula 5 - Perpendicularidade e paralelismo: confere os exemplos e as questões e gera as figuras."""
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


def pe(p, a, b):
    """Pé da perpendicular baixada de p à reta ab."""
    p, a, b = [np.array(k, float) for k in (p, a, b)]
    return a + (b - a) * np.dot(p - a, b - a) / np.dot(b - a, b - a)


def polar(r, graus):
    return r * np.array([np.cos(np.radians(graus)), np.sin(np.radians(graus))])


x = sp.symbols("x")
print("--- Resultados, testados em 2000 figuras sorteadas ---")
sorteio = np.random.default_rng(5)
soma = externo = perto = mediana = bissetrizes = True
for _ in range(2000):
    A, B, C = sorteio.uniform(0, 10, (3, 2))
    angulos = [ang(B, A, C), ang(A, B, C), ang(A, C, B)]
    if min(angulos) < 1:
        continue  # descarta triângulos quase degenerados
    soma &= np.isclose(sum(angulos), 180)
    externo &= np.isclose(ang(A, C, 2 * C - B), angulos[0] + angulos[1])
    Q = pe(A, B, C)
    perto &= all(dist(A, Q) <= dist(A, B + k * (C - B)) for k in np.linspace(-1, 2, 31))
    R = pe(B, A, C)  # o triângulo ARB é retângulo em R
    mediana &= np.isclose(dist(R, (A + B) / 2), dist(A, B) / 2)
    a, b, c = dist(B, C), dist(A, C), dist(A, B)
    I = (a * A + b * B + c * C) / (a + b + c)
    bissetrizes &= np.isclose(ang(B, I, C), 90 + angulos[0] / 2)
confere("Proposição 2", bool(perto), True)
confere("Teorema 3", bool(soma), True)
confere("Corolário 3, item 1", bool(externo), True)
confere("Proposição 5", bool(mediana), True)
confere("Exemplo 6", bool(bissetrizes), True)

print("\n--- Exemplos ---")
confere("1", 3 * sp.solve(3 * x + 20 - 5 * x + 10, x)[0] + 20, 65)
confere("2. x", sp.solve(2 * x + 15 + 3 * x + 40 - 180, x)[0], 25)
v = sp.solve(x + 2 * x + 3 * x + 30 - 180, x)[0]
confere("3", [v, 2 * v, 3 * v + 30], [25, 50, 105])
confere("4", (118 - 47, 180 - 118), (71, 62))
confere("5", ang(polar(1, 180 - 35), (0, 0), polar(1, 180 + 48)), 83.0)
confere("7", 6 * sp.cos(sp.pi / 3), 3)
A, B = np.array([0.0, 2.0]), np.array([6.0, 3.0])
X = np.array([6 * 2 / (2 + 3), 0])  # onde o segmento A'B corta o eixo x
menor = min(dist(A, (k, 0)) + dist((k, 0), B) for k in np.linspace(-2, 8, 1001))
confere("8", dist(A, X) + dist(X, B) <= menor + 1e-12, True)

print("\n--- Questões ---")
confere("2", 7 * sp.solve(7 * x - 12 - 4 * x - 33, x)[0] - 12, 93)
v = sp.solve(x + 10 + 2 * x - 5 + 3 * x + 25 - 180, x)[0]
confere("3", [v + 10, 2 * v - 5, 3 * v + 25], [35, 45, 100])
confere("4", (180 - 124, 180 - 2 * (180 - 124)), (56, 68))
confere("6", 80 // 2 - (90 - 60), 10)
confere("7", 14 * sp.sin(sp.pi / 6), 7)
v = sp.solve(5 * x - 180, x)[0]
confere("8", (v, 2 * v), (36, 72))
A, B, C = polar(1, 0) * 0, polar(1, 0), polar(1, 36)
D = polar(dist(B, C), 36)
confere("8. AD = BD = BC", bool(np.isclose(dist(A, D), dist(B, D)) and np.isclose(dist(B, D), dist(B, C))), True)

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


# Figura 1: perpendicular por P e mediatriz
fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))
P, D, E, A, B = [np.array(k, float) for k in [(2.6, 2.2), (2.6, -2.2), (2.6, 0), (0, 0), (4.6, 0)]]
linha(ax1, (-0.8, 0), (5.4, 0))
linha(ax1, P, A, D, cor=VERDE)
linha(ax1, P, D, cor=VERM, ls="--")
marca(ax1, A, P, 1)
marca(ax1, A, D, 1)
arco(ax1, P, A, B, 0.7, LARANJA)
arco(ax1, D, A, B, 0.8, LARANJA)
reto(ax1, E, B, P)
for p, k, dx, dy in [(P, "P", 0, 13), (D, "D", 0, -13), (E, "E", -11, -12), (A, "A", -9, 12), (B, "B", 0, -14)]:
    nomeia(ax1, p, k, dx, dy)
ax1.text(5.3, 0.15, "r", fontsize=13, color=AZUL)
ax1.set_title("Perpendicular a r por P")
A, B, M, P = [np.array(k, float) for k in [(0, 0), (4, 0), (2, 0), (2, 2.6)]]
linha(ax2, A, B)
linha(ax2, (2, -1.4), (2, 3.6), cor=VERM)
linha(ax2, A, P, B, cor=VERDE, ls="--")
for p, q, n in [(A, M, 1), (M, B, 1), (A, P, 2), (P, B, 2)]:
    marca(ax2, p, q, n)
reto(ax2, M, B, P)
for p, k, dx, dy in [(A, "A", -12, -4), (B, "B", 12, -4), (M, "M", -12, -12), (P, "P", 14, 4)]:
    nomeia(ax2, p, k, dx, dy)
ax2.set_title("Mediatriz de AB: PA = PB")
acaba(fig1, (ax1, ax2))

# Figura 2: ângulos de uma transversal e soma dos ângulos
fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
A, B, u = np.array([2.9, 2.0]), np.array([1.7, 0.0]), polar(1, np.degrees(np.arctan2(2, 1.2)))
linha(ax1, (0, 2), (5, 2))
linha(ax1, (0, 0), (5, 0))
linha(ax1, B - 1.5 * u, A + 1.5 * u, cor=VERM)
meio = np.degrees(np.arctan2(u[1], u[0]))
for v, inicio in [(A, 1), (B, 5)]:
    # 1 no canto superior esquerdo e os outros no sentido horário
    for k, g in enumerate([(meio + 180) / 2, meio / 2, (meio + 180) / 2 + 180, meio / 2 + 180]):
        n = inicio + k
        ax1.text(*(v + polar(0.5, g)), str(n), ha="center", va="center", fontsize=13, weight="bold",
                 color=VERDE if n in (3, 5) else LARANJA if n in (4, 6) else "black")
nomeia(ax1, A, "", 0, 0)
nomeia(ax1, B, "", 0, 0)
ax1.text(5.1, 1.93, "r", fontsize=13, color=AZUL)
ax1.text(5.1, -0.07, "s", fontsize=13, color=AZUL)
ax1.text(*(A + 1.55 * u + [0.1, 0]), "t", fontsize=13, color=VERM)
ax1.set_title("Alternos internos: 3 e 5, 4 e 6")
A, B, C, D, E = [np.array(k, float) for k in [(1.7, 2.7), (0, 0), (5, 0), (-0.6, 2.7), (5.2, 2.7)]]
ax2.fill(*zip(A, B, C), color=AZUL, alpha=0.15)
linha(ax2, A, B, C, A)
linha(ax2, D, E, cor=VERM, ls="--")
arco(ax2, A, B, C, 0.6, VERDE)
arco(ax2, D, A, B, 0.6, VERDE)
arco(ax2, A, C, B, 0.8, LARANJA, 2)
arco(ax2, C, A, E, 0.8, LARANJA, 2)
arco(ax2, B, A, C, 0.45, "black")
for p, k, dx, dy in [(A, "A", 0, 13), (B, "B", -10, -10), (C, "C", 11, -8), (D, "D", 0, 13), (E, "E", 0, 13)]:
    nomeia(ax2, p, k, dx, dy)
ax2.set_title("Os três ângulos cabem em um ângulo raso", pad=14)
acaba(fig2, (ax1, ax2))

# Figura 3: hipotenusa-cateto e ponto médio da hipotenusa
fig3, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
D, E, F, G = [np.array(k, float) for k in [(0, 0), (0, 2.8), (2.4, 0), (-2.4, 0)]]
ax1.fill(*zip(D, E, F), color=AZUL, alpha=0.2)
ax1.fill(*zip(D, E, G), color=VERDE, alpha=0.2)
linha(ax1, G, E, D, cor=VERDE)
linha(ax1, G, D, cor=VERDE)
linha(ax1, D, F, E)
marca(ax1, E, F, 2)
marca(ax1, E, G, 2)
reto(ax1, D, F, E)
arco(ax1, D, F, E, 0.55, LARANJA)
arco(ax1, D, G, E, 0.55, LARANJA)
for p, k, dx, dy in [(D, "D", 0, -14), (E, "E", 0, 13), (F, "F", 11, -8), (G, "G", -11, -8)]:
    nomeia(ax1, p, k, dx, dy)
ax1.set_title("Teorema 5: DEG é uma cópia de ABC")
A, B, C = [np.array(k, float) for k in [(0, 0), (0, 2.6), (2.6 * 3 ** 0.5, 0)]]
M = (B + C) / 2
ax2.fill(*zip(A, B, M), color=VERDE, alpha=0.2)
linha(ax2, A, B, C, A)
linha(ax2, A, M, cor=VERM)
for p, q in [(A, M), (B, M), (M, C), (A, B)]:
    marca(ax2, p, q, 1)
reto(ax2, A, B, C)
arco(ax2, A, C, B, 0.9, LARANJA)
ax2.text(3.05, 0.13, "30°", fontsize=11)
ax2.text(0.13, 1.93, "60°", fontsize=11)
for p, k, dx, dy in [(A, "A", -10, -10), (B, "B", 0, 13), (C, "C", 11, -8), (M, "M", 8, 12)]:
    nomeia(ax2, p, k, dx, dy)
ax2.set_title("AM = BC/2; com 30°, também AB = BC/2")
acaba(fig3, (ax1, ax2))

# Figura 4: exemplos 5 e 8
fig4, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
V = np.array([0.0, 0.0])
A, B = V + polar(1.5 / np.sin(np.radians(35)), 145), V + polar(1.7 / np.sin(np.radians(48)), 228)
linha(ax1, (-3.4, A[1]), (1.2, A[1]))
linha(ax1, (-3.4, B[1]), (1.2, B[1]))
linha(ax1, A, V, B, cor=VERM)
linha(ax1, (-3.4, 0), (1.2, 0), cor="gray", ls="--")
arco(ax1, (1, A[1]), A, V, 0.7, VERDE)
arco(ax1, A, V, (-1, 0), 0.7, VERDE)
arco(ax1, (1, B[1]), B, V, 0.55, LARANJA, 2)
arco(ax1, B, V, (-1, 0), 0.55, LARANJA, 2)
ax1.text(A[0] + 0.85, A[1] - 0.35, "35°", fontsize=11)
ax1.text(B[0] + 0.78, B[1] + 0.2, "48°", fontsize=11)
for p, k, dx, dy in [(A, "A", 0, 13), (B, "B", 0, -14), (V, "V", 9, 11)]:
    nomeia(ax1, p, k, dx, dy)
ax1.text(1.3, A[1] - 0.07, "r", fontsize=13, color=AZUL)
ax1.text(1.3, B[1] - 0.07, "s", fontsize=13, color=AZUL)
ax1.set_title("Exemplo 5: paralela auxiliar por V")
A, B, A2, Y = [np.array(k, float) for k in [(0, 2), (6, 3), (0, -2), (4.2, 0)]]
linha(ax2, (-0.8, 0), (6.8, 0))
linha(ax2, A, X, B, cor=VERDE)
linha(ax2, A2, X, cor=VERDE, ls="--")
linha(ax2, A, Y, B, cor="gray", lw=1.3)
linha(ax2, A2, Y, cor="gray", lw=1.3, ls="--")
linha(ax2, A, A2, cor=VERM, ls=":")
reto(ax2, (0, 0), (1, 0), A)
for p, k, dx, dy in [(A, "A", -4, 13), (B, "B", 0, 13), (A2, "A'", 0, -13), (X, "X", -3, 13), (Y, "Y", 8, -12)]:
    nomeia(ax2, p, k, dx, dy)
ax2.text(6.6, 0.15, "r", fontsize=13, color=AZUL)
ax2.set_title("Exemplo 8: AX + XB = A'B, o menor caminho")
acaba(fig4, (ax1, ax2))

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
plt.show()
