"""Aula 3 - Triângulos: classificação e congruência: confere os exemplos e as questões e gera as figuras."""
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


def lados(A, B, C):
    """Medidas de AB, BC e AC."""
    return np.array([np.hypot(*np.subtract(p, q)) for p, q in [(A, B), (B, C), (A, C)]])


def angulos(A, B, C):
    """Medidas, em graus, dos ângulos de vértices A, B e C."""
    def ang(p, q, r):
        u, v = np.subtract(q, p), np.subtract(r, p)
        return np.degrees(np.arccos(np.dot(u, v) / (np.hypot(*u) * np.hypot(*v))))
    return np.array([ang(A, B, C), ang(B, A, C), ang(C, A, B)])


def congruentes(T1, T2):
    """T1 e T2 são congruentes na ordem em que os vértices foram escritos?"""
    return bool(np.allclose(lados(*T1), lados(*T2)) and np.allclose(angulos(*T1), angulos(*T2)))


def classifica(A, B, C):
    iguais = sum(np.isclose(p, q) for p, q in combinations(lados(A, B, C), 2))
    maior = angulos(A, B, C).max()
    return ({0: "escaleno", 1: "isósceles", 3: "equilátero"}[int(iguais)],
            "retângulo" if np.isclose(maior, 90) else "obtusângulo" if maior > 90 else "acutângulo")


x, y = sp.symbols("x y")
print("--- Exemplos ---")
confere("3. x", sp.solve(2 * x + 1 - 11, x)[0], 5)
confere("3. BC", 3 * sp.solve(3 * y - 2 - y - 8, y)[0] - 2, 13)
confere("4", sp.solve(2 * (3 * x - 2) + x + 4 - 28, x)[0], 4)
O, A, B = (1, 2), (4, 3), (2, 6)
C, D = tuple(2 * o - a for o, a in zip(O, A)), tuple(2 * o - b for o, b in zip(O, B))
confere("5. AOB e COD", congruentes((A, O, B), (C, O, D)), True)
rio = {"A": (0, 36), "B": (0, 0), "C": (20, 0), "D": (40, 0), "E": (40, -36)}
confere("6. ABC e EDC", congruentes([rio[k] for k in "ABC"], [rio[k] for k in "EDC"]), True)
A, B, C, D, E = (3, 5), (0, 0), (6, 0), (1, 0), (5, 0)
confere("7. ABD e ACE", congruentes((A, B, D), (A, C, E)), True)

print("\n--- LLA não basta ---")
A, B, C1, C2 = (0, 0), (4, 3), (3, 0), (5, 0)
confere("mesmos AB, BC e ângulo A", bool(np.allclose(lados(A, B, C1)[:2], lados(A, B, C2)[:2])
        and np.isclose(angulos(A, B, C1)[0], angulos(A, B, C2)[0])), True)
confere("mas não congruentes", not congruentes((A, B, C1), (A, B, C2)), True)

print("\n--- Questões ---")
confere("3. AB", 2 * sp.solve(2 * x + 3 - x - 10, x)[0] + 3, 17)
confere("3. ângulo C", 5 * sp.solve(5 * y - 3 * y - 28, y)[0], 70)
confere("4", 4 * sp.solve(4 * x - 10 - 2 * x - 30, x)[0] - 10, 70)
confere("6. base", sp.solve(x + 2 * x + 2 * x - 40, x)[0], 8)
E = (2, 3)
confere("9. EBA e ECD", congruentes((E, (0, 0), (-2, 0)), (E, (4, 0), (6, 0))), True)
V = [np.array(p) for p in [(0, 0), (6, 0), (3, 3 * np.sqrt(3))]]
D, E, F = [V[i] + (V[(i + 1) % 3] - V[i]) * 0.3 for i in range(3)]
confere("10. DEF equilátero", classifica(D, E, F)[0] == "equilátero", True)
A, B, C, D = (1, 3), (0, 0), (6, 0), (5, 3)
confere("11. ABC e DCB", congruentes((A, B, C), (D, C, B)), True)

AZUL, VERM, VERDE = "tab:blue", "tab:red", "tab:green"


def triangulo(ax, T, cor=AZUL, alfa=0.2, **kw):
    ax.fill(*zip(*T), color=cor, alpha=alfa)
    ax.plot(*zip(*T, T[0]), color=cor, lw=2, **kw)


def marca(ax, p, q, n, cor="black"):
    """n tracinhos no meio do segmento pq."""
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.hypot(*(q - p))
    for k in range(n):
        c = (p + q) / 2 + u * 0.14 * (k - (n - 1) / 2)
        v = np.array([-u[1], u[0]]) * 0.15
        ax.plot(*zip(c - v, c + v), color=cor, lw=1.8)


def nomeia(ax, p, nome, dx, dy, cor="black"):
    ax.plot(*p, "o", color=cor, ms=5, zorder=4)
    ax.annotate(nome, p, textcoords="offset points", xytext=(dx, dy), ha="center", va="center", fontsize=12, color=cor)


# Figura 1: classificação
fig1, eixos = plt.subplots(2, 3, figsize=(11, 6))
r3 = np.sqrt(3)
exemplos = [((0, 0), (3, 0), (1.5, 1.5 * r3)), ((0, 0), (2.4, 0), (1.2, 2.9)), ((0, 0), (3.6, 0), (1.3, 2.6)),
            ((0, 0), (2.6, 0), (0, 2.6)), ((0, 0), (4, 0), (2, 1.1)), ((0, 0), (2.2, 0), (3.7, 1.9))]
for ax, T, cor in zip(eixos.flat, exemplos, [AZUL, AZUL, AZUL, VERDE, VERM, VERM]):
    triangulo(ax, T, cor)
    ax.set_title(" e ".join(classifica(*T)), fontsize=12)
    for p, q in combinations(T, 2):
        m = np.hypot(*np.subtract(p, q))
        if sum(np.isclose(m, lados(*T))) > 1:
            marca(ax, p, q, 1)
    ax.set(xlim=(-0.4, 4.3), ylim=(-0.3, 3.1))
    ax.set_aspect("equal")
    ax.axis("off")
fig1.tight_layout()

# Figura 2: demonstração do LLL e contraexemplo para LLA
fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
A, B, C, G = (0, 0), (1.6, 2.4), (5, 0), (1.6, -2.4)
confere("figura 2: ABC e AGC", congruentes((A, B, C), (A, G, C)), True)
triangulo(ax1, (A, B, C))
triangulo(ax1, (A, G, C), VERDE)
ax1.plot(*zip(B, G), "--", color=VERM, lw=1.8)
for p, q, n in [(A, B, 1), (A, G, 1), (B, C, 2), (G, C, 2)]:
    marca(ax1, p, q, n)
for p, nome, dx, dy in [(A, "A", -13, 0), (B, "B", 0, 13), (C, "C", 13, 0), (G, "G", 0, -13), ((1.6, 0), "X", 11, 11)]:
    nomeia(ax1, p, nome, dx, dy)
ax1.set(xlim=(-0.7, 5.7), ylim=(-3, 3), title="LLL: ABG e CBG são isósceles de base BG")
A, B, C1, C2 = (0, 0), (4, 3), (3, 0), (5, 0)
triangulo(ax2, (A, B, C2), VERM, 0.12)
triangulo(ax2, (A, B, C1), AZUL, 0.25)
marca(ax2, B, C1, 2)
marca(ax2, B, C2, 2)
for p, nome, dx, dy in [(A, "A", -13, 0), (B, "B", 0, 13), (C1, "C", 0, -13), (C2, "C'", 3, -13)]:
    nomeia(ax2, p, nome, dx, dy)
ax2.set(xlim=(-0.7, 5.7), ylim=(-1.4, 4.1), title="LLA não basta: ABC e ABC' não são congruentes")
for ax in (ax1, ax2):
    ax.set_aspect("equal")
    ax.axis("off")

# Figura 3: largura do rio
fig3, ax = plt.subplots(figsize=(7.5, 7))
ax.fill_between([-8, 50], 1.5, 34.5, color=AZUL, alpha=0.13)
ax.text(33, 22, "rio", fontsize=14, color=AZUL, style="italic")
triangulo(ax, [rio[k] for k in "ABC"], VERDE)
triangulo(ax, [rio[k] for k in "EDC"], VERDE)
for (px, py), sx, sy in [(rio["B"], 1, 1), (rio["D"], -1, -1)]:
    ax.plot([px + 2.2 * sx, px + 2.2 * sx, px], [py, py + 2.2 * sy, py + 2.2 * sy], color="black", lw=1.5)
for k, dx, dy in [("A", 0, 13), ("B", -12, -8), ("C", 0, 14), ("D", 12, 8), ("E", 0, -13)]:
    nomeia(ax, rio[k], k, dx, dy)
ax.text(9, -3.2, "20 m", ha="center", fontsize=11)
ax.text(31, 3.2, "20 m", ha="center", fontsize=11)
ax.text(41.2, -18, "36 m", fontsize=11)
ax.text(-1.2, 18, "?", ha="right", fontsize=15, color=VERM)
ax.set(xlim=(-8, 50), ylim=(-42, 42), title="ABC ≡ EDC por ALA, logo AB = DE")
ax.set_aspect("equal")
ax.axis("off")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
plt.show()
