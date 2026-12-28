"""Aula 2 - Congruência de segmentos e ângulos: confere os exemplos e as questões e gera as figuras."""
from fractions import Fraction
from math import gcd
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


def seg(g, m=0, s=0):
    """Converte graus, minutos e segundos em segundos de grau."""
    return 3600 * g + 60 * m + s


def gms(total):
    """Converte segundos de grau em (graus, minutos, segundos)."""
    return total // 3600, total % 3600 // 60, total % 60


def relogio(h, m):
    """Menor ângulo, em graus, entre os ponteiros às h horas e m minutos."""
    d = abs(Fraction(30 * (h % 12)) + Fraction(m, 2) - 6 * m)
    return min(d, 360 - d)


x = sp.symbols("x")
F = Fraction

print("--- Exemplos ---")
confere("1", sp.solve(x + 3 * x - 20, x)[0], 5)
confere("2. valores de AC", sorted({abs(7 + s * 3) for s in (1, -1)}) == [4, 10], True)
confere("3", F(3, 4) * 4, 3)
confere("4. maior submúltiplo comum, em dm", gcd(9, 24), 3)
a, b, c = 0, 6, 16
confere("5", F(b + c, 2) - F(a + b, 2), 8)
confere("6", sp.solve(x + 2 * x + 8 - 74, x)[0], 22)
confere("7", sp.solve(180 - x - 2 * (90 - x) - 20, x)[0], 20)
confere("8", gms(seg(90) - seg(37, 25, 40)) == (52, 34, 20), True)
confere("9", relogio(2, 20), 50)

print("\n--- Questões ---")
confere("3", sp.solve(2 * x + 4 - 24, x)[0], 10)
confere("4. BC", sp.solve(2 * x + x + x + 3 - 35, x)[0], 8)
confere("5. as medidas são inversas", F(3, 7) * F(7, 3), 1)
for c, ac, d in [(13, 13, F(13, 2)), (5, 5, F(5, 2))]:
    # A em 0, B em 9 e C em c
    confere(f"6. AC = {ac}: BC", abs(c - 9), 4)
    confere(f"6. AC = {ac}: distância entre os pontos médios", abs(F(9 + c, 2) - F(9, 2)), d)
confere("7", sp.solve(180 - x - 4 * (90 - x), x)[0], 60)
confere("8", sp.solve(2 * x + 7 * x - 180, x)[0], 20)
confere("9", relogio(4, 10), 65)
confere("10. complemento", gms(seg(90) - seg(41, 37, 12)) == (48, 22, 48), True)
confere("10. suplemento", gms(seg(180) - seg(41, 37, 12)) == (138, 22, 48), True)

AZUL, VERM, VERDE = "tab:blue", "tab:red", "tab:green"


def ponto(ax, p, nome, dx=0, dy=9):
    ax.plot(*p, "o", color="black", ms=5, zorder=4)
    ax.annotate(nome, p, textcoords="offset points", xytext=(dx, dy), ha="center", fontsize=12)


def semirreta(ax, o, ang, comp, cor="black"):
    """Desenha uma semirreta de origem o, com o ângulo dado em graus."""
    fim = (o[0] + comp * np.cos(np.radians(ang)), o[1] + comp * np.sin(np.radians(ang)))
    ax.annotate("", fim, o, arrowprops=dict(arrowstyle="-|>", lw=1.8, color=cor, mutation_scale=16, shrinkA=0, shrinkB=0))


def arco(ax, o, r, a1, a2, cor, **kw):
    t = np.radians(np.linspace(a1, a2, 80))
    ax.plot(o[0] + r * np.cos(t), o[1] + r * np.sin(t), color=cor, **kw)


# Figura 1: soma e múltiplo de segmentos
fig1, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 5))
for p, q, y, cor in [(0, 3, 1, AZUL), (4.5, 6.5, 1, VERM), (0, 3, 0, AZUL), (3, 5, 0, VERM)]:
    ax1.plot([p, q], [y, y], color=cor, lw=3)
semirreta(ax1, (5, 0), 0, 2.6, "gray")
for px, y, nome in [(0, 1, "A"), (3, 1, "B"), (4.5, 1, "C"), (6.5, 1, "D"), (0, 0, "E"), (3, 0, "G"), (5, 0, "H")]:
    ponto(ax1, (px, y), nome)
ax1.set(xlim=(-0.4, 8.2), ylim=(-0.4, 1.6), title="Soma: EG ≡ AB e GH ≡ CD, então EH = AB + CD")
ax2.plot([0, 1.8], [1, 1], color=AZUL, lw=3)
ax2.plot([0, 7.2], [0, 0], color=AZUL, lw=3)
for px, nome in [(0, "A"), (1.8, "B")]:
    ponto(ax2, (px, 1), nome)
for k in range(5):
    ponto(ax2, (1.8 * k, 0), {0: "C", 4: "D"}.get(k, ""))
for m, y in [(0.9, 1)] + [(0.9 + 1.8 * k, 0) for k in range(4)]:
    ax2.plot([m, m], [y - 0.09, y + 0.09], color="black", lw=1.5)
ax2.set(xlim=(-0.4, 8.2), ylim=(-0.4, 1.6), title="Múltiplo: CD ≡ 4 AB")
for ax in (ax1, ax2):
    ax.axis("off")
fig1.tight_layout()

# Figura 2: suplementares adjacentes; ângulos agudo, reto e obtuso
fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
semirreta(ax1, (0, 0), 0, 3)
semirreta(ax1, (0, 0), 180, 3)
semirreta(ax1, (0, 0), 50, 3)
arco(ax1, (0, 0), 0.8, 0, 50, AZUL, lw=2.5)
arco(ax1, (0, 0), 0.6, 50, 180, VERM, lw=2.5)
ax1.text(1.0, 0.38, "x", color=AZUL, fontsize=14)
ax1.text(-0.6, 0.68, "y", color=VERM, fontsize=14)
ponto(ax1, (0, 0), "A", 0, -18)
ponto(ax1, (2.2, 0), "C", 0, -18)
ponto(ax1, (-2.2, 0), "D", 0, -18)
ponto(ax1, (2 * np.cos(np.radians(50)), 2 * np.sin(np.radians(50))), "B", -11, 3)
ax1.set(xlim=(-3.3, 3.3), ylim=(-0.7, 2.7), title="Suplementares adjacentes: x + y = 180°")
for k, (g, nome, cor) in enumerate([(40, "agudo", VERDE), (90, "reto", AZUL), (130, "obtuso", VERM)]):
    o = (3.2 * k, 0)
    semirreta(ax2, o, 0, 1.8)
    semirreta(ax2, o, g, 1.8)
    if g == 90:
        ax2.plot([o[0] + 0.3, o[0] + 0.3, o[0]], [0, 0.3, 0.3], color=cor, lw=2)
    else:
        arco(ax2, o, 0.45, 0, g, cor, lw=2.5)
    ax2.text(o[0] + 0.7, -0.5, f"{nome}: {g}°", ha="center", fontsize=12, color=cor)
ax2.set(xlim=(-0.6, 8.6), ylim=(-0.9, 2.7), title="Classificação pela medida")
for ax in (ax1, ax2):
    ax.set_aspect("equal")
    ax.axis("off")

# Figura 3: transporte de um ângulo de 48 graus
fig3, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4))
ang, base, raio = 48, 15, 2
corda = 2 * raio * np.sin(np.radians(ang / 2))
for ax, inicio, nomes in [(ax1, 0, "AEF"), (ax2, base, "PGH")]:
    p1 = raio * np.array([np.cos(np.radians(inicio)), np.sin(np.radians(inicio))])
    p2 = raio * np.array([np.cos(np.radians(inicio + ang)), np.sin(np.radians(inicio + ang))])
    semirreta(ax, (0, 0), inicio, 3.4)
    semirreta(ax, (0, 0), inicio + ang, 3.4, "black" if ax is ax1 else VERDE)
    arco(ax, (0, 0), raio, inicio - 12, inicio + ang + 14, AZUL, lw=1.8)
    dire = np.degrees(np.arctan2(*(p2 - p1)[::-1]))
    arco(ax, p1, corda, dire - 14, dire + 14, VERM, lw=1.8)
    ax.plot(*zip(p1, p2), "--", color=VERM, lw=1.2)
    ponto(ax, (0, 0), nomes[0], -10, -14)
    ponto(ax, p1, nomes[1], 12, -15)
    ponto(ax, p2, nomes[2], -20, -4)
    ax.set(xlim=(-0.6, 3.7), ylim=(-0.7, 3.4))
    ax.set_aspect("equal")
    ax.axis("off")
    confere(f"construção: distância {nomes[1]}{nomes[2]}", float(np.hypot(*(p2 - p1))), float(corda))
ax1.set_title("Ângulo dado")
ax2.set_title("Cópia: mesmo raio (azul) e GH = EF (vermelho)")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
plt.show()
