"""Aula 9 - Pontos notáveis de um triângulo: confere os exemplos e as questões e gera as figuras."""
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


def incentro(A, B, C):
    """Encontro das bissetrizes de A e de B."""
    u = lambda p, q: np.subtract(q, p) / dist(p, q)
    return corta(A, u(A, B) + u(A, C), B, u(B, A) + u(B, C))


def baricentro(A, B, C):
    return corta(A, medio(B, C) - A, B, medio(A, C) - B)


def ortocentro(A, B, C):
    return corta(A, gira(np.subtract(C, B)), B, gira(np.subtract(C, A)))


def lados(A, B, C):
    return dist(B, C), dist(C, A), dist(A, B)


def triangulo(a, b, c):
    """Vértices de um triângulo com lados a, b e c."""
    x = (b * b + c * c - a * a) / (2 * c)
    return np.zeros(2), np.array([c, 0.0]), np.array([x, (b * b - x * x) ** 0.5])


def pelos_angulos(a, b):
    """Triângulo com ângulos a e b (graus) em A e em B."""
    u = lambda t: np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
    A, B = np.zeros(2), np.array([1.0, 0])
    return A, B, corta(A, u(a), B, u(180 - b))


print("--- Teoremas, testados em triângulos sorteados ---")
sorteio = np.random.default_rng(9)
nomes = ["Teorema 1", "Proposição 1", "Teorema 2", "Proposição 3", "Proposição 4", "Teorema 3", "Teorema 4", "Questão 9", "Questão 11", "Questão 12"]
ok = dict.fromkeys(nomes, True)
testes = agudos = 0
while testes < 1000:
    A, B, C = sorteio.uniform(-3, 3, (3, 2))
    if min(ang(B, A, C), ang(A, B, C), ang(A, C, B)) < 10:
        continue
    testes += 1
    a, b, c = lados(A, B, C)
    p = (a + b + c) / 2
    O, I, G, H = [f(A, B, C) for f in (circuncentro, incentro, baricentro, ortocentro)]
    M = medio(B, C)
    ok["Teorema 1"] &= np.allclose([dist(O, A), dist(O, B)], dist(O, C))
    lado = lambda X: gira(C - B) @ (X - B)
    if abs(ang(B, A, C) - 90) > 1e-3:
        ok["Proposição 1"] &= (lado(O) * lado(A) > 0) == (ang(B, A, C) < 90)
    pes = [pe(I, *l) for l in ((A, B), (B, C), (C, A))]
    ok["Teorema 2"] &= np.allclose([dist(I, q) for q in pes], dist(I, pes[0])) and np.isclose(ang(A, C, I), ang(I, C, B))
    ok["Proposição 3"] &= np.allclose([dist(A, pes[0]), dist(B, pes[1]), dist(C, pes[2])], [p - a, p - b, p - c])
    ok["Proposição 4"] &= np.isclose(ang(B, I, C), 90 + ang(B, A, C) / 2)
    ok["Teorema 3"] &= np.isclose(dist(A, G), 2 * dist(G, M)) and np.isclose(dist(C, G), 2 * dist(G, medio(A, B)))
    ok["Teorema 4"] &= abs((H - C) @ (B - A)) < 1e-6
    X, Y = corta(I, C - B, A, B - A), corta(I, C - B, A, C - A)
    ok["Questão 9"] &= np.isclose(sum(lados(A, X, Y)), b + c)
    if max(ang(B, A, C), ang(A, B, C), ang(A, C, B)) < 89:
        agudos += 1
        ok["Questão 11"] &= np.isclose(dist(A, H), 2 * dist(O, M))
        ok["Questão 12"] &= np.allclose(H - G, 2 * (G - O))
print(f"  {testes} triângulos, {agudos} deles acutângulos")
for nome in nomes:
    confere(nome, bool(ok[nome]), True)

R = sp.Rational
print("\n--- Exemplos ---")
confere("1", (R(2, 3) * 12, R(12, 3), 6 / R(2, 3)), (8, 4, 9))
confere("2", (90 + R(50, 2), 2 * (130 - 90)), (115, 80))
A, B, C = triangulo(10, 6, 8)
I, O, G = incentro(A, B, C), circuncentro(A, B, C), baricentro(A, B, C)
confere("3, R", dist(O, A), 5.0)
confere("3, r", dist(I, pe(I, A, B)), 2.0)
confere("3, AG", dist(A, G), 10 / 3)
s = lambda a, b, c: tuple(R(a + b + c, 2) - k for k in (a, b, c))
confere("4", s(7, 8, 9), (5, 4, 3))
A, B, C = pelos_angulos(70, 50)
O = circuncentro(A, B, C)
confere("5, BOC", ang(B, O, C), 140.0)
confere("5, OBC", ang(O, B, C), 20.0)
A, B, C = pelos_angulos(65, 50)
confere("6", ang(B, ortocentro(A, B, C), C), 115.0)
A, B, C = triangulo(*[18 / 3**0.5] * 3)
confere("8, altura", dist(C, pe(C, A, B)), 9.0)
confere("8, R", dist(circuncentro(A, B, C), A), 6.0)
A, B, D = np.array([0, 0.0]), np.array([7, 1.0]), np.array([2, 5.0])
C = B + D
P = corta(D, medio(A, B) - D, A, C - A)
confere("10", 18 * dist(A, P) / dist(A, C), 6.0)

print("\n--- Questões ---")
confere("2", (15 * R(2, 3), R(15, 3), 2 * 4, 3 * 4), (10, 5, 8, 12))
A, B, C = pelos_angulos(40, 60)
for nome, f, valores in (("4", incentro, (130, 110, 120)), ("5, em O", circuncentro, (160, 80, 120)), ("5, em H", ortocentro, (100, 140, 120))):
    X = f(A, B, C)
    confere(nome, tuple(round(ang(p, X, q), 6) for p, q in ((A, B), (B, C), (C, A))), valores)
confere("6", s(13, 14, 15), (8, 7, 6))
A, B, C = triangulo(13, 5, 12)
I = incentro(A, B, C)
confere("7, R", dist(circuncentro(A, B, C), A), 6.5)
confere("7, r", dist(I, pe(I, A, B)), 2.0)
A, B, D = np.array([0, 0.0]), np.array([7, 1.0]), np.array([2, 5.0])
C = B + D
P = corta(A, medio(B, C) - A, B, D - B)
confere("8", 24 * dist(B, P) / dist(B, D), 8.0)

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


# Figura 1: quatro retas relativas ao mesmo lado
fig1, eixos = plt.subplots(1, 4, figsize=(15, 4.2))
A, B, C = [np.array(k, float) for k in ((1.2, 4.2), (0, 0), (5.4, 0))]
M, T = medio(B, C), pe(A, B, C)
I = incentro(A, B, C)
D = corta(A, I - A, B, C - B)
for ax, X, titulo in zip(eixos, (M, D, T, M), ("Mediana", "Bissetriz interna", "Altura", "Mediatriz")):
    linha(ax, A, B, C, A)
    if titulo == "Mediatriz":
        linha(ax, M + (0, -0.7), M + (0, 4.2), cor=VERM)
    else:
        linha(ax, A, X, cor=VERM, lw=2.6)
    if titulo in ("Mediana", "Mediatriz"):
        marca(ax, B, M, 1)
        marca(ax, M, C, 1)
    if titulo in ("Altura", "Mediatriz"):
        reto(ax, X, C, X + (0, 1))
    if titulo == "Bissetriz interna":
        arco(ax, B, A, D, 0.75, LARANJA)
        arco(ax, D, A, C, 0.62, LARANJA)
    for p, k, dx, dy in ((A, "A", 0, 13), (B, "B", -10, -9), (C, "C", 10, -9)):
        nomeia(ax, p, k, dx, dy)
    ax.set_title(titulo, fontsize=13)
acaba(fig1, eixos)

# Figura 2: circuncentro
fig2, eixos = plt.subplots(1, 3, figsize=(14, 5))
for ax, t, titulo in zip(eixos, (70, 90, 125), ("Acutângulo: no interior", "Retângulo: ponto médio da hipotenusa", "Obtusângulo: no exterior")):
    rad = np.radians
    O, r = np.zeros(2), 2.6
    ini = 270 - t  # B e C simétricos; o arco BC que não contém A mede 2t
    B, C, A = [r * np.array([np.cos(rad(k)), np.sin(rad(k))]) for k in (ini, ini + 2 * t, {70: 112, 90: 125, 125: 100}[t])]
    confere(f"figura 2, ângulo de {t} graus", ang(B, A, C), float(t))
    circulo(ax, O, r)
    linha(ax, A, B, C, A)
    for p, q in ((A, B), (B, C), (C, A)):
        m = medio(p, q)
        u = gira(np.subtract(q, p)) / dist(p, q)
        if u @ (O - m) < 0:
            u = -u
        linha(ax, m - 0.5 * u, m + (dist(O, m) + 0.7) * u, cor=VERM, lw=1.3, ls="--")
    for p in (A, B, C):
        linha(ax, O, p, cor=VERDE, lw=1.5)
    for p, k in ((A, "A"), (B, "B"), (C, "C")):
        nomeia(ax, p, k, *(13 * p / r))
    nomeia(ax, O, "O", 13, 10)
    ax.set_title(titulo, fontsize=13)
acaba(fig2, eixos)

# Figura 3: incentro
fig3, ax = plt.subplots(figsize=(8, 5.6))
A, B, C = np.array([2.4, 5.0]), np.array([0, 0.0]), np.array([8.0, 0])
I = incentro(A, B, C)
tang = {k: pe(I, *l) for k, l in (("F", (A, B)), ("D", (B, C)), ("E", (C, A)))}
circulo(ax, I, dist(I, tang["D"]), color=LARANJA, lw=2.4)
linha(ax, A, B, C, A)
for v in (A, B, C):
    linha(ax, v, I, cor=VERM, lw=1.6, ls="--")
for k, l in (("F", A), ("D", C), ("E", C)):
    linha(ax, I, tang[k], cor=VERDE)
    reto(ax, tang[k], I, l, 0.2)
for v, p, q, n in ((A, "E", "F", 1), (B, "F", "D", 2), (C, "D", "E", 3)):
    marca(ax, v, tang[p], n)
    marca(ax, v, tang[q], n)
for p, k, dx, dy in ((A, "A", 0, 13), (B, "B", -12, -4), (C, "C", 12, -4), (I, "I", 13, 8), (tang["F"], "F", -13, 6), (tang["D"], "D", 0, -14), (tang["E"], "E", 11, 9)):
    nomeia(ax, p, k, dx, dy)
acaba(fig3, (ax,))

# Figura 4: baricentro
fig4, ax = plt.subplots(figsize=(8, 5.4))
A, B, C = np.array([2.2, 5.0]), np.array([0, 0.0]), np.array([8.0, 0])
D, E = medio(B, C), medio(A, C)
L, G = medio(C, E), baricentro(A, B, C)
linha(ax, A, B, C, A)
linha(ax, A, D, cor=VERM)
linha(ax, B, E, cor=VERM)
linha(ax, D, L, cor=VERDE, ls="--")
marca(ax, B, D, 1)
marca(ax, D, C, 1)
marca(ax, E, L, 2)
marca(ax, L, C, 2)
for p, k, dx, dy in ((A, "A", 0, 13), (B, "B", -12, -4), (C, "C", 12, -4), (D, "D", 0, -14), (E, "E", 11, 9), (L, "L", 11, 9), (G, "G", 17, -4)):
    nomeia(ax, p, k, dx, dy)
ax.text(*(medio(A, G) + (0.2, 0.1)), "2", color=VERM, fontsize=13)
ax.text(*(medio(G, D) + (0.18, 0)), "1", color=VERM, fontsize=13)
acaba(fig4, (ax,))

# Figura 5: ortocentro
fig5, ax = plt.subplots(figsize=(9, 7))
A, B, C = np.array([1.7, 3.6]), np.array([0, 0.0]), np.array([5.0, 0])
D, E, F = A + B - C, A + C - B, B + C - A
H = ortocentro(A, B, C)
linha(ax, D, E, F, D, cor="gray")
linha(ax, A, B, C, A, lw=2.6)
for v, p, q in ((A, B, C), (B, C, A), (C, A, B)):
    f = pe(v, p, q)
    linha(ax, v, f, cor=VERM, ls="--")
    reto(ax, f, v, q, 0.2)
for p, q, n in ((A, E, 1), (D, A, 1), (D, B, 2), (B, F, 2), (F, C, 3), (C, E, 3)):
    marca(ax, p, q, n)
for p, k, dx, dy in ((A, "A", 0, 14), (B, "B", -14, -3), (C, "C", 14, -3), (D, "D", -11, 8), (E, "E", 11, 8), (F, "F", 0, -14), (H, "H", 14, 7)):
    nomeia(ax, p, k, dx, dy)
acaba(fig5, (ax,))

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
fig5.savefig(Path(__file__).with_name("figura-5.png"), dpi=120, bbox_inches="tight")
plt.show()
