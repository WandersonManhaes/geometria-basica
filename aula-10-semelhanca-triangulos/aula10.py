"""Aula 10 - Semelhança de triângulos: confere os exemplos e as questões e gera as figuras."""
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


def pelos_angulos(a, b):
    """Triângulo com ângulos a e b (graus) em A e em B."""
    u = lambda t: np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
    A, B = np.zeros(2), np.array([1.0, 0])
    return A, B, corta(A, u(a), B, u(180 - b))


def no_circulo(graus, r=1.0):
    t = np.radians(graus)
    return r * np.array([np.cos(t), np.sin(t)])


def secante(P, d, r):
    """Pontos em que a reta por P com direção d corta o círculo de centro na origem e raio r."""
    d = np.array(d, float) / np.hypot(*d)
    b, c = P @ d, P @ P - r * r
    q = (b * b - c) ** 0.5
    return sorted((P + (-b - q) * d, P + (-b + q) * d), key=lambda X: dist(P, X))


print("--- Teoremas, testados em triângulos sorteados ---")
sorteio = np.random.default_rng(10)
ok = dict.fromkeys(("Lema 1", "Teorema 1 (AA)", "Proposição 2", "Questão 10", "Questão 11"), True)
n = 0
while n < 500:
    A, B, C = sorteio.uniform(-3, 3, (3, 2))
    angs = [ang(B, A, C), ang(A, B, C), ang(A, C, B)]
    if min(angs) < 10:
        continue
    n += 1
    t, k = sorteio.uniform(0.1, 0.9), sorteio.uniform(0.3, 3)
    D = A + t * (B - A)
    E = corta(D, C - B, A, C - A)
    ok["Lema 1"] &= np.isclose(dist(A, E), t * dist(A, C)) and np.isclose(dist(D, E), t * dist(B, C))
    X, Y, Z = [k * q for q in pelos_angulos(angs[0], angs[1])]
    razoes = [dist(X, Y) / dist(A, B), dist(Y, Z) / dist(B, C), dist(Z, X) / dist(C, A)]
    ok["Teorema 1 (AA)"] &= np.allclose(razoes, razoes[0])
    ok["Proposição 2"] &= np.allclose([dist(X, pe(X, Y, Z)) / dist(A, pe(A, B, C)), dist(X, medio(Y, Z)) / dist(A, medio(B, C))], razoes[0])
    if max(angs) < 89:
        D, E = pe(A, B, C), pe(B, C, A)
        ok["Questão 10"] &= np.isclose(ang(C, D, E), angs[0]) and np.isclose(ang(C, E, D), angs[1])
    if max(angs[1:]) < 89:
        ok["Questão 11"] &= np.isclose(dist(A, B) * dist(A, C), 2 * dist(circuncentro(A, B, C), A) * dist(A, pe(A, B, C)))
for nome, v in ok.items():
    confere(nome, bool(v), True)
pot = True
for _ in range(500):
    P = sorteio.uniform(-3, 3, 2)
    d = np.hypot(*P)
    if abs(d - 1) < 0.05:
        continue
    alvo = no_circulo(sorteio.uniform(0, 360)) * 0.95
    U, W = secante(P, alvo - P, 1.0)
    pot &= np.isclose(dist(P, U) * dist(P, W), abs(d * d - 1))
confere("Teorema 4", bool(pot), True)

R = sp.Rational
x = sp.symbols("x", positive=True)
print("\n--- Exemplos ---")
confere("1", (R(9, 6), R(12, 8), R(18, 12)), (R(3, 2),) * 3)
confere("2", R(3, 2) * 24 / 2, 18)
confere("3", 6 / R(4, 6), 9)
confere("4", 4 * R(9, 6), 6)
A, B, C = triangulo(10.5, 9, 12)
confere("5", dist(A + 3 / 12 * (B - A), A + 4 / 9 * (C - A)), 3.5)
confere("6", 12 * R(20, 5), 48)
confere("7", sp.solve(x / 12 - (6 - x) / 6, x), [4])
confere("8", R(3 * 8, 4), 6)
confere("9", sp.sqrt(13**2 - 5**2), 12)

print("\n--- Questões ---")
confere("2", (R(3, 2) * 8, R(3, 2) * 10, R(3, 2) * 24), (12, 15, 36))
confere("3(b)", (R(6, 3), R(8, 4), R(11, 6) == 2), (2, 2, False))
confere("4", [k * R(50, 20) for k in (5, 6, 9)], [R(25, 2), 15, R(45, 2)])
confere("5", sp.solve(x / (x + 6) - R(16, 40), x), [4])
confere("6", (12 * R(10, 16), 12 * R(6, 16)), (R(15, 2), R(9, 2)))
confere("7", sp.solve(2 * x / 20 - (10 - x) / 10, x), [5])
confere("8", (sp.sqrt(5 * 20), R(100, 8) - 8), (10, R(9, 2)))
A, B, C = triangulo(12, 6, 9)
D = A + 4 / 9 * (B - A)
confere("9, ângulo", ang(A, C, D), ang(A, B, C))
confere("9, CD", dist(C, D), 8.0)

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


# Figura 1: triângulos semelhantes
fig1, ax = plt.subplots(figsize=(10, 4.2))
A, B, C = [np.array(k, float) for k in ((1, 2.2), (0, 0), (3.2, 0))]
desl = np.array([4.6, 0])
D, E, F = [1.6 * k + desl for k in (A, B, C)]
for tri in ((A, B, C), (D, E, F)):
    linha(ax, *tri, tri[0])
    for (v, p, q), cor, raios in (((tri[0], tri[1], tri[2]), VERM, (0.42,)), ((tri[1], tri[2], tri[0]), VERDE, (0.42, 0.52)), ((tri[2], tri[0], tri[1]), LARANJA, (0.42, 0.52, 0.62))):
        for r in raios:
            arco(ax, p, v, q, r, cor)
letras(ax, ((A, "A", 0, 13), (B, "B", -11, -6), (C, "C", 11, -6), (D, "D", 0, 13), (E, "E", -11, -6), (F, "F", 11, -6)))
acaba(fig1, (ax,))

# Figura 2: lema fundamental
fig2, ax = plt.subplots(figsize=(7.5, 5))
A, B, C = [np.array(k, float) for k in ((2, 4.6), (0, 0), (6.5, 0))]
D, E = A + 0.6 * (B - A), A + 0.6 * (C - A)
F = corta(E, B - A, B, C - B)
linha(ax, A, B, C, A)
linha(ax, D, E, cor=VERM, lw=2.6)
linha(ax, B, F, cor=VERM, lw=2.6)
linha(ax, E, F, cor=VERDE, ls="--")
letras(ax, ((A, "A", 0, 13), (B, "B", -11, -6), (C, "C", 11, -6), (D, "D", -13, 4), (E, "E", 13, 4), (F, "F", 0, -14)))
acaba(fig2, (ax,))

# Figura 3: três desenhos
fig3, eixos = plt.subplots(1, 3, figsize=(14, 4.4))
A, B, C = [np.array(k, float) for k in ((1.6, 3.6), (0, 0), (4.6, 0))]
ax = eixos[0]
D, E = A + 0.55 * (B - A), A + 0.55 * (C - A)
linha(ax, A, B, C, A)
linha(ax, D, E, cor=VERM, lw=2.6)
arco(ax, A, D, E, 0.45, VERDE)
arco(ax, A, B, C, 0.45, VERDE)
letras(ax, ((A, "A", 0, 13), (B, "B", -11, -6), (C, "C", 11, -6), (D, "D", -13, 4), (E, "E", 13, 4)))
ax.set_title("Paralela", fontsize=13)
ax = eixos[1]
a, b, c, d = [np.array(k, float) for k in ((1, 3.4), (3.4, 3.4), (4.8, 0), (0.2, 0))]
P = corta(a, c - a, b, d - b)
linha(ax, a, b, cor=VERM, lw=2.6)
linha(ax, d, c, cor=VERM, lw=2.6)
linha(ax, a, c)
linha(ax, b, d)
arco(ax, b, a, P, 0.5, VERDE)
arco(ax, d, c, P, 0.5, VERDE)
letras(ax, ((a, "A", -11, 8), (b, "B", 11, 8), (c, "C", 11, -6), (d, "D", -11, -6), (P, "P", 15, 0)))
ax.set_title("Borboleta", fontsize=13)
ax = eixos[2]
k = 0.62
D = A + (B - A) * k * dist(A, C) / dist(A, B)
E = A + (C - A) * k * dist(A, B) / dist(A, C)
confere("figura 3, antiparalela", ang(A, D, E), ang(A, C, B))
linha(ax, A, B, C, A)
linha(ax, D, E, cor=VERM, lw=2.6)
arco(ax, A, D, E, 0.45, VERDE)
arco(ax, A, C, B, 0.45, VERDE)
letras(ax, ((A, "A", 0, 13), (B, "B", -11, -6), (C, "C", 11, -6), (D, "D", -13, 4), (E, "E", 13, 4)))
ax.set_title("Antiparalela", fontsize=13)
acaba(fig3, eixos)

# Figura 4: potência de ponto
fig4, eixos = plt.subplots(1, 3, figsize=(15, 4.6))
r, O = 2.0, np.zeros(2)
for ax, titulo in zip(eixos, ("Cordas: PA · PB = PC · PD", "Secantes: PA · PB = PC · PD", "Tangente: PT² = PA · PB")):
    circulo(ax, O, r)
    ax.set_title(titulo, fontsize=13)
P = np.array([0.5, 0.4])
A, B = secante(P, (1, 0.35), r)
C, D = secante(P, (-0.45, 1), r)
ax = eixos[0]
linha(ax, A, B)
linha(ax, C, D)
linha(ax, A, D, cor=VERM, ls="--")
linha(ax, C, B, cor=VERM, ls="--")
letras(ax, [(P, "P", 13, -9)] + [(q, n_, *(13 * q / r)) for q, n_ in ((A, "A"), (B, "B"), (C, "C"), (D, "D"))])
P = np.array([-4.4, 0.0])
ax = eixos[1]
A, B = secante(P, (1, 0.3), r)
C, D = secante(P, (1, -0.22), r)
linha(ax, P, B)
linha(ax, P, D)
linha(ax, A, D, cor=VERM, ls="--")
linha(ax, C, B, cor=VERM, ls="--")
letras(ax, ((P, "P", -11, 0), (A, "A", -8, 12), (B, "B", 8, 12), (C, "C", -8, -12), (D, "D", 9, -11)))
ax = eixos[2]
t = np.degrees(np.arccos(r / 4.4))
T = no_circulo(180 - t, r)
confere("figura 4, tangente", ang(O, T, P), 90.0)
A, B = secante(P, (1, -0.22), r)
linha(ax, P, T, cor=VERDE, lw=2.6)
linha(ax, P, B)
linha(ax, T, A, cor=VERM, ls="--")
linha(ax, T, B, cor=VERM, ls="--")
letras(ax, ((P, "P", -11, 0), (T, "T", -5, 13), (A, "A", -8, -12), (B, "B", 9, -11)))
acaba(fig4, eixos)

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
plt.show()
