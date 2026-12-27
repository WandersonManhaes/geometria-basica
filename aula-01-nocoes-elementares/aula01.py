"""Aula 1 - Noções elementares: confere os exemplos e as questões e gera as figuras."""
from fractions import Fraction
from itertools import combinations
from math import comb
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


def lado(reta, p):
    """Sinal de ax + by + c no ponto p: 1 e -1 indicam os semiplanos, 0 indica a própria reta."""
    a, b, c = reta
    v = a * p[0] + b * p[1] + c
    return (v > 0) - (v < 0)

def reta_por(p, q):
    """Coeficientes (a, b, c) da reta ax + by + c = 0 que passa por p e q."""
    a, b = q[1] - p[1], p[0] - q[0]
    return a, b, -(a * p[0] + b * p[1])

def colineares(p, q, r):
    return lado(reta_por(p, q), r) == 0

def entre(p, x, q):
    """x está entre p e q? (pontos distintos e colineares)"""
    return colineares(p, q, x) and x not in (p, q) and min(p, q) < x < max(p, q)

def no_interior(b, a, c, p):
    """p está no interior do ângulo de vértice a e lados ab e ac?"""
    r, s = reta_por(a, b), reta_por(a, c)
    return lado(r, p) == lado(r, c) and lado(s, p) == lado(s, b)

def conta_retas(pontos):
    """Quantas retas distintas os pontos determinam."""
    return len({frozenset(x for x in pontos if colineares(p, q, x)) for p, q in combinations(pontos, 2)})

def regioes(n):
    return 1 + sum(range(1, n + 1))

print("--- Exemplos ---")
confere("1. quatro colineares", conta_retas([(0, 0), (1, 0), (2, 0), (3, 0)]), 1)
confere("1. três colineares", conta_retas([(0, 0), (1, 0), (2, 0), (0, 1)]), 4)
confere("1. posição geral", conta_retas([(0, 0), (1, 0), (0, 1), (2, 3)]), 6)
confere("2", len(list(combinations("ABCD", 2))), 6)
confere("4. (4, 0) está nas duas retas", colineares((0, 0), (2, 0), (4, 0)) and colineares((4, 1), (4, 3), (4, 0)), True)
confere("5. colineares", colineares((1, 2), (3, 6), (-1, -2)), True)
confere("5. A entre C e B", entre((-1, -2), (1, 2), (3, 6)), True)
r = (2, -1, 1)
confere("6. lados de P, Q e R", [lado(r, p) for p in [(0, 0), (1, 5), (3, 2)]] == [1, -1, 1], True)

confere("6. interseção", lado(r, (Fraction(1, 3), Fraction(5, 3))), 0)
A, B, C = (0, 0), (4, 0), (1, 3)
confere("7. D no interior", no_interior(B, A, C, (2, 1)), True)
confere("7. E fora do interior", not no_interior(B, A, C, (-1, 2)), True)
confere("8", regioes(4), 11)

print("\n--- Questões ---")
confere("2. segmentos", comb(5, 2), 10)
confere("5", conta_retas([(0, 0), (1, 0), (2, 0), (0, 1), (3, 5)]), 8)
r = (1, 2, -4)
pontos = {"A": (0, 0), "B": (6, 1), "C": (2, 3), "D": (1, 1)}
cortam = [p + q for p, q in combinations(pontos, 2) if lado(r, pontos[p]) != lado(r, pontos[q])]
print("6. segmentos que cortam r:", cortam)
confere("6", cortam == ["AB", "AC", "BD", "CD"], True)
confere("6. interseção de AC com r", lado(r, (1, Fraction(3, 2))) == 0 and entre((0, 0), (1, Fraction(3, 2)), (2, 3)), True)
A, B, C = (1, 1), (5, 1), (1, 4)
confere("7. P, Q e R", [no_interior(B, A, C, p) for p in [(3, 2), (0, 3), (3, 1)]] == [True, False, False], True)
confere("8. pontos", comb(6, 2), 15)
confere("8. regiões", regioes(6), 22)

# Figura 1: ilusões de óptica (os segmentos comparados têm a mesma medida)
fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 3.6))
for y, s in [(1, 1), (0, -1)]:
    ax1.plot([0, 4], [y, y], color="black", lw=2)
    for x, d in [(0, 1), (4, -1)]:
        for k in (0.28, -0.28):
            ax1.plot([x, x + s * d * 0.45], [y, y + k], color="black", lw=2)
ax1.set(xlim=(-0.8, 4.8), ylim=(-0.7, 1.7))
ax2.plot([0, 4], [0, 0], color="black", lw=3)
ax2.plot([2, 2], [0, 4], color="black", lw=3)
ax2.set(xlim=(-0.8, 4.8), ylim=(-0.4, 4.3))
for ax in (ax1, ax2):
    ax.set_aspect("equal")
    ax.axis("off")

# Figura 2: reta, semirreta e segmento
fig2, ax = plt.subplots(figsize=(9, 3.6))
seta = dict(arrowstyle="-|>", color="tab:blue", lw=2, mutation_scale=18, shrinkA=0, shrinkB=0)
for y, ini, fim, nome in [(2, 0, 8, "reta AB"), (1, 2, 8, "semirreta AB (origem A)"), (0, 2, 5, "segmento AB")]:
    ax.plot([ini, fim], [y, y], color="tab:blue", lw=2)
    if fim == 8:
        ax.annotate("", (8.2, y), (7.5, y), arrowprops=seta)
    if ini == 0:
        ax.annotate("", (-0.2, y), (0.5, y), arrowprops=seta)
    for x, letra in [(2, "A"), (5, "B")]:
        ax.plot(x, y, "o", color="black", zorder=3)
        ax.text(x, y + 0.17, letra, ha="center", fontsize=12)
    ax.text(8.6, y, nome, va="center", fontsize=12)
ax.set(xlim=(-0.5, 12.5), ylim=(-0.4, 2.6))
ax.axis("off")

# Figura 3: semiplanos e interior de um ângulo
fig3, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.6))
xs = np.array([-1, 6])
ys = 0.4 * xs + 1
ax1.fill_between(xs, ys, 5, color="tab:blue", alpha=0.18)
ax1.fill_between(xs, ys, -1, color="tab:orange", alpha=0.18)
ax1.plot(xs, ys, color="black", lw=2)
P, Q, R = (0.6, 3), (3.4, 4), (4, 0.6)
ax1.plot(*zip(P, Q), color="tab:blue", lw=2)
ax1.plot(*zip(Q, R), color="tab:red", ls="--", lw=2)
for p, letra in [(P, "A"), (Q, "B"), (R, "C")]:
    ax1.plot(*p, "o", color="black")
    ax1.annotate(letra, p, textcoords="offset points", xytext=(7, 7), fontsize=12)
ax1.text(5.5, 3.4, "r", fontsize=13)
ax1.set(xlim=(-1, 6), ylim=(-1, 5), title="AB não corta r; BC corta r")
A, B, C = np.array([0, 0]), np.array([4, 0]), np.array([1, 3])
ax2.fill([0, 6, 6, 5 / 3], [0, 0, 5, 5], color="tab:green", alpha=0.25)
for V in (B, C):
    fim = V * (5.6 / V[0] if V[0] == 4 else 4.6 / V[1])
    ax2.annotate("", fim, A, arrowprops=dict(arrowstyle="-|>", lw=2, mutation_scale=18, shrinkA=0, shrinkB=0))
for p, letra, cor in [(A, "A", "black"), (B, "B", "black"), (C, "C", "black"), ((2, 1), "D", "tab:green"), ((-1, 2), "E", "tab:red")]:
    ax2.plot(*p, "o", color=cor)
    ax2.annotate(letra, p, textcoords="offset points", xytext=(-14, 6), fontsize=12)
ax2.set(xlim=(-2, 6), ylim=(-1, 5), title="Exemplo 7: D está no interior do ângulo; E não está")
for ax in (ax1, ax2):
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
plt.show()
