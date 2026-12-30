"""Aula 7 - Círculos: confere os exemplos e as questões e gera as figuras."""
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


def arco_sem(p, q, a):
    """Medida, em graus, do arco pq que não contém a (círculo de centro na origem)."""
    gp, gq, ga = [np.degrees(np.arctan2(k[1], k[0])) for k in (p, q, a)]
    m = (gq - gp) % 360
    return float(360 - m if (ga - gp) % 360 < m else m)


def reta_circulo(d, r):
    return "exterior" if d > r else "tangente" if d == r else "secante"


def dois_circulos(d, R, r):
    if d > R + r:
        return "exteriores"
    if d == R + r:
        return "tangentes exteriormente"
    if d > R - r:
        return "secantes"
    return "tangentes interiormente" if d == R - r else "um interior ao outro"


x = sp.symbols("x")
print("--- Resultados, testados em 2000 figuras sorteadas ---")
sorteio = np.random.default_rng(7)
inscrito = quadri = segmento = interno = externo = tangentes = True
for _ in range(2000):
    t = np.sort(sorteio.uniform(0, 360, 4))
    if min(np.diff(np.append(t, t[0] + 360))) < 3:
        continue  # descarta pontos quase coincidentes
    A, B, C, D = [polar(1, g) for g in t]  # nesta ordem, no círculo de raio 1
    inscrito &= np.isclose(ang(B, A, C), arco_sem(B, C, A) / 2)
    quadri &= np.isclose(ang(B, A, D) + ang(B, C, D), 180)
    T = A + np.array([-A[1], A[0]])  # tangente em A, no sentido anti-horário
    segmento &= np.isclose(ang(T, A, B), (t[1] - t[0]) / 2)
    k = np.linalg.solve(np.column_stack([C - A, B - D]), B - A)[0]
    E = A + k * (C - A)  # encontro das cordas AC e BD
    interno &= np.isclose(ang(A, E, B), ((t[1] - t[0]) + (t[3] - t[2])) / 2)
    m = np.column_stack([B - A, C - D])
    if abs(np.linalg.det(m)) > 0.05:
        P = A + np.linalg.solve(m, D - A)[0] * (B - A)  # encontro das retas AB e DC
        externo &= np.isclose(ang(A, P, D), abs((360 - t[3] + t[0]) - (t[2] - t[1])) / 2)
    h, r = sorteio.uniform(1.1, 6), 1
    c = np.degrees(np.arccos(r / h))
    U, V, P = polar(r, c), polar(r, -c), np.array([h, 0])
    tangentes &= np.isclose(ang((0, 0), U, P), 90) and np.isclose(dist(P, U), dist(P, V))
confere("Teorema 1 e Proposição 3", bool(tangentes), True)
confere("Teorema 2", bool(inscrito), True)
confere("Corolário 1, item 3", bool(quadri), True)
confere("Teorema 3", bool(segmento), True)
confere("Proposição 5(a)", bool(interno), True)
confere("Proposição 5(b)", bool(externo), True)

print("\n--- Exemplos ---")
confere("1", [reta_circulo(d, 5) for d in (3, 5, 7)], ["secante", "tangente", "exterior"])
ordem = ["exteriores", "tangentes exteriormente", "secantes", "tangentes interiormente", "um interior ao outro"]
confere("2", [dois_circulos(d, 7, 3) for d in (12, 10, 6, 4, 2)], ordem)
confere("3", ang((8, 0), (0, 0), polar(8, 60)), 60.0)
confere("3. corda", dist((8, 0), polar(8, 60)), 8.0)
confere("4", (180 - 40, 360 - 140, (180 - 40) // 2), (140, 220, 70))
A, B = polar(1, 0), polar(1, 110)
confere("5. C no arco maior", ang(A, polar(1, 230), B), 55.0)
confere("5. C no arco menor", ang(A, polar(1, 50), B), 125.0)
v = sp.solve(3 * x + 10 + 2 * x + 20 - 180, x)[0]
confere("6", (3 * v + 10, 2 * v + 20), (100, 80))
confere("7", (sp.Rational(70 + 40, 2), sp.Rational(120 - 50, 2)), (55, 35))
confere("9", 7 + 8 - 9, 6)

print("\n--- Questões ---")
confere("2", [dois_circulos(d, 9, 4) for d in (15, 13, 8, 5, 3)], ordem)
v = sp.solve(3 * x + 20 - 2 * (x + 25), x)[0]
confere("3", (3 * v + 20, v + 25), (110, 55))
confere("4", (180 - 75, 180 - 100), (105, 80))
confere("6", (90 - 35, 2 * 35, 2 * 55), (55, 70, 110))
confere("7", 2 * 80 - 100, 60)
a, b, c = sp.symbols("a b c")
s = sp.solve([a + b - 10, b + c - 12, c + a - 8], [a, b, c])
confere("8", (s[a], s[b], s[c]), (3, 7, 5))
O1, O2, R, r = np.array([0, 3.0]), np.array([2 * 6 ** 0.5, 2.0]), 3.0, 2.0  # tangentes ao eixo x
confere("11. d = R + r", dist(O1, O2), R + r)
T11 = O1 + (O2 - O1) * R / (R + r)
confere("11. ângulo reto", ang((0, 0), T11, (O2[0], 0)), 90.0)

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


def circulo(ax, c, r, cor=AZUL, **kw):
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(c[0] + r * np.cos(t), c[1] + r * np.sin(t), **{"color": cor, "lw": 2, **kw})


def trecho(ax, r, g1, g2, cor):
    """Destaca o arco de g1 a g2 graus do círculo de centro na origem."""
    t = np.radians(np.linspace(g1, g2, 150))
    ax.plot(r * np.cos(t), r * np.sin(t), color=cor, lw=6, alpha=0.6, solid_capstyle="butt", zorder=3)


# Figura 1: reta e círculo; tangentes por um ponto
fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
O = np.zeros(2)
circulo(ax1, O, 2)
for h, nome, cor in [(2.7, "exterior: d > r", "gray"), (2, "tangente: d = r", VERM), (0.9, "secante: d < r", VERDE)]:
    linha(ax1, (-2.6, h), (2.6, h), cor=cor)
    ax1.text(2.75, h, nome, va="center", fontsize=11, color=cor)
linha(ax1, O, (0, 2), cor="black", lw=1.4)
reto(ax1, (0, 2), (1, 2), O, 0.22)
nomeia(ax1, O, "O", -12, -8)
nomeia(ax1, (0, 2), "A", -10, 10)
ax1.set_title("Reta e círculo")
c = np.degrees(np.arccos(2 / 4.6))
A, B, P = polar(2, 180 - c), polar(2, 180 + c), np.array([-4.6, 0])
circulo(ax2, O, 2)
linha(ax2, P + 1.25 * (A - P), P, P + 1.25 * (B - P), cor=VERM)
linha(ax2, A, O, B, cor=VERDE)
linha(ax2, P, O, cor="gray", ls="--")
reto(ax2, A, P, O, 0.25)
reto(ax2, B, P, O, 0.25)
marca(ax2, P, A, 2)
marca(ax2, P, B, 2)
arco(ax2, A, P, O, 0.9, LARANJA)
arco(ax2, B, P, O, 1.0, LARANJA)
for p, k, dx, dy in [(A, "A", 2, 14), (B, "B", 2, -14), (P, "P", -12, 0), (O, "O", 12, 0)]:
    nomeia(ax2, p, k, dx, dy)
ax2.set_title("Tangentes por P: PA = PB")
acaba(fig1, (ax1, ax2))

# Figura 2: dois círculos
fig2, eixos = plt.subplots(1, 5, figsize=(15, 3.4))
for ax, d, cond in zip(eixos, (4, 3, 2.2, 1, 0.45), ("d > R + r", "d = R + r", "R - r < d < R + r", "d = R - r", "d < R - r")):
    circulo(ax, (0, 0), 2)
    circulo(ax, (d, 0), 1, VERM)
    linha(ax, (0, 0), (d, 0), cor="black", lw=1.2, marker="o", ms=4)
    ax.set_title(dois_circulos(d, 2, 1) + "\n" + cond, fontsize=11)
acaba(fig2, eixos)

# Figura 3: os três casos do ângulo inscrito
fig3, eixos = plt.subplots(1, 3, figsize=(14, 5))
A, D = polar(2, 180), polar(2, 0)
for ax, gb, gc, nome in zip(eixos, (65, 70, 95), (0, -50, 35), ("Caso 1: O em um lado", "Caso 2: O no interior", "Caso 3: O no exterior")):
    B, C = polar(2, gb), polar(2, gc)
    trecho(ax, 2, gc, gb, LARANJA)
    circulo(ax, O, 2)
    linha(ax, B, A, C, cor=VERM)
    linha(ax, B, O, C, cor=VERDE)
    if gc:
        linha(ax, A, D, cor="gray", ls="--")
        nomeia(ax, D, "D", 12, 0)
    arco(ax, B, A, C, 0.6, VERM)
    arco(ax, B, O, C, 0.4, VERDE)
    confere("figura 3: " + nome, bool(np.isclose(ang(B, A, C), ang(B, O, C) / 2)), True)
    nomeia(ax, A, "A", -12, 0)
    nomeia(ax, B, "B", 2, 13)
    nomeia(ax, C, "C = D" if gc == 0 else "C", 20 if gc == 0 else 11, 0 if gc == 0 else 9 * np.sign(gc))
    nomeia(ax, O, "O", -3, -13)
    ax.set_title(nome)
acaba(fig3, eixos)

# Figura 4: segmento, vértice interno e vértice externo
fig4, eixos = plt.subplots(1, 3, figsize=(15, 5.2))
A, B, T = polar(2, 180), polar(2, 60), np.array([-2, 2.6])
ax = eixos[0]
trecho(ax, 2, 60, 180, LARANJA)
circulo(ax, O, 2)
linha(ax, (-2, -2.3), T, cor=VERM)
linha(ax, A, B, cor=VERM)
linha(ax, A, O, B, cor=VERDE, ls="--")
arco(ax, T, A, B, 0.6, VERM)
for p, k, dx, dy in [(A, "A", -12, 0), (B, "B", 8, 12), (T, "T", -12, 0), (O, "O", 8, -11)]:
    nomeia(ax, p, k, dx, dy)
ax.set_title("Segmento: metade do arco AB")
ax = eixos[1]
A, C, B, D = polar(2, 105), polar(2, 200), polar(2, -65), polar(2, 15)
trecho(ax, 2, 105, 200, LARANJA)
trecho(ax, 2, -65, 15, LARANJA)
circulo(ax, O, 2)
linha(ax, A, B, cor=VERM)
linha(ax, C, D, cor=VERM)
linha(ax, B, C, cor="gray", ls="--")
E = A + np.linalg.solve(np.column_stack([B - A, C - D]), C - A)[0] * (B - A)
arco(ax, A, E, C, 0.45, VERDE)
for p, k, dx, dy in [(A, "A", -3, 13), (B, "B", 6, -13), (C, "C", -12, -3), (D, "D", 12, 4), (E, "E", 12, 10)]:
    nomeia(ax, p, k, dx, dy)
ax.set_title("Vértice interno: metade da soma")
ax = eixos[2]
A, C, B, D = polar(2, 155), polar(2, 200), polar(2, 60), polar(2, -70)
trecho(ax, 2, 155, 200, LARANJA)
trecho(ax, 2, -70, 60, LARANJA)
circulo(ax, O, 2)
P = A + np.linalg.solve(np.column_stack([B - A, C - D]), C - A)[0] * (B - A)
linha(ax, P, B, cor=VERM)
linha(ax, P, D, cor=VERM)
linha(ax, A, D, cor="gray", ls="--")
arco(ax, B, P, D, 0.7, VERDE)
confere("figura 4", ang(B, P, D), (130 - 45) / 2)
for p, k, dx, dy in [(A, "A", -4, 14), (B, "B", 6, 12), (C, "C", -4, -14), (D, "D", 4, -14), (P, "P", -12, 0)]:
    nomeia(ax, p, k, dx, dy)
ax.set_title("Vértice externo: metade da diferença")
acaba(fig4, eixos)

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
plt.show()
