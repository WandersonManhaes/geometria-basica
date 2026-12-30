# Aula 6 – Polígonos

**Conteúdo:** polígonos convexos, diagonais, soma dos ângulos internos e externos, paralelogramos, retângulos, losangos, quadrados e trapézios.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- reconhecer polígonos, polígonos convexos e seus elementos;
- demonstrar e usar as fórmulas da soma dos ângulos e do número de diagonais;
- demonstrar as propriedades do paralelogramo;
- decidir quando um quadrilátero é paralelogramo, retângulo, losango ou quadrado;
- resolver problemas com trapézios isósceles.

## 1. Polígonos

### Definição (polígono)

**Polígono** é uma figura plana formada por um número finito de segmentos, os **lados**, tais que:

- cada extremidade de um lado é extremidade de exatamente dois lados;
- dois lados só se encontram em extremidades;
- lados com uma extremidade comum não estão na mesma reta;
- a figura é uma só linha fechada, sem partes separadas.

As extremidades são os **vértices**. Todo polígono tem o mesmo número de lados e de vértices. O **perímetro** é a soma das medidas dos lados.

Uma **diagonal** é um segmento que liga dois vértices que não pertencem a um mesmo lado.

| Lados | Nome | Lados | Nome |
|---|---|---|---|
| 3 | triângulo | 7 | heptágono |
| 4 | quadrilátero | 8 | octógono |
| 5 | pentágono | 9 | eneágono |
| 6 | hexágono | 10 | decágono |

**Notação.** Escrevemos os vértices na ordem em que são percorridos. No quadrilátero $`ABCD`$, os lados são $`\overline{AB}`$, $`\overline{BC}`$, $`\overline{CD}`$ e $`\overline{DA}`$, e as diagonais são $`\overline{AC}`$ e $`\overline{BD}`$.

### Definição (polígono convexo)

Um polígono separa o plano em uma região limitada, o seu **interior**, e uma ilimitada. O polígono é **convexo** se o interior é um conjunto convexo: o segmento que une dois pontos do interior está todo no interior.

Na prática, um polígono é convexo quando, para cada lado, todos os outros vértices estão no mesmo semiplano determinado pela reta desse lado. Usaremos esse critério sem demonstração.

Todo triângulo é convexo. A partir de quatro lados, há polígonos não convexos.

![Polígono convexo, não convexo e triangulação](figura-1.png)

## 2. Diagonais e ângulos

### Proposição 1 (número de diagonais)

*Um polígono de $`n`$ lados tem*

```math
d=\frac{n(n-3)}2
```

*diagonais.*

**Demonstração.** De cada vértice partem diagonais para todos os vértices, menos para ele mesmo e para os dois vizinhos. São $`n-3`$ por vértice. Nos $`n`$ vértices, contamos $`n(n-3)`$. Cada diagonal foi contada duas vezes, uma em cada extremidade. $`\blacksquare`$

### Teorema 1 (soma dos ângulos internos)

*A soma dos ângulos internos de um polígono convexo de $`n`$ lados é $`S_i=(n-2)\cdot180^\circ`$.*

**Demonstração.** Para $`n=3`$, é o Teorema 3 da Aula 5. Para $`n>3`$, trace as diagonais que partem de um vértice $`A`$. São $`n-3`$ diagonais. Como o polígono é convexo, elas ficam no interior e o dividem em $`n-2`$ triângulos.

Os ângulos desses triângulos, reunidos, formam exatamente os ângulos internos do polígono. Cada triângulo contribui com $`180^\circ`$. $`\blacksquare`$

**Caso particular.** Em todo quadrilátero convexo, a soma dos ângulos internos é $`360^\circ`$.

### Teorema 2 (soma dos ângulos externos)

*Em um polígono convexo, tomando um ângulo externo em cada vértice, a soma deles é $`S_e=360^\circ`$, qualquer que seja o número de lados.*

**Demonstração.** Em cada vértice, o interno e o externo somam $`180^\circ`$. Nos $`n`$ vértices, $`S_i+S_e=n\cdot180^\circ`$. Logo

```math
S_e=n\cdot180^\circ-(n-2)\cdot180^\circ=360^\circ .\qquad\blacksquare
```

**Interpretação.** Quem percorre o contorno de um polígono convexo gira, em cada vértice, o ângulo externo. Ao voltar à posição inicial, terá dado uma volta completa.

**Consequência.** Se todos os ângulos do polígono são congruentes, cada externo mede $`\dfrac{360^\circ}n`$ e cada interno, $`180^\circ-\dfrac{360^\circ}n`$.

## 3. Quadriláteros notáveis

| Nome | Definição |
|---|---|
| Trapézio | exatamente um par de lados opostos paralelos, as **bases** |
| Paralelogramo | dois pares de lados opostos paralelos |
| Retângulo | quatro ângulos retos |
| Losango | quatro lados congruentes |
| Quadrado | quatro ângulos retos e quatro lados congruentes |

*Observação.* Alguns livros definem trapézio com **pelo menos** um par de lados paralelos. Nesse caso, todo paralelogramo seria trapézio. Confira a convenção usada.

Todo retângulo é paralelogramo: seus lados opostos são perpendiculares a um mesmo lado, logo são paralelos. Veremos que todo losango também é. O quadrado é, ao mesmo tempo, retângulo e losango.

![Quadriláteros notáveis](figura-2.png)

## 4. Paralelogramos

**Um cuidado com a figura.** Usaremos alternos internos em relação às diagonais. Para isso, $`B`$ e $`D`$ precisam estar em lados opostos de $`\overleftrightarrow{AC}`$. Isso vale em todo paralelogramo $`ABCD`$: como $`\overline{CD}`$ não corta $`\overleftrightarrow{AB}`$ e $`\overline{BC}`$ não corta $`\overleftrightarrow{AD}`$, o ponto $`C`$ está no interior de $`B\hat AD`$, e $`\overrightarrow{AC}`$ divide esse ângulo. Pelo mesmo motivo, $`A`$ e $`C`$ estão em lados opostos de $`\overleftrightarrow{BD}`$. Logo as diagonais se cortam.

### Teorema 3 (propriedades)

*Em todo paralelogramo $`ABCD`$:*

*(a) os lados opostos são congruentes;*

*(b) os ângulos opostos são congruentes, e os consecutivos são suplementares;*

*(c) as diagonais cortam-se no ponto médio de ambas.*

**Demonstração.** (a) Trace $`\overline{AC}`$. Pelo Teorema 2 da Aula 5, $`B\hat AC\equiv D\hat CA`$, pois $`\overline{AB}\parallel\overline{CD}`$, e $`B\hat CA\equiv D\hat AC`$, pois $`\overline{BC}\parallel\overline{AD}`$. O lado $`\overline{AC}`$ é comum. Por ALA, $`ABC\equiv CDA`$. Logo $`AB=CD`$ e $`BC=DA`$.

(b) Da mesma congruência, $`\hat B\equiv\hat D`$. Usando a outra diagonal, $`\hat A\equiv\hat C`$. Os consecutivos são colaterais internos de paralelas, portanto suplementares.

(c) Seja $`O`$ o ponto em que as diagonais se cortam. Nos triângulos $`AOB`$ e $`COD`$, temos $`O\hat AB\equiv O\hat CD`$, $`AB=CD`$ e $`O\hat BA\equiv O\hat DC`$. Por ALA, são congruentes. Logo $`OA=OC`$ e $`OB=OD`$. $`\blacksquare`$

### Teorema 4 (como reconhecer um paralelogramo)

*Um quadrilátero convexo $`ABCD`$ é paralelogramo se vale qualquer uma destas condições:*

*(a) os lados opostos são congruentes;*

*(b) dois lados opostos são paralelos **e** congruentes;*

*(c) as diagonais cortam-se no ponto médio de ambas;*

*(d) os ângulos opostos são congruentes.*

**Demonstração.** (a) Por LLL, $`ABC\equiv CDA`$. Então $`B\hat AC\equiv D\hat CA`$ e $`B\hat CA\equiv D\hat AC`$. São pares de alternos internos. Pelo Teorema 1 da Aula 5, $`\overline{AB}\parallel\overline{CD}`$ e $`\overline{BC}\parallel\overline{AD}`$.

(b) Sejam $`\overline{AB}\parallel\overline{CD}`$ e $`AB=CD`$. Então $`B\hat AC\equiv D\hat CA`$, e $`\overline{AC}`$ é comum. Por LAL, $`ABC\equiv CDA`$. Logo $`B\hat CA\equiv D\hat AC`$, e $`\overline{BC}\parallel\overline{AD}`$.

(c) Se $`O`$ é o ponto médio das diagonais, LAL dá $`AOB\equiv COD`$, com ângulos opostos pelo vértice em $`O`$. Então $`AB=CD`$ e $`O\hat AB\equiv O\hat CD`$, que são alternos internos. Logo $`\overline{AB}\parallel\overline{CD}`$, e vale (b).

(d) Sejam $`\hat A=\hat C`$ e $`\hat B=\hat D`$. Como a soma é $`360^\circ`$, $`2(\hat A+\hat B)=360^\circ`$ e $`\hat A+\hat B=180^\circ`$. Esses ângulos são colaterais internos das retas $`\overleftrightarrow{AD}`$ e $`\overleftrightarrow{BC}`$, que são, portanto, paralelas. Do mesmo modo, $`\hat A+\hat D=180^\circ`$ dá $`\overline{AB}\parallel\overline{CD}`$. $`\blacksquare`$

**Consequência.** Todo losango é paralelogramo, por (a).

### Proposição 2 (paralelas são equidistantes)

*Se $`r\parallel s`$, todos os pontos de $`r`$ estão à mesma distância de $`s`$.*

**Demonstração.** Sejam $`A`$ e $`B`$ pontos distintos de $`r`$, e $`A'`$ e $`B'`$ os pés das perpendiculares baixadas a $`s`$. As retas $`\overleftrightarrow{AA'}`$ e $`\overleftrightarrow{BB'}`$ são perpendiculares a $`s`$, logo são paralelas. Então $`ABB'A'`$ tem lados opostos paralelos. Pelo Teorema 3, $`AA'=BB'`$. $`\blacksquare`$

Essa medida comum é a **distância entre as paralelas**.

## 5. Retângulos, losangos e quadrados

Todos são paralelogramos, então valem para eles as propriedades do Teorema 3. As diagonais distinguem um tipo do outro.

### Teorema 5

*(a) Um paralelogramo é retângulo se, e somente se, suas diagonais são congruentes.*

*(b) Um paralelogramo é losango se, e somente se, suas diagonais são perpendiculares.*

**Demonstração.** Seja $`ABCD`$ um paralelogramo, com diagonais que se cortam em $`O`$.

(a) Compare os triângulos $`DAB`$ e $`CBA`$. Eles têm $`\overline{AB}`$ comum e $`AD=BC`$.

- Se é retângulo, $`\hat A`$ e $`\hat B`$ são retos. Por LAL, $`DAB\equiv CBA`$, e $`BD=AC`$.
- Se $`BD=AC`$, LLL dá $`DAB\equiv CBA`$, e $`\hat A\equiv\hat B`$. Como são suplementares, ambos são retos. Os opostos a eles também são.

(b) O ponto $`O`$ é o ponto médio de $`\overline{BD}`$.

- Se é losango, $`AB=AD`$. No triângulo isósceles $`ABD`$, $`\overline{AO}`$ liga o vértice ao ponto médio da base. Pela Proposição 3 da Aula 3, $`\overline{AO}\perp\overline{BD}`$.
- Se $`\overline{AC}\perp\overline{BD}`$, a reta $`\overleftrightarrow{AC}`$ é a mediatriz de $`\overline{BD}`$. Pela Proposição 3 da Aula 5, $`AB=AD`$. Como os lados opostos são congruentes, os quatro lados são congruentes. $`\blacksquare`$

**Consequência.** Em um losango, cada diagonal divide ao meio os ângulos dos vértices que ela une.

| Propriedade das diagonais | Paralelogramo | Retângulo | Losango | Quadrado |
|---|---|---|---|---|
| Cortam-se no ponto médio | sim | sim | sim | sim |
| São congruentes | nem sempre | sim | nem sempre | sim |
| São perpendiculares | nem sempre | nem sempre | sim | sim |

## 6. Trapézio isósceles

Um trapézio é **isósceles** se os lados não paralelos são congruentes.

### Proposição 3

*Em um trapézio isósceles, os ângulos de uma mesma base são congruentes, e as diagonais são congruentes.*

**Demonstração.** Seja $`ABCD`$ o trapézio, com bases $`\overline{AB}`$ e $`\overline{CD}`$, $`AB>CD`$ e $`AD=BC`$. Marque $`E`$ entre $`A`$ e $`B`$ com $`BE=CD`$. Os segmentos $`\overline{BE}`$ e $`\overline{CD}`$ são paralelos e congruentes, então $`EBCD`$ é paralelogramo, pelo Teorema 4(b). Logo $`DE=CB=AD`$.

O triângulo $`AED`$ é isósceles, e $`\hat A=A\hat ED`$. Como $`\overline{DE}\parallel\overline{CB}`$, $`A\hat ED`$ e $`\hat B`$ são correspondentes. Portanto $`\hat A=\hat B`$. Os ângulos $`\hat C`$ e $`\hat D`$ são os suplementos deles, logo também são congruentes.

Os triângulos $`DAB`$ e $`CBA`$ têm $`AD=BC`$, $`\hat A=\hat B`$ e $`\overline{AB}`$ comum. Por LAL, $`BD=AC`$. $`\blacksquare`$

![Demonstrações do paralelogramo e do trapézio isósceles](figura-3.png)

## 7. Exemplos resolvidos

**Exemplo 1 (soma e diagonais).** A soma dos ângulos internos de um polígono convexo é $`1440^\circ`$. Quantas diagonais ele tem?

$`(n-2)\cdot180=1440`$ dá $`n=10`$. Então $`d=\frac{10\cdot7}2=35`$.

**Exemplo 2 (ângulos congruentes).** Todos os ângulos internos de um polígono convexo medem $`156^\circ`$. Quantos lados ele tem?

Cada externo mede $`24^\circ`$, e $`360/24=15`$. São 15 lados.

**Exemplo 3 (do número de diagonais aos lados).** Que polígono tem 27 diagonais?

$`n(n-3)=54`$, ou $`n^2-3n-54=0`$, com raízes $`9`$ e $`-6`$. É o eneágono.

**Exemplo 4 (ângulos do paralelogramo).** Dois ângulos opostos de um paralelogramo medem $`(3x+10)^\circ`$ e $`(5x-30)^\circ`$. Calcule os quatro.

$`3x+10=5x-30`$ dá $`x=20`$. Os ângulos medem $`70^\circ`$, $`110^\circ`$, $`70^\circ`$ e $`110^\circ`$.

**Exemplo 5 (bissetriz no paralelogramo).** No paralelogramo $`ABCD`$, a bissetriz de $`\hat A`$ corta $`\overline{CD}`$ em $`E`$, com $`DE=5`$ e $`EC=3`$. Calcule o perímetro.

Como $`\overline{AB}\parallel\overline{CD}`$, $`D\hat EA\equiv E\hat AB`$ (alternos internos). Como $`\overrightarrow{AE}`$ é bissetriz, $`E\hat AB\equiv D\hat AE`$. Logo o triângulo $`ADE`$ é isósceles, com $`AD=DE=5`$. Além disso, $`CD=8`$. O perímetro é $`2(5+8)=26`$.

**Exemplo 6 (losango).** Um losango tem lado 6 e um ângulo de $`120^\circ`$. Quanto mede a diagonal menor?

O ângulo consecutivo mede $`60^\circ`$. Se $`\hat B=60^\circ`$, o triângulo $`ABC`$ tem $`AB=BC`$ e $`\hat B=60^\circ`$, então seus três ângulos medem $`60^\circ`$. Ele é equilátero, e $`AC=6`$. Pelo Teorema 2 da Aula 4, $`BD>AB=6`$, pois $`\overline{BD}`$ se opõe a $`120^\circ`$ no triângulo $`ABD`$. A menor mede 6.

**Exemplo 7 (quadrado e triângulo equilátero).** Sobre o lado $`\overline{AB}`$ do quadrado $`ABCD`$, do lado de fora, constrói-se o triângulo equilátero $`ABP`$. Calcule $`D\hat PC`$.

No triângulo $`PAD`$, $`PA=AD`$ e $`P\hat AD=60^\circ+90^\circ=150^\circ`$. Logo $`A\hat PD=15^\circ`$. Do mesmo modo, $`B\hat PC=15^\circ`$. Então $`D\hat PC=60^\circ-15^\circ-15^\circ=30^\circ`$.

![Figuras dos Exemplos 5 e 7](figura-4.png)

**Exemplo 8 (demonstração).** $`M`$ e $`N`$ são os pontos médios dos lados $`\overline{AB}`$ e $`\overline{CD}`$ do paralelogramo $`ABCD`$. Prove que $`AMCN`$ é paralelogramo.

$`\overline{AM}`$ e $`\overline{NC}`$ estão em retas paralelas, e $`AM=\frac{AB}2=\frac{CD}2=NC`$. Pelo Teorema 4(b), $`AMCN`$ é paralelogramo.

**Exemplo 9 (trapézio isósceles).** Um trapézio isósceles tem bases 10 e 6, e os ângulos da base maior medem $`60^\circ`$. Calcule o perímetro.

Na construção da Proposição 3, $`AE=10-6=4`$. O triângulo $`AED`$ é isósceles com ângulo de $`60^\circ`$, logo é equilátero, e $`AD=4`$. O perímetro é $`10+6+4+4=24`$.

## 8. Erros comuns

- **Usar $`n-2`$ como número de diagonais por vértice.** São $`n-3`$ diagonais por vértice, que formam $`n-2`$ triângulos.
- **Esquecer de dividir por 2 no número de diagonais.**
- **Achar que a soma dos externos cresce com $`n`$.** Ela é sempre $`360^\circ`$.
- **Aplicar o Teorema 4(b) com lados trocados.** O **mesmo** par precisa ser paralelo e congruente. Um par paralelo e o outro congruente pode dar um trapézio isósceles.
- **Reconhecer o losango só pelas diagonais perpendiculares.** O teorema exige que a figura já seja paralelogramo.
- **Dizer que as diagonais do paralelogramo são bissetrizes.** Isso só vale no losango.
- **Achar que quadrado não é retângulo.** Ele satisfaz a definição.

## 9. Resumo

- $`d=\frac{n(n-3)}2`$, $`S_i=(n-2)\cdot180^\circ`$ e $`S_e=360^\circ`$, para polígonos convexos.
- No paralelogramo, lados e ângulos opostos são congruentes, e as diagonais cortam-se ao meio. Cada uma dessas propriedades basta para reconhecê-lo.
- Diagonais congruentes: retângulo. Diagonais perpendiculares: losango. As duas coisas: quadrado. Sempre partindo de um paralelogramo.
- No trapézio isósceles, os ângulos de cada base são congruentes, e as diagonais também.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) todo quadrado é losango;  
   (b) todo quadrilátero convexo com diagonais perpendiculares é losango;  
   (c) todo quadrilátero convexo com diagonais congruentes é retângulo;  
   (d) a soma dos ângulos externos de um decágono convexo é maior que a de um pentágono convexo;  
   (e) se dois lados opostos são paralelos e os outros dois são congruentes, o quadrilátero é paralelogramo;  
   (f) o triângulo é o único polígono sem diagonais.
2. A soma dos ângulos internos de um polígono convexo é $`1980^\circ`$. Calcule o número de lados e o de diagonais.
3. Todos os ângulos internos de um polígono convexo medem $`160^\circ`$. Quantos lados e quantas diagonais ele tem?
4. Os ângulos de um quadrilátero convexo medem $`x`$, $`2x`$, $`3x-10^\circ`$ e $`2x+50^\circ`$. Calcule-os.

**Nível 2: aplicação**

5. O perímetro de um paralelogramo é 44, e um lado tem 4 unidades a mais que o outro. Calcule os lados.
6. As diagonais do retângulo $`ABCD`$ cortam-se em $`O`$, e $`A\hat OB=50^\circ`$. Calcule $`O\hat AB`$ e $`O\hat AD`$.
7. Um trapézio isósceles tem bases 16 e 10, e os ângulos da base maior medem $`60^\circ`$. Calcule o perímetro.
8. O número de diagonais de um polígono convexo é o triplo do número de lados. Calcule a soma dos ângulos internos.

**Nível 3: demonstração**

9. Prove que as bissetrizes de dois ângulos consecutivos de um paralelogramo são perpendiculares.
10. $`ABCD`$ é um paralelogramo que não é losango. Sejam $`E`$ e $`F`$ os pés das perpendiculares baixadas de $`B`$ e de $`D`$ à reta $`\overleftrightarrow{AC}`$. Prove que $`BEDF`$ é paralelogramo.
11. No triângulo $`ABC`$, $`AB=AC`$, e $`P`$ é um ponto entre $`B`$ e $`C`$. Os pontos $`Q\in\overline{AB}`$ e $`R\in\overline{AC}`$ são tais que $`\overline{PQ}\parallel\overline{AC}`$ e $`\overline{PR}\parallel\overline{AB}`$. Prove que $`PQ+PR=AB`$.
12. Prove que um polígono convexo tem no máximo três ângulos internos agudos.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Verdadeira: tem os quatro lados congruentes. (b) Falsa: tome $`A`$ e $`C`$ na mediatriz de $`\overline{BD}`$, em lados opostos e a distâncias diferentes de $`\overline{BD}`$. (c) Falsa: o trapézio isósceles é contraexemplo. (d) Falsa: ambas são $`360^\circ`$. (e) Falsa: pode ser um trapézio isósceles. (f) Verdadeira: $`n(n-3)=0`$ com $`n\ge3`$ dá $`n=3`$.
2. $`(n-2)\cdot180=1980`$ dá $`n=13`$. As diagonais são $`\frac{13\cdot10}2=65`$.
3. Cada externo mede $`20^\circ`$, e $`n=360/20=18`$. As diagonais são $`\frac{18\cdot15}2=135`$.
4. $`8x+40=360`$ dá $`x=40`$. Os ângulos medem $`40^\circ`$, $`80^\circ`$, $`110^\circ`$ e $`130^\circ`$.
5. Se os lados são $`a`$ e $`a+4`$, $`2(2a+4)=44`$ dá $`a=9`$. Os lados medem 9 e 13.
6. As diagonais são congruentes e cortam-se ao meio, então $`OA=OB`$. No triângulo $`AOB`$, $`O\hat AB=\frac{180^\circ-50^\circ}2=65^\circ`$. Logo $`O\hat AD=90^\circ-65^\circ=25^\circ`$.
7. Como no Exemplo 9, cada lado não paralelo mede $`16-10=6`$. O perímetro é $`16+10+6+6=38`$.
8. $`\frac{n(n-3)}2=3n`$ dá $`n-3=6`$ e $`n=9`$. A soma é $`7\cdot180^\circ=1260^\circ`$.
9. Sejam $`\hat A`$ e $`\hat B`$ os ângulos, e $`I`$ o encontro das bissetrizes. Pelo Teorema 3(b), $`\hat A+\hat B=180^\circ`$. No triângulo $`ABI`$, $`\hat I=180^\circ-\frac{\hat A+\hat B}2=90^\circ`$.
10. Se $`\overline{AB}\perp\overline{AC}`$, então $`E=A`$, $`F=C`$ e $`BE=AB=CD=DF`$. Nos outros casos, nos triângulos $`ABE`$ e $`CDF`$: $`AB=CD`$, os ângulos em $`E`$ e $`F`$ são retos, e os ângulos em $`A`$ e $`C`$ são congruentes, pois $`B\hat AC\equiv D\hat CA`$ (se um dos pés cair fora de $`\overline{AC}`$, usam-se os suplementos). Por LAA, $`BE=DF`$. Além disso, $`E\ne F`$: se fossem iguais, $`B`$, $`E`$ e $`D`$ estariam na mesma perpendicular a $`\overleftrightarrow{AC}`$, e $`ABCD`$ seria losango, pelo Teorema 5(b). As retas $`\overleftrightarrow{BE}`$ e $`\overleftrightarrow{DF}`$ são perpendiculares a $`\overleftrightarrow{AC}`$, logo são paralelas. Os lados $`\overline{BE}`$ e $`\overline{DF}`$ são paralelos e congruentes, e $`B`$ e $`D`$ estão em lados opostos de $`\overleftrightarrow{EF}`$. Pelo Teorema 4(b), $`BEDF`$ é paralelogramo.
11. $`AQPR`$ tem lados opostos paralelos, então $`PR=AQ`$. Como $`\overline{PQ}\parallel\overline{AC}`$, $`Q\hat PB\equiv\hat C`$ (correspondentes). Como $`AB=AC`$, $`\hat C\equiv\hat B`$. Logo o triângulo $`QBP`$ é isósceles, com $`PQ=QB`$. Portanto $`PQ+PR=QB+AQ=AB`$.
12. Se um interno é agudo, o externo no mesmo vértice é maior que $`90^\circ`$. Com quatro internos agudos, a soma dos externos passaria de $`4\cdot90^\circ=360^\circ`$, contra o Teorema 2.

</details>

## No computador

[`aula06.py`](aula06.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 5](../aula-05-perpendicularidade-paralelismo) | [Início](../README.md) | [Aula 7](../aula-07-circulos)
