# Aula 7 – Círculos

**Conteúdo:** círculo, cordas, posições relativas de reta e círculo e de dois círculos, tangentes, arcos, ângulo central, ângulo inscrito, ângulo de segmento e ângulos de vértice interno e externo.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- reconhecer raio, corda, diâmetro, arco e ângulo central;
- decidir a posição relativa de uma reta e um círculo, e de dois círculos, comparando distâncias;
- demonstrar que a tangente é perpendicular ao raio no ponto de tangência;
- demonstrar e aplicar o teorema do ângulo inscrito;
- calcular ângulos de vértice interno, externo ou sobre o círculo.

## 1. Círculo

### Definição (círculo)

Sejam $`O`$ um ponto e $`r>0`$. O **círculo** de **centro** $`O`$ e **raio** $`r`$ é o conjunto dos pontos do plano cuja distância a $`O`$ é igual a $`r`$.

*Observação.* Aqui, "círculo" é a curva. Muitos livros a chamam de **circunferência** e reservam "círculo" para a região que ela limita. Confira a convenção usada.

- Um ponto $`P`$ é **interior** se $`OP<r`$ e **exterior** se $`OP>r`$.
- **Raio** é também o nome de qualquer segmento que liga $`O`$ a um ponto do círculo.
- **Corda** é um segmento com extremidades no círculo.
- **Diâmetro** é uma corda que passa pelo centro. Ele mede $`2r`$.

### Proposição 1

*O diâmetro é a maior corda.*

**Demonstração.** Se a corda $`\overline{AB}`$ não passa por $`O`$, então $`OAB`$ é um triângulo. Pela desigualdade triangular, $`AB<OA+OB=2r`$. $`\blacksquare`$

### Proposição 2 (centro e corda)

*Seja $`\overline{AB}`$ uma corda que não é diâmetro. A perpendicular baixada de $`O`$ a $`\overline{AB}`$ passa pelo ponto médio da corda. Além disso, a mediatriz de $`\overline{AB}`$ passa por $`O`$.*

**Demonstração.** Como $`OA=OB`$, o ponto $`O`$ está na mediatriz de $`\overline{AB}`$ (Proposição 3 da Aula 5). A mediatriz é perpendicular a $`\overleftrightarrow{AB}`$ e passa por $`O`$. Como a perpendicular por $`O`$ é única, é ela, e passa pelo ponto médio. $`\blacksquare`$

## 2. Reta e círculo

Seja $`d`$ a distância do centro $`O`$ à reta $`s`$.

| Posição | Condição | Pontos comuns |
|---|---|---|
| **Exterior** | $`d>r`$ | nenhum |
| **Tangente** | $`d=r`$ | um |
| **Secante** | $`d<r`$ | dois |

**Por que.** Seja $`Q`$ o pé da perpendicular baixada de $`O`$ a $`s`$. Pela Proposição 2 da Aula 5, $`OX>OQ=d`$ para todo $`X\in s`$ diferente de $`Q`$.

- Se $`d>r`$, todos os pontos de $`s`$ são exteriores.
- Se $`d=r`$, o ponto $`Q`$ está no círculo, e os demais são exteriores.
- Se $`d<r`$, $`Q`$ é interior. Ao percorrer $`s`$ a partir de $`Q`$, para cada lado, encontra-se um ponto à distância $`r`$ de $`O`$. **Admitiremos** essa existência, que será justificada por cálculo com o teorema de Pitágoras (Aula 11).

### Teorema 1 (tangente e raio)

*Seja $`A`$ um ponto do círculo de centro $`O`$. Uma reta $`s`$ que passa por $`A`$ é tangente ao círculo se, e somente se, $`s\perp\overline{OA}`$.*

**Demonstração.** ($`\Leftarrow`$) Se $`s\perp\overline{OA}`$, a distância de $`O`$ a $`s`$ é $`OA=r`$. Todos os outros pontos de $`s`$ são exteriores, e $`s`$ é tangente.

($`\Rightarrow`$) Suponha que $`s`$ **não** seja perpendicular a $`\overline{OA}`$. Então o pé $`Q`$ da perpendicular baixada de $`O`$ a $`s`$ é diferente de $`A`$. Seja $`A'`$ o ponto de $`s`$ tal que $`Q`$ é o ponto médio de $`\overline{AA'}`$. A reta $`\overleftrightarrow{OQ}`$ é a mediatriz de $`\overline{AA'}`$, então $`OA'=OA=r`$. Logo $`A'`$ também está no círculo, e $`s`$ tem dois pontos comuns com ele. (Se $`O\in s`$, o mesmo vale com $`Q=O`$.) Portanto $`s`$ não é tangente. $`\blacksquare`$

### Proposição 3 (tangentes por um ponto exterior)

*Sejam $`P`$ um ponto exterior e $`\overleftrightarrow{PA}`$ e $`\overleftrightarrow{PB}`$ tangentes ao círculo em $`A`$ e $`B`$. Então $`PA=PB`$, a semirreta $`\overrightarrow{PO}`$ é a bissetriz de $`A\hat PB`$ e $`A\hat PB+A\hat OB=180^\circ`$.*

**Demonstração.** Os triângulos $`PAO`$ e $`PBO`$ são retângulos em $`A`$ e $`B`$, têm a hipotenusa $`\overline{PO}`$ comum e $`OA=OB`$. Por hipotenusa-cateto, são congruentes. Logo $`PA=PB`$ e $`A\hat PO\equiv B\hat PO`$. No quadrilátero $`PAOB`$, a soma dos ângulos é $`360^\circ`$, e dois deles são retos. $`\blacksquare`$

![Reta e círculo, e tangentes por um ponto](figura-1.png)

## 3. Dois círculos

Sejam dois círculos de centros $`O`$ e $`O'`$, raios $`R\ge r`$ e distância $`d=OO'`$ entre os centros.

| Posição | Condição | Pontos comuns |
|---|---|---|
| Exteriores | $`d>R+r`$ | nenhum |
| Tangentes exteriormente | $`d=R+r`$ | um |
| Secantes | $`R-r<d<R+r`$ | dois |
| Tangentes interiormente | $`d=R-r`$, com $`R\ne r`$ | um |
| Um interior ao outro | $`d<R-r`$ | nenhum |

Se $`d=0`$, os círculos são **concêntricos**.

**Por que.** Se $`T`$ é um ponto comum fora da reta dos centros, $`OO'T`$ é um triângulo de lados $`d`$, $`R`$ e $`r`$. Pelo Corolário 4 da Aula 4, $`R-r<d<R+r`$. A volta usa a existência de um triângulo com esses lados, admitida naquela aula. Se o ponto comum está na reta dos centros, vale uma das igualdades.

![Posições relativas de dois círculos](figura-2.png)

### Proposição 4

*(a) Se dois círculos são secantes em $`A`$ e $`B`$, a reta dos centros é a mediatriz de $`\overline{AB}`$.*

*(b) Se dois círculos são tangentes em $`T`$, os centros e $`T`$ são colineares, e os círculos têm a mesma reta tangente em $`T`$.*

**Demonstração.** (a) $`OA=OB`$ e $`O'A=O'B`$, então $`O`$ e $`O'`$ estão na mediatriz de $`\overline{AB}`$.

(b) Suponha $`T\notin\overleftrightarrow{OO'}`$, e seja $`T'`$ o reflexo de $`T`$ em relação a essa reta. A reta dos centros é a mediatriz de $`\overline{TT'}`$, então $`OT'=OT`$ e $`O'T'=O'T`$. Logo $`T'`$ seria um segundo ponto comum, o que é falso. Portanto $`T\in\overleftrightarrow{OO'}`$. A perpendicular a essa reta por $`T`$ é tangente aos dois, pelo Teorema 1. $`\blacksquare`$

## 4. Arcos e ângulos centrais

Dois pontos $`A`$ e $`B`$ dividem o círculo em dois **arcos**. Quando há risco de confusão, usa-se um terceiro ponto: o arco $`AXB`$ é o que contém $`X`$.

Um **ângulo central** tem o vértice no centro. A **medida de um arco**, em graus, é definida assim:

- o arco **menor** $`AB`$ mede $`A\hat OB`$;
- o arco **maior** $`AB`$ mede $`360^\circ-A\hat OB`$;
- se $`\overline{AB}`$ é diâmetro, cada arco é um **semicírculo** e mede $`180^\circ`$.

Se $`X`$ é um ponto do arco $`AB`$, então a medida de $`AB`$ é a soma das medidas dos arcos $`AX`$ e $`XB`$. No círculo inteiro, são $`360^\circ`$.

**Medida não é comprimento.** Um arco de $`60^\circ`$ em um círculo grande é mais comprido que um arco de $`60^\circ`$ em um pequeno. O comprimento será estudado na Aula 13.

**Arcos e cordas.** No mesmo círculo, arcos menores de mesma medida têm cordas congruentes, e vice-versa: pelos casos LAL e LLL, com os raios como lados.

## 5. Ângulo inscrito

### Definição (ângulo inscrito)

Um ângulo é **inscrito** em um círculo se o vértice está no círculo e cada lado contém outro ponto do círculo. Em $`B\hat AC`$, o **arco subentendido** é o arco $`BC`$ que **não** contém $`A`$.

### Teorema 2 (ângulo inscrito)

*A medida de um ângulo inscrito é a metade da medida do arco que ele subentende.*

**Demonstração.** Seja $`\overline{AD}`$ o diâmetro que passa por $`A`$.

*Caso 1: um lado contém o centro.* Digamos $`C=D`$. O triângulo $`OAB`$ é isósceles, com $`O\hat AB=O\hat BA`$. O ângulo central $`B\hat OC`$ é externo a esse triângulo. Pelo Corolário 3 da Aula 5, $`B\hat OC=2\,O\hat AB`$. Logo $`B\hat AC=\frac12B\hat OC`$, metade do arco $`BC`$.

*Caso 2: $`O`$ está no interior de $`B\hat AC`$.* A semirreta $`\overrightarrow{AD}`$ divide o ângulo, e $`D`$ está no arco subentendido. Pelo caso 1, somando,

```math
B\hat AC=B\hat AD+D\hat AC=\frac{BD}2+\frac{DC}2=\frac{BC}2,
```

em que $`BD`$, $`DC`$ e $`BC`$ indicam as medidas dos arcos.

*Caso 3: $`O`$ está no exterior de $`B\hat AC`$.* Trocando os nomes, se necessário, $`\overrightarrow{AC}`$ divide $`B\hat AD`$. Subtraindo,

```math
B\hat AC=B\hat AD-C\hat AD=\frac{BD}2-\frac{CD}2=\frac{BC}2.\qquad\blacksquare
```

![Os três casos do ângulo inscrito](figura-3.png)

### Corolário 1

1. *Ângulos inscritos que subentendem o mesmo arco são congruentes.*
2. *Todo ângulo inscrito que subentende um semicírculo é reto.*
3. *Os ângulos opostos de um quadrilátero convexo com os vértices em um círculo são suplementares.*

**Demonstração.** (1) e (2) são imediatos. (3) Os ângulos $`\hat A`$ e $`\hat C`$ subentendem os dois arcos de extremidades $`B`$ e $`D`$, que somam $`360^\circ`$. A metade é $`180^\circ`$. $`\blacksquare`$

A recíproca do item 3 também é verdadeira e será demonstrada na Aula 13.

### Teorema 3 (ângulo de segmento)

*Seja $`\overleftrightarrow{AT}`$ tangente ao círculo em $`A`$, e $`\overline{AB}`$ uma corda. O ângulo $`T\hat AB`$ mede a metade do arco $`AB`$ situado no interior desse ângulo.*

**Demonstração.** Seja $`\alpha=T\hat AB`$.

- Se $`\alpha=90^\circ`$, $`\overline{AB}`$ é diâmetro, pelo Teorema 1, e o arco mede $`180^\circ`$.
- Se $`\alpha<90^\circ`$, então $`O\hat AB=90^\circ-\alpha`$. Como $`OAB`$ é isósceles, $`A\hat OB=180^\circ-2(90^\circ-\alpha)=2\alpha`$, e o arco é o menor.
- Se $`\alpha>90^\circ`$, o suplemento $`180^\circ-\alpha`$ está no caso anterior e corresponde ao outro arco, que mede $`360^\circ-2\alpha`$. O arco no interior de $`T\hat AB`$ mede $`360^\circ-(360^\circ-2\alpha)=2\alpha`$. $`\blacksquare`$

## 6. Vértice dentro ou fora do círculo

### Proposição 5

*(a) Se duas cordas $`\overline{AB}`$ e $`\overline{CD}`$ se cortam em um ponto $`E`$ interior ao círculo, então $`A\hat EC`$ é a metade da **soma** dos arcos $`AC`$ e $`BD`$ situados no interior de $`A\hat EC`$ e do seu oposto pelo vértice.*

*(b) Se duas semirretas de origem $`P`$, exterior ao círculo, cortam-no em $`A`$, $`B`$ e em $`C`$, $`D`$, com $`A`$ entre $`P`$ e $`B`$ e $`C`$ entre $`P`$ e $`D`$, então $`\hat P`$ é a metade da **diferença** entre os arcos $`BD`$ e $`AC`$ situados no seu interior.*

**Demonstração.** (a) Trace $`\overline{BC}`$. O ângulo $`A\hat EC`$ é externo ao triângulo $`EBC`$, logo

```math
A\hat EC=A\hat BC+B\hat CD=\frac{AC}2+\frac{BD}2 .
```

(b) Trace $`\overline{AD}`$. O ângulo $`B\hat AD`$ é externo ao triângulo $`PAD`$, logo $`B\hat AD=\hat P+A\hat DC`$. Então

```math
\hat P=B\hat AD-A\hat DC=\frac{BD}2-\frac{AC}2 .\qquad\blacksquare
```

| Vértice | Medida do ângulo |
|---|---|
| No centro | o arco |
| No círculo | metade do arco |
| No interior | metade da soma dos arcos |
| No exterior | metade da diferença dos arcos |

![Ângulo de segmento, vértice interno e vértice externo](figura-4.png)

## 7. Exemplos resolvidos

**Exemplo 1 (reta e círculo).** Um círculo tem raio 5. Qual é a posição das retas à distância 3, 5 e 7 do centro?

Secante ($`3<5`$), tangente ($`5=5`$) e exterior ($`7>5`$).

**Exemplo 2 (dois círculos).** Os raios medem 7 e 3. Dê a posição relativa para $`d=12`$, $`10`$, $`6`$, $`4`$ e $`2`$.

$`R+r=10`$ e $`R-r=4`$. Na ordem: exteriores, tangentes exteriormente, secantes, tangentes interiormente e um interior ao outro.

**Exemplo 3 (corda igual ao raio).** Em um círculo de raio 8, uma corda mede 8. Quanto mede o arco menor correspondente?

O triângulo formado pela corda e pelos raios é equilátero. O ângulo central mede $`60^\circ`$, e o arco também.

**Exemplo 4 (tangentes).** $`\overline{PA}`$ e $`\overline{PB}`$ são tangentes em $`A`$ e $`B`$, e $`A\hat PB=40^\circ`$. Calcule $`A\hat OB`$, os dois arcos $`AB`$ e $`P\hat AB`$.

$`A\hat OB=180^\circ-40^\circ=140^\circ`$. Os arcos medem $`140^\circ`$ e $`220^\circ`$. Como $`PA=PB`$, $`P\hat AB=\frac{180^\circ-40^\circ}2=70^\circ`$, que é a metade de $`140^\circ`$, como diz o Teorema 3.

**Exemplo 5 (central e inscrito).** $`A\hat OB=110^\circ`$, e $`C`$ é outro ponto do círculo. Quanto mede $`A\hat CB`$?

Depende do arco em que $`C`$ está. Se está no arco maior, o ângulo subentende o menor e mede $`55^\circ`$. Se está no arco menor, mede $`\frac{250^\circ}2=125^\circ`$.

**Exemplo 6 (quadrilátero).** $`ABCD`$ tem os vértices em um círculo, $`\hat A=(3x+10)^\circ`$ e $`\hat C=(2x+20)^\circ`$. Calcule-os.

$`5x+30=180`$ dá $`x=30`$. Então $`\hat A=100^\circ`$ e $`\hat C=80^\circ`$.

**Exemplo 7 (vértice interno e externo).** (a) Duas cordas cortam-se em $`E`$ e determinam arcos opostos de $`70^\circ`$ e $`40^\circ`$. (b) Duas secantes por um ponto exterior determinam arcos de $`120^\circ`$ e $`50^\circ`$. Calcule o ângulo em cada caso.

(a) $`\frac{70^\circ+40^\circ}2=55^\circ`$. (b) $`\frac{120^\circ-50^\circ}2=35^\circ`$.

**Exemplo 8 (construção das tangentes).** Dados um círculo de centro $`O`$ e um ponto exterior $`P`$, construa as tangentes por $`P`$.

Marque o ponto médio $`M`$ de $`\overline{OP}`$ e trace o círculo de centro $`M`$ que passa por $`O`$ e $`P`$. Ele corta o círculo dado em $`A`$ e $`B`$. As retas $`\overleftrightarrow{PA}`$ e $`\overleftrightarrow{PB}`$ são as tangentes.

*Justificativa.* $`\overline{OP}`$ é diâmetro do segundo círculo. Pelo Corolário 1, item 2, $`O\hat AP=90^\circ`$. Pelo Teorema 1, $`\overleftrightarrow{PA}`$ é tangente em $`A`$. O mesmo vale para $`B`$.

**Exemplo 9 (quadrilátero circunscrito).** Os quatro lados de $`ABCD`$ são tangentes a um círculo interior. Prove que $`AB+CD=BC+DA`$ e calcule $`DA`$ para $`AB=7`$, $`BC=9`$ e $`CD=8`$.

Pela Proposição 3, os segmentos de tangente que partem de um mesmo vértice são congruentes. Sejam $`a`$, $`b`$, $`c`$ e $`d`$ as medidas a partir de $`A`$, $`B`$, $`C`$ e $`D`$. Então $`AB+CD=(a+b)+(c+d)`$ e $`BC+DA=(b+c)+(d+a)`$, que são iguais. Logo $`DA=7+8-9=6`$.

## 8. Erros comuns

- **Dizer que toda perpendicular a um raio é tangente.** Ela precisa passar pela **extremidade** do raio que está no círculo.
- **Trocar o arco subentendido.** É o que **não** contém o vértice.
- **Achar que todo ângulo inscrito é agudo.** Se o arco passa de $`180^\circ`$, o ângulo é obtuso.
- **Dar uma só resposta no Exemplo 5.** Sem a figura, há duas posições possíveis para o vértice.
- **Somar arcos com o vértice fora do círculo.** Dentro, soma. Fora, diferença.
- **Confundir medida com comprimento de arco.**
- **Classificar dois círculos só por $`R+r`$.** Falta comparar $`d`$ com $`R-r`$.

## 9. Resumo

- A mediatriz de qualquer corda passa pelo centro.
- Reta e círculo: compara-se $`d`$ com $`r`$. Dois círculos: compara-se $`d`$ com $`R+r`$ e $`R-r`$.
- Tangente é perpendicular ao raio no ponto de tangência. As duas tangentes por um ponto exterior são congruentes.
- Ângulo inscrito é metade do arco. Em um semicírculo, é reto.
- Vértice interno: semissoma. Vértice externo: semidiferença.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) todo diâmetro é uma corda;  
   (b) toda reta perpendicular a um raio é tangente ao círculo;  
   (c) dois arcos de $`60^\circ`$, em círculos quaisquer, têm o mesmo comprimento;  
   (d) um ângulo inscrito pode medir $`150^\circ`$;  
   (e) dois círculos distintos podem ter três pontos comuns;  
   (f) a mediatriz de uma corda passa pelo centro.
2. Dois círculos têm raios 9 e 4. Dê a posição relativa para as distâncias entre centros 15, 13, 8, 5 e 3.
3. Um ângulo central mede $`(3x+20)^\circ`$, e um inscrito que subentende o mesmo arco mede $`(x+25)^\circ`$. Calcule os dois.
4. $`ABCD`$ tem os vértices em um círculo, $`\hat A=75^\circ`$ e $`\hat B=100^\circ`$. Calcule $`\hat C`$ e $`\hat D`$.

**Nível 2: aplicação**

5. $`\overline{PA}`$ e $`\overline{PB}`$ são tangentes em $`A`$ e $`B`$, com $`A\hat PB=60^\circ`$ e $`PA=10`$. Calcule $`AB`$ e $`A\hat OB`$.
6. $`\overline{AB}`$ é diâmetro, $`C`$ é um ponto do círculo e $`A\hat BC=35^\circ`$. Calcule $`B\hat AC`$ e as medidas dos arcos $`AC`$ e $`BC`$ que não contêm o outro vértice.
7. As cordas $`\overline{AB}`$ e $`\overline{CD}`$ cortam-se em $`E`$, com $`A\hat EC=80^\circ`$. O arco $`AC`$ interior a esse ângulo mede $`100^\circ`$. Calcule o arco $`BD`$ interior a $`B\hat ED`$.
8. Um círculo é tangente aos três lados do triângulo $`ABC`$, com $`AB=10`$, $`BC=12`$ e $`CA=8`$. Calcule a distância de cada vértice aos pontos de tangência dos lados que partem dele.

**Nível 3: demonstração**

9. Prove que, em um mesmo círculo, cordas congruentes estão à mesma distância do centro.
10. $`\overline{AB}`$ e $`\overline{CD}`$ são cordas paralelas, com $`A`$ e $`D`$ em lados opostos de $`\overleftrightarrow{BC}`$. Prove que os arcos $`AC`$ e $`BD`$ subentendidos por $`A\hat BC`$ e $`B\hat CD`$ têm a mesma medida.
11. Dois círculos são tangentes exteriormente em $`T`$. Uma reta, que não passa por $`T`$, é tangente a um deles em $`A`$ e ao outro em $`B`$. Prove que $`A\hat TB`$ é reto.
12. Os vértices do triângulo $`ABC`$ estão em um círculo. A bissetriz de $`\hat A`$ corta o círculo de novo em $`D`$. Prove que $`DB=DC`$.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Verdadeira: suas extremidades estão no círculo. (b) Falsa: só se passar pela extremidade do raio que está no círculo. (c) Falsa: o comprimento depende do raio. (d) Verdadeira: quando subentende um arco de $`300^\circ`$. (e) Falsa: dois círculos distintos têm no máximo dois pontos comuns. (f) Verdadeira: Proposição 2; se a corda é um diâmetro, o ponto médio é o próprio centro.
2. $`R+r=13`$ e $`R-r=5`$. Na ordem: exteriores, tangentes exteriormente, secantes, tangentes interiormente e um interior ao outro.
3. $`3x+20=2(x+25)`$ dá $`x=30`$. O central mede $`110^\circ`$, e o inscrito, $`55^\circ`$.
4. $`\hat C=105^\circ`$ e $`\hat D=80^\circ`$.
5. Como $`PA=PB`$ e $`\hat P=60^\circ`$, o triângulo $`PAB`$ é equilátero, e $`AB=10`$. $`A\hat OB=180^\circ-60^\circ=120^\circ`$.
6. $`A\hat CB=90^\circ`$, então $`B\hat AC=55^\circ`$. O arco $`AC`$ mede $`2\cdot35^\circ=70^\circ`$, e o arco $`BC`$, $`2\cdot55^\circ=110^\circ`$.
7. $`\frac{100^\circ+BD}2=80^\circ`$ dá $`BD=60^\circ`$.
8. Sejam $`a`$, $`b`$ e $`c`$ as distâncias a partir de $`A`$, $`B`$ e $`C`$. Então $`a+b=10`$, $`b+c=12`$ e $`c+a=8`$. Somando, $`a+b+c=15`$. Logo $`a=3`$, $`b=7`$ e $`c=5`$.
9. Sejam $`AB=CD`$ duas cordas que não são diâmetros. (Se são, ambas as distâncias são zero.) Por LLL, $`OAB\equiv OCD`$, então $`O\hat AB\equiv O\hat CD`$. Sejam $`M`$ e $`N`$ os pés das perpendiculares baixadas de $`O`$. Os triângulos $`OMA`$ e $`ONC`$ são retângulos, têm $`OA=OC`$ e $`O\hat AM\equiv O\hat CN`$. Por LAA, $`OM=ON`$.
10. $`A\hat BC`$ e $`B\hat CD`$ são alternos internos das paralelas $`\overleftrightarrow{AB}`$ e $`\overleftrightarrow{CD}`$ com a transversal $`\overleftrightarrow{BC}`$, logo são congruentes. Pelo Teorema 2, os arcos subentendidos medem o dobro de cada um e têm a mesma medida.
11. Pela Proposição 4(b), os círculos têm a mesma tangente em $`T`$. Ela não é paralela a $`\overleftrightarrow{AB}`$: se fosse, os raios que chegam a $`A`$ e a $`B`$, perpendiculares a $`\overleftrightarrow{AB}`$, estariam na reta dos centros, que é perpendicular à tangente comum, e então $`A`$ e $`B`$ coincidiriam. Seja $`M`$ o ponto em que ela corta $`\overleftrightarrow{AB}`$. Pela Proposição 3, $`MA=MT`$ e $`MB=MT`$. Logo $`M`$ é o ponto médio de $`\overline{AB}`$ e $`TM=\frac{AB}2`$. Pela Questão 11 da Aula 5, $`A\hat TB=90^\circ`$.
12. Os ângulos inscritos $`B\hat AD`$ e $`D\hat AC`$ são congruentes, então os arcos $`BD`$ e $`DC`$ têm a mesma medida, menor que $`180^\circ`$. Os ângulos centrais $`B\hat OD`$ e $`D\hat OC`$ são congruentes. Por LAL, $`BOD\equiv DOC`$, e $`DB=DC`$.

</details>

## No computador

[`aula07.py`](aula07.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 6](../aula-06-poligonos) | [Início](../README.md) | [Aula 8](../aula-08-teorema-de-tales)
