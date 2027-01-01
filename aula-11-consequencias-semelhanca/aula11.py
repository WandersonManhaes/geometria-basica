"""Aula 11 - Consequências da semelhança de triângulos: confere os exemplos e as questões e gera as figuras."""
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


def pe(p, a, b):
    """Pé da perpendicular baixada de p à reta ab."""
    a, u = np.array(a, float), np.subtract(b, a)
    return a + (np.subtract(p, a) @ u) / (u @ u) * u


def gira(u):
    return np.array([-u[1], u[0]], float)


def ang(p, v, q):
    """Medida do ângulo pvq, em graus."""
    a, b = np.subtract(p, v), np.subtract(q, v)
    return float(np.degrees(np.arctan2(abs(a[0] * b[1] - a[1] * b[0]), a @ b)))


def circuncentro(A, B, C):
    return corta(medio(A, B), gira(np.subtract(B, A)), medio(B, C), gira(np.subtract(C, B)))


def triangulo(a, b, c):
    """Vértices de um triângulo com lados a, b e c."""
    x = (b * b + c * c - a * a) / (2 * c)
    return np.zeros(2), np.array([c, 0.0]), np.array([x, (b * b - x * x) ** 0.5])


def bissetriz(A, B, C):
    """Ponto em que a bissetriz interna de A corta o lado BC."""
    u = lambda q: np.subtract(q, A) / dist(A, q)
    return corta(A, u(B) + u(C), B, np.subtract(C, B))


print("--- Teoremas, testados em triângulos sorteados ---")
sorteio = np.random.default_rng(11)
nomes = ("Teorema 1", "Teorema 2", "Teorema 3", "Teorema 5", "Teorema 6", "Questão 10", "Questão 11")
ok = dict.fromkeys(nomes, True)
for _ in range(500):
    b, c = sorteio.uniform(1, 9, 2)
    A, B, C = np.zeros(2), np.array([c, 0.0]), np.array([0.0, b])
    D = pe(A, B, C)
    a, h, m, n = dist(B, C), dist(A, D), dist(B, D), dist(D, C)
    ok["Teorema 1"] &= np.allclose([b * b, c * c, h * h, a * h], [a * n, a * m, m * n, b * c])
    ok["Teorema 2"] &= np.isclose(a * a, b * b + c * c)
    a = sorteio.uniform(abs(b - c), b + c)
    A, B, C = triangulo(a, b, c)
    ok["Teorema 5"] &= np.allclose([dist(B, C), dist(C, A), dist(A, B)], [a, b, c])
    dif = a * a - b * b - c * c
    if abs(dif) > 1e-3:
        ok["Teorema 3"] &= (dif < 0) == (ang(B, A, C) < 90)
    if min(ang(B, A, C), ang(A, B, C), ang(A, C, B)) < 5 or abs(b - c) < 0.2:
        continue
    D = bissetriz(A, B, C)
    ok["Teorema 6"] &= np.isclose(dist(B, D) * b, dist(D, C) * c)
    ok["Questão 10"] &= np.isclose(b * b + c * c, 2 * dist(A, medio(B, C)) ** 2 + a * a / 2)
    S = corta(A, gira(D - A), B, C - B)
    ok["Questão 11"] &= np.isclose(dist(S, B) * b, dist(S, C) * c)
for nome in nomes:
    confere(nome, bool(ok[nome]), True)
confere("Teorema 4, sem fração até q = 10000", any(sp.integer_nthroot(2 * q * q, 2)[1] for q in range(1, 10001)), False)


def natureza(*lados):
    x, y, z = sorted(lados)
    d = z * z - x * x - y * y
    return "retângulo" if d == 0 else "acutângulo" if d < 0 else "obtusângulo"


R = sp.Rational
raiz = sp.sqrt
x = sp.symbols("x", positive=True)
print("\n--- Exemplos ---")
confere("1", (raiz(36 + 64), R(36, 10), R(64, 10), R(48, 10), R(36, 10) * R(64, 10)), (10, R(18, 5), R(32, 5), R(24, 5), R(24, 5) ** 2))
confere("2", raiz(R(5, 2) ** 2 - R(7, 10) ** 2), R(12, 5))
confere("3", 2 * raiz(169 - 25), 24)
confere("4", [natureza(*t) for t in ((9, 12, 15), (6, 8, 9), (4, 5, 7))], ["retângulo", "acutângulo", "obtusângulo"])
A, B, C = triangulo(10, 10, 10)
confere("5, h", dist(C, pe(C, A, B)), float(5 * raiz(3)))
confere("5, R", dist(circuncentro(A, B, C), A), float(10 * raiz(3) / 3))
confere("6", raiz(3**2 + 4**2 + 12**2), 13)
A, B, C = triangulo(10, 9, 6)
confere("7", dist(B, bissetriz(A, B, C)), 4.0)
confere("8", (raiz(13**2 - 5**2), 2 * raiz(9 * 4)), (12, 12))
confere("9", round(float(30 / (raiz(3) - 1))), 41)

print("\n--- Questões ---")
confere("1(b)", natureza(5, 6, 8), "obtusângulo")
confere("2", (raiz(9 * 16), raiz(25 * 9), raiz(25 * 16)), (12, 15, 20))
confere("3", [natureza(*t) for t in ((7, 24, 25), (5, 7, 9), (8, 9, 11))], ["retângulo", "obtusângulo", "acutângulo"])
confere("4", 4 * raiz(5**2 + 12**2), 52)
confere("5", (8 / raiz(2), 12 / raiz(3)), (4 * raiz(2), 4 * raiz(3)))
A, B, C = triangulo(20, 15, 10)
confere("6", dist(B, bissetriz(A, B, C)), 8.0)
confere("7", raiz(12**2 + (9 - 4) ** 2), 13)
confere("8", 2 * raiz(10**2 - 6**2), 16)
confere("9", sp.solve(x**2 + 16 - (8 - x) ** 2, x), [3])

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


def reto(ax, v, p, q, t=0.24):
    """Marca o ângulo reto pvq."""
    v = np.array(v, float)
    a, b = [np.subtract(k, v) / dist(k, v) * t for k in (p, q)]
    linha(ax, v + a, v + a + b, v + b, cor="black", lw=1.2)


def circulo(ax, c, r, **kw):
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(c[0] + r * np.cos(t), c[1] + r * np.sin(t), **{"color": "gray", "lw": 1.6, **kw})


def letras(ax, itens):
    for p, k, dx, dy in itens:
        nomeia(ax, p, k, dx, dy)


# Figura 1: altura relativa à hipotenusa
fig1, ax = plt.subplots(figsize=(10, 5))
B, C = np.array([0, 0.0]), np.array([10.0, 0])
A = np.array([3.6, 4.8])
D = pe(A, B, C)
ax.fill(*np.array([A, B, D]).T, color=VERM, alpha=0.18)
ax.fill(*np.array([A, D, C]).T, color=VERDE, alpha=0.18)
linha(ax, A, B, C, A)
linha(ax, A, D, cor="black", ls="--")
reto(ax, A, B, C, 0.35)
reto(ax, D, A, C, 0.35)
arco(ax, A, B, C, 0.8, LARANJA)
arco(ax, D, A, C, 0.8, LARANJA)
for r in (0.95, 1.15):
    arco(ax, A, C, B, r, "tab:purple")
    arco(ax, B, A, D, r, "tab:purple")
letras(ax, ((A, "A", 0, 13), (B, "B", -11, -6), (C, "C", 11, -6), (D, "D", 0, -14)))
for p, t in ((medio(A, B) + (-0.35, 0.2), "c"), (medio(A, C) + (0.3, 0.3), "b"), (medio(A, D) + (0.25, -0.5), "h"), (medio(B, D) + (0, -0.35), "m"), (medio(D, C) + (0, -0.35), "n")):
    ax.text(*p, t, fontsize=15, style="italic", ha="center", va="center")
acaba(fig1, (ax,))

# Figura 2: natureza do ângulo
fig2, eixos = plt.subplots(1, 3, figsize=(14, 4.2))
for ax, g, t in zip(eixos, (60, 90, 120), ("agudo: a² < b² + c²", "reto: a² = b² + c²", "obtuso: a² > b² + c²")):
    A, B = np.zeros(2), np.array([3.4, 0])
    C = 2.6 * np.array([np.cos(np.radians(g)), np.sin(np.radians(g))])
    linha(ax, B, A, C)
    linha(ax, B, C, cor=VERM, lw=2.8)
    if g == 90:
        reto(ax, A, B, C, 0.3)
    else:
        arco(ax, B, A, C, 0.45, VERDE)
        H = np.array([C[0], 0])
        linha(ax, C, H, cor="gray", ls="--", lw=1.4)
        linha(ax, H, A, cor="gray", ls="--", lw=1.4)
        nomeia(ax, H, "H", 0, -14)
    letras(ax, ((A, "A", -4 if g > 90 else -11, -14 if g > 90 else -6), (B, "B", 11, -6), (C, "C", 0, 13)))
    ax.text(*(medio(B, C) + (0.25, 0.2)), "a", fontsize=14, style="italic", color=VERM)
    ax.set_title(t, fontsize=13)
acaba(fig2, eixos)

# Figura 3: bissetriz interna
fig3, ax = plt.subplots(figsize=(8, 6))
A, B, C = triangulo(10, 9, 6)
gir = np.arctan2(*(C - B)[::-1])
mat = np.array([[np.cos(gir), np.sin(gir)], [-np.sin(gir), np.cos(gir)]])
A, B, C = [mat @ (k - B) for k in (A, B, C)]
if A[1] < 0:
    A = A * (1, -1)
D = bissetriz(A, B, C)
E = corta(B, D - A, C, A - C)
confere("figura 3, AE = AB", dist(A, E), dist(A, B))
linha(ax, A, B, C, A)
linha(ax, A, D, cor=VERM, lw=2.6)
linha(ax, B, E, cor=VERM, ls="--")
linha(ax, A, E, cor="gray", ls="--")
for p, v, q in ((B, A, D), (D, A, C), (A, B, E), (A, E, B)):
    arco(ax, p, v, q, 0.9, VERDE)
marca(ax, A, B, 2)
marca(ax, A, E, 2)
letras(ax, ((A, "A", 13, 6), (B, "B", -11, -6), (C, "C", 11, -6), (D, "D", 0, -14), (E, "E", 0, 13)))
acaba(fig3, (ax,))

# Figura 4: tangente comum
fig4, ax = plt.subplots(figsize=(9, 6))
O, O2, A, B, F = [np.array(k, float) for k in ((0, 9), (12, 4), (0, 0), (12, 0), (0, 4))]
circulo(ax, O, 9)
circulo(ax, O2, 4)
linha(ax, (-4, 0), (17, 0), cor="black", lw=1.4)
linha(ax, O, A)
linha(ax, O2, B)
linha(ax, O, O2, cor=VERM, lw=2.4)
linha(ax, O, F, cor=VERM, lw=2.4)
linha(ax, F, O2, cor=VERM, lw=2.4)
for v, p, q in ((A, O, B), (B, O2, A), (F, O, O2)):
    reto(ax, v, p, q, 0.6)
letras(ax, ((O, "O", -11, 8), (O2, "O'", 13, 6), (A, "A", 0, -14), (B, "B", 0, -14), (F, "F", -13, 0)))
for p, t in ((medio(O, O2) + (0.4, 0.5), "13"), ((-0.7, 6.7), "5"), ((6, 3.3), "12")):
    ax.text(*p, t, color=VERM, fontsize=13)
acaba(fig4, (ax,))

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
plt.show()
