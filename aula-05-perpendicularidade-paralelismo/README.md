# Aula 5 – Perpendicularidade e paralelismo

**Conteúdo:** retas perpendiculares, distância de ponto a reta, mediatriz, ângulos de paralelas cortadas por transversal, axioma das paralelas, soma dos ângulos de um triângulo, caso LAA e triângulos retângulos.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- demonstrar que, por um ponto, passa uma única perpendicular a uma reta dada;
- usar a distância de ponto a reta, a reflexão e a mediatriz;
- reconhecer ângulos alternos internos, correspondentes e colaterais internos;
- distinguir o que depende e o que não depende do axioma das paralelas;
- demonstrar que a soma dos ângulos de um triângulo é $`180^\circ`$ e aplicar esse fato;
- usar os casos de congruência LAA e hipotenusa-cateto.

## 1. Retas perpendiculares

### Definição (perpendiculares)

Duas retas são **perpendiculares** se elas se cortam formando ângulos retos. Escreve-se $`r\perp s`$.

Basta que **um** dos quatro ângulos seja reto. Os outros três também serão, por serem suplementares adjacentes ou opostos pelo vértice.

### Proposição 1

*Dados uma reta $`r`$ e um ponto $`P`$, existe uma única reta que passa por $`P`$ e é perpendicular a $`r`$.*

**Demonstração.** *Caso 1: $`P\in r`$.* Escolha um lado de $`r`$. Por M3 e C4, nesse lado existe uma única semirreta de origem $`P`$ que forma $`90^\circ`$ com uma das semirretas de $`r`$. A reta que a contém é a perpendicular, e é única.

*Caso 2: $`P\notin r`$, existência.* Sejam $`A`$ e $`B`$ pontos distintos de $`r`$. Se $`\overleftrightarrow{PA}\perp r`$, acabou. Se não, no semiplano de $`r`$ que não contém $`P`$, tome $`D`$ com $`B\hat AD\equiv B\hat AP`$ e $`AD=AP`$. O segmento $`\overline{PD}`$ corta $`r`$ em um ponto $`E`$.

Temos $`E\ne A`$. De fato, se fosse $`E=A`$, os ângulos $`B\hat AP`$ e $`B\hat AD`$ seriam suplementares adjacentes e congruentes, logo retos, e $`\overleftrightarrow{PA}`$ seria perpendicular a $`r`$.

Os ângulos $`P\hat AE`$ e $`D\hat AE`$ são congruentes: ou são os ângulos $`P\hat AB`$ e $`D\hat AB`$, ou são os suplementos deles. Como $`AP=AD`$ e $`\overline{AE}`$ é comum, LAL dá $`PAE\equiv DAE`$. Logo $`P\hat EA\equiv D\hat EA`$. Esses ângulos são suplementares adjacentes, portanto retos, e $`\overleftrightarrow{PD}\perp r`$.

*Caso 2, unicidade.* Se houvesse duas perpendiculares por $`P`$, cortando $`r`$ em $`E`$ e $`F`$ distintos, o triângulo $`PEF`$ teria dois ângulos retos. Isso contradiz o Corolário 2 da Aula 4. $`\blacksquare`$

### Pé da perpendicular, distância e reflexão

Se $`P\notin r`$, o ponto $`Q`$ em que a perpendicular por $`P`$ corta $`r`$ é o **pé da perpendicular** baixada de $`P`$.

### Proposição 2

*Se $`Q`$ é o pé da perpendicular baixada de $`P`$ a $`r`$, então $`PQ<PA`$ para todo ponto $`A`$ de $`r`$ diferente de $`Q`$.*

**Demonstração.** O triângulo $`PQA`$ tem ângulo reto em $`Q`$. Pelo Corolário 3 da Aula 4, o maior lado é o oposto a $`\hat Q`$, que é $`\overline{PA}`$. $`\blacksquare`$

Por isso, define-se a **distância de $`P`$ a $`r`$** como a medida $`PQ`$. Se $`P\in r`$, a distância é zero.

O **reflexo** de $`P`$ em relação a $`r`$ é o ponto $`P'`$ da perpendicular tal que $`Q`$ é o ponto médio de $`\overline{PP'}`$. O reflexo de um ponto de $`r`$ é ele mesmo.

### Mediatriz

A **mediatriz** de um segmento é a reta perpendicular a ele que passa pelo seu ponto médio.

### Proposição 3

*Um ponto $`P`$ pertence à mediatriz de $`\overline{AB}`$ se, e somente se, $`PA=PB`$.*

**Demonstração.** Seja $`M`$ o ponto médio de $`\overline{AB}`$. Se $`P=M`$, nada há a provar.

($`\Rightarrow`$) Se $`P\neq M`$ está na mediatriz, os triângulos $`PMA`$ e $`PMB`$ têm $`\overline{PM}`$ comum, ângulos retos em $`M`$ e $`MA=MB`$. Por LAL, são congruentes, e $`PA=PB`$.

($`\Leftarrow`$) Suponha $`PA=PB`$ e $`P\ne M`$. O ponto $`P`$ não está em $`\overleftrightarrow{AB}`$, pois $`M`$ é o único ponto dessa reta equidistante de $`A`$ e $`B`$. Então $`PAB`$ é isósceles de base $`\overline{AB}`$. Pela Proposição 3 da Aula 3, $`\overline{PM}`$ forma ângulos retos com a base. Logo $`\overleftrightarrow{PM}`$ é a mediatriz. $`\blacksquare`$

![Perpendicular por um ponto e mediatriz](figura-1.png)

## 2. Paralelas e transversais

Na Aula 1, definimos: duas retas do plano são **paralelas** se não têm ponto em comum. Escreve-se $`r\parallel s`$.

Verificar isso diretamente é impossível, pois as retas são infinitas. O que se faz é olhar **ângulos**.

### Definição (ângulos formados por uma transversal)

Seja $`t`$ uma reta que corta $`r`$ em $`A`$ e $`s`$ em $`B`$, com $`A\ne B`$. Dizemos que $`t`$ é uma **transversal**. Com a numeração da Figura 2, os nomes dos pares são:

| Nome | Pares |
|---|---|
| Alternos internos | 3 e 5, 4 e 6 |
| Alternos externos | 1 e 7, 2 e 8 |
| Correspondentes | 1 e 5, 2 e 6, 3 e 7, 4 e 8 |
| Colaterais internos | 4 e 5, 3 e 6 |

Em símbolos: se $`C\in r`$ e $`D\in s`$ estão em lados **opostos** de $`t`$, então $`C\hat AB`$ e $`A\hat BD`$ são **alternos internos**.

Se um par de alternos internos é congruente, então todos os pares de alternos e de correspondentes são congruentes, e os colaterais internos são suplementares. A volta também vale: qualquer uma dessas condições implica as outras. Basta usar opostos pelo vértice e suplementares adjacentes.

### Teorema 1 (ângulos iguais, retas paralelas)

*Se duas retas cortadas por uma transversal formam alternos internos congruentes, então elas são paralelas.*

**Demonstração.** Sejam $`C\hat AB\equiv A\hat BD`$, com a notação acima. Suponha que $`r`$ e $`s`$ se cortem em um ponto $`P`$. Ele está de um dos lados de $`t`$.

- Se $`P`$ está do lado de $`C`$, então $`C\hat AB=P\hat AB`$ é interno ao triângulo $`PAB`$. Como $`D`$ está do outro lado, $`B`$ está entre $`P`$ e $`D`$, e $`A\hat BD`$ é externo no vértice $`B`$, não adjacente a $`P\hat AB`$.
- Se $`P`$ está do lado de $`D`$, trocam-se os papéis: $`A\hat BD`$ é interno e $`C\hat AB`$ é externo.

Nos dois casos, um externo seria congruente a um interno não adjacente. Isso contradiz o teorema do ângulo externo (Aula 4). Logo $`r\parallel s`$. $`\blacksquare`$

### Corolário 1

*Duas retas distintas perpendiculares a uma terceira são paralelas entre si.*

**Demonstração.** Os alternos internos medem $`90^\circ`$. $`\blacksquare`$

### Proposição 4

*Por um ponto $`P`$ fora de uma reta $`r`$ passa pelo menos uma paralela a $`r`$.*

**Demonstração.** Trace por $`P`$ a perpendicular $`t`$ a $`r`$. Depois, por $`P`$, trace a perpendicular $`s`$ a $`t`$. As retas $`r`$ e $`s`$ são distintas e perpendiculares a $`t`$. Pelo Corolário 1, $`s\parallel r`$. $`\blacksquare`$

## 3. O axioma das paralelas

A Proposição 4 garante que existe **pelo menos uma** paralela. Será a única? Com os axiomas anteriores, **não é possível decidir**. É preciso um axioma novo.

> **P (axioma das paralelas).** Por um ponto fora de uma reta passa uma única reta paralela à reta dada.

Esta é a forma mais usada hoje do **Quinto Postulado de Euclides**, equivalente à original quando valem os demais axiomas.

**Um pouco de história.** Durante cerca de dois mil anos, muitos matemáticos tentaram demonstrar esse axioma a partir dos outros. No século XIX, Lobachevsky (1829) e Bolyai (1832) publicaram, de modo independente, uma geometria em que ele é falso: por um ponto passam várias paralelas. Gauss havia chegado a ideias parecidas, sem publicá-las. Mais tarde, a construção de modelos dessas **geometrias não euclidianas** confirmou que o axioma não pode ser deduzido dos demais.

### Teorema 2 (retas paralelas, ângulos iguais)

*Se duas retas paralelas são cortadas por uma transversal, os alternos internos são congruentes.*

**Demonstração.** Sejam $`r\parallel s`$, com $`C\hat AB`$ e $`A\hat BD`$ alternos internos. Por C4, existe uma semirreta $`\overrightarrow{AE}`$, do mesmo lado de $`t`$ que $`C`$, com $`E\hat AB\equiv A\hat BD`$.

Pelo Teorema 1, $`\overleftrightarrow{AE}\parallel s`$. Mas $`r`$ também passa por $`A`$ e é paralela a $`s`$. Pelo axioma P, $`\overleftrightarrow{AE}=r`$. Como $`E`$ e $`C`$ estão do mesmo lado de $`t`$, $`\overrightarrow{AE}=\overrightarrow{AC}`$. Logo $`C\hat AB\equiv A\hat BD`$. $`\blacksquare`$

**Atenção ao sentido.** O Teorema 1 parte dos ângulos e conclui o paralelismo. O Teorema 2 faz o contrário. São recíprocos, e só o segundo usa o axioma P.

### Corolário 2

*(a) Se $`r\parallel s`$ e $`s\parallel u`$, com $`r\neq u`$, então $`r\parallel u`$.*

*(b) Se $`r\parallel s`$ e $`t\perp r`$, então $`t\perp s`$.*

**Demonstração.** (a) Se $`r`$ e $`u`$ tivessem um ponto comum, por ele passariam duas paralelas a $`s`$, contra o axioma P. (b) A reta $`t`$ corta $`s`$; se não cortasse, $`r`$ e $`t`$ seriam duas paralelas a $`s`$ pelo mesmo ponto. Pelo Teorema 2, os alternos internos são congruentes, e um deles é reto. $`\blacksquare`$

## 4. A soma dos ângulos de um triângulo

### Teorema 3

*A soma dos ângulos internos de um triângulo é $`180^\circ`$.*

**Demonstração.** Seja $`s`$ a paralela a $`\overleftrightarrow{BC}`$ por $`A`$. Tome em $`s`$ os pontos $`D`$ e $`E`$, com $`A`$ entre eles e $`D`$ do lado de $`\overleftrightarrow{AB}`$ que não contém $`C`$.

O ponto $`C`$ está no interior de $`B\hat AE`$: está do mesmo lado de $`\overleftrightarrow{AB}`$ que $`E`$, e do mesmo lado de $`s`$ que $`B`$, pois $`\overline{BC}`$ não corta $`s`$. Logo $`\overrightarrow{AC}`$ divide $`B\hat AE`$, e $`B`$ e $`E`$ estão em lados opostos de $`\overleftrightarrow{AC}`$.

Pelo Teorema 2, com as transversais $`\overleftrightarrow{AB}`$ e $`\overleftrightarrow{AC}`$:

```math
D\hat AB=\hat B,\qquad C\hat AE=\hat C .
```

Os ângulos $`D\hat AB`$ e $`B\hat AE`$ são suplementares adjacentes. Então

```math
180^\circ=D\hat AB+B\hat AE=D\hat AB+B\hat AC+C\hat AE=\hat B+\hat A+\hat C .\qquad\blacksquare
```

![Transversal e soma dos ângulos](figura-2.png)

### Corolário 3

1. *Todo ângulo externo é igual à soma dos dois internos não adjacentes.*
2. *Os ângulos agudos de um triângulo retângulo são complementares.*
3. *Cada ângulo de um triângulo equilátero mede $`60^\circ`$.*
4. *Se dois ângulos de um triângulo são congruentes a dois ângulos de outro, os terceiros ângulos também são congruentes.*

**Demonstração.** (1) O externo em $`C`$ mede $`180^\circ-\hat C=\hat A+\hat B`$. (2) A soma deles é $`180^\circ-90^\circ`$. (3) Os três são congruentes, e $`180^\circ/3=60^\circ`$. (4) O terceiro é $`180^\circ`$ menos a soma dos outros dois. $`\blacksquare`$

O item 1 melhora o teorema da Aula 4: antes sabíamos que o externo é **maior**; agora sabemos **quanto** ele mede.

## 5. Dois novos casos de congruência

### Teorema 4 (LAA)

*Se $`\overline{BC}\equiv\overline{EF}`$, $`\hat B\equiv\hat E`$ e $`\hat A\equiv\hat D`$, então $`ABC\equiv DEF`$.*

**Demonstração.** Pelo Corolário 3, item 4, $`\hat C\equiv\hat F`$. Agora vale ALA. $`\blacksquare`$

No triângulo retângulo, o lado oposto ao ângulo reto é a **hipotenusa**, e os outros dois são os **catetos**.

### Teorema 5 (hipotenusa-cateto)

*Se dois triângulos retângulos têm hipotenusas congruentes e um cateto congruente a um cateto do outro, então são congruentes.*

**Demonstração.** Sejam $`\hat A`$ e $`\hat D`$ retos, $`BC=EF`$ e $`AB=DE`$. Na semirreta oposta a $`\overrightarrow{DF}`$, marque $`G`$ com $`DG=AC`$. O ângulo $`E\hat DG`$ é reto. Por LAL, $`DEG\equiv ABC`$. Logo $`EG=BC=EF`$ e $`\hat G\equiv\hat C`$.

O triângulo $`EGF`$ é isósceles de base $`\overline{GF}`$, então $`\hat G\equiv\hat F`$. Portanto $`\hat C\equiv\hat F`$. Os triângulos $`ABC`$ e $`DEF`$ têm $`AB=DE`$, ângulos retos em $`A`$ e $`D`$ e $`\hat C\equiv\hat F`$. Por LAA, são congruentes. $`\blacksquare`$

Compare com a Aula 3: LLA não vale em geral, mas vale quando o ângulo dado é **reto**.

## 6. O ponto médio da hipotenusa

### Proposição 5

*Se $`ABC`$ é retângulo em $`A`$ e $`M`$ é o ponto médio da hipotenusa, então $`AM=\dfrac{BC}2`$.*

**Demonstração.** Como $`\hat B<90^\circ`$, existe uma semirreta que divide $`B\hat AC`$ e forma com $`\overline{AB}`$ um ângulo igual a $`\hat B`$. Ela corta $`\overline{BC}`$ em um ponto $`N`$.

- No triângulo $`ABN`$, dois ângulos medem $`\hat B`$, logo $`NA=NB`$.
- No triângulo $`ACN`$, $`C\hat AN=90^\circ-\hat B=\hat C`$, logo $`NA=NC`$.

Então $`NB=NC`$, e $`N`$ é o ponto médio $`M`$. Portanto $`AM=MB=\frac{BC}2`$. $`\blacksquare`$

### Corolário 4

*Em um triângulo retângulo com um ângulo de $`30^\circ`$, o cateto oposto a ele mede metade da hipotenusa.*

**Demonstração.** Sejam $`\hat A=90^\circ`$ e $`\hat C=30^\circ`$. Então $`\hat B=60^\circ`$. Como $`AM=MB`$, o triângulo $`ABM`$ tem $`B\hat AM=\hat B=60^\circ`$. O terceiro ângulo também mede $`60^\circ`$, e o triângulo é equilátero. Logo $`AB=MB=\frac{BC}2`$. $`\blacksquare`$

![Hipotenusa-cateto e ponto médio da hipotenusa](figura-3.png)

## 7. Exemplos resolvidos

**Exemplo 1 (alternos internos).** Duas paralelas cortadas por uma transversal formam alternos internos de $`(3x+20)^\circ`$ e $`(5x-10)^\circ`$. Calcule os ângulos.

$`3x+20=5x-10`$ dá $`x=15`$. Quatro ângulos medem $`65^\circ`$, e quatro medem $`115^\circ`$.

**Exemplo 2 (são paralelas?).** Duas retas cortadas por uma transversal formam colaterais internos de $`(2x+15)^\circ`$ e $`(3x+40)^\circ`$. Para que valor de $`x`$ elas são paralelas?

São paralelas exatamente quando os colaterais internos são suplementares: $`5x+55=180`$, então $`x=25`$. Os ângulos medem $`65^\circ`$ e $`115^\circ`$.

**Exemplo 3 (soma dos ângulos).** Os ângulos de um triângulo medem $`x`$, $`2x`$ e $`3x+30^\circ`$. Classifique-o.

$`6x+30=180`$ dá $`x=25`$. Os ângulos medem $`25^\circ`$, $`50^\circ`$ e $`105^\circ`$. O triângulo é obtusângulo e escaleno.

**Exemplo 4 (ângulo externo).** Um ângulo externo de vértice $`C`$ mede $`118^\circ`$, e $`\hat A=47^\circ`$. Calcule $`\hat B`$ e $`\hat C`$.

$`\hat B=118^\circ-47^\circ=71^\circ`$ e $`\hat C=180^\circ-118^\circ=62^\circ`$.

**Exemplo 5 (linha quebrada entre paralelas).** Sejam $`r\parallel s`$, $`A\in r`$, $`B\in s`$ e $`V`$ um ponto entre as duas retas. Os segmentos $`\overline{VA}`$ e $`\overline{VB}`$ formam com $`r`$ e $`s`$ os ângulos agudos de $`35^\circ`$ e $`48^\circ`$ indicados na Figura 4. Calcule $`A\hat VB`$.

Trace por $`V`$ a paralela a $`r`$. Pelo Corolário 2, ela também é paralela a $`s`$ e divide $`A\hat VB`$ em dois ângulos. Cada um é alterno interno de um dos ângulos dados. Logo $`A\hat VB=35^\circ+48^\circ=83^\circ`$.

A ideia de **traçar uma paralela auxiliar** resolve muitos problemas.

**Exemplo 6 (bissetrizes).** No triângulo $`ABC`$, as bissetrizes de $`\hat B`$ e $`\hat C`$ cortam-se em $`I`$. Mostre que $`B\hat IC=90^\circ+\frac{\hat A}2`$ e calcule-o para $`\hat A=70^\circ`$.

No triângulo $`BIC`$:

```math
B\hat IC=180^\circ-\frac{\hat B+\hat C}2=180^\circ-\frac{180^\circ-\hat A}2=90^\circ+\frac{\hat A}2 .
```

Para $`\hat A=70^\circ`$, temos $`B\hat IC=125^\circ`$.

**Exemplo 7 (escada).** Uma escada de 6 m apoiada em uma parede vertical forma $`60^\circ`$ com o chão. A que distância da parede está o pé da escada?

O ângulo com a parede mede $`30^\circ`$, e o cateto oposto a ele é a distância procurada. Pelo Corolário 4, ela é $`6/2=3`$ m.

**Exemplo 8 (caminho mais curto com reflexão).** Os pontos $`A`$ e $`B`$ estão do mesmo lado da reta $`r`$. Que ponto $`X`$ de $`r`$ torna mínimo o caminho $`AX+XB`$?

Seja $`A'`$ o reflexo de $`A`$ em relação a $`r`$. A reta $`r`$ é a mediatriz de $`\overline{AA'}`$. Pela Proposição 3, $`AX=A'X`$ para todo $`X\in r`$. Então

```math
AX+XB=A'X+XB\ge A'B,
```

pelo Corolário 5 da Aula 4. A igualdade ocorre só quando $`X`$ é o ponto em que $`\overline{A'B}`$ corta $`r`$. É esse o ponto procurado.

![Paralela auxiliar e reflexão](figura-4.png)

## 8. Erros comuns

- **Usar alternos internos congruentes sem saber que as retas são paralelas.** Os nomes dos ângulos existem para quaisquer retas. A congruência exige paralelismo.
- **Confundir os Teoremas 1 e 2.** Para **provar** que são paralelas, use o Teorema 1. Se **já são** paralelas, use o Teorema 2.
- **Dizer que colaterais internos são congruentes.** Eles são suplementares.
- **Medir a distância de ponto a reta na oblíqua.** A distância é medida na perpendicular.
- **Confundir mediatriz com bissetriz.** A mediatriz corta um segmento ao meio, em ângulo reto. A bissetriz corta um ângulo ao meio.
- **Usar o Corolário 4 no cateto errado.** Metade da hipotenusa é o cateto oposto a $`30^\circ`$, não o oposto a $`60^\circ`$.
- **Usar hipotenusa-cateto sem ângulo reto.** Sem ele, é LLA, que não garante congruência.

## 9. Resumo

- Por um ponto passa uma única perpendicular a uma reta. A distância é medida nela.
- A mediatriz de $`\overline{AB}`$ é o conjunto dos pontos equidistantes de $`A`$ e $`B`$.
- Alternos internos congruentes implicam paralelas. Paralelas implicam alternos internos congruentes, pelo axioma P.
- A soma dos ângulos de um triângulo é $`180^\circ`$, e o externo é a soma dos dois internos não adjacentes.
- LAA e hipotenusa-cateto são casos de congruência.
- O ponto médio da hipotenusa equidista dos três vértices.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) duas retas distintas perpendiculares a uma terceira são paralelas;  
   (b) existe triângulo com ângulos de $`60^\circ`$, $`60^\circ`$ e $`70^\circ`$;  
   (c) ângulos correspondentes são sempre congruentes;  
   (d) se dois ângulos de um triângulo são congruentes a dois de outro, os terceiros também são;  
   (e) a existência de uma paralela a $`r`$ por um ponto $`P\notin r`$ depende do axioma P;  
   (f) todo ponto equidistante de $`A`$ e $`B`$ está na mediatriz de $`\overline{AB}`$.
2. Duas paralelas cortadas por uma transversal formam ângulos correspondentes de $`(7x-12)^\circ`$ e $`(4x+33)^\circ`$. Calcule os oito ângulos.
3. Os ângulos de um triângulo medem $`(x+10)^\circ`$, $`(2x-5)^\circ`$ e $`(3x+25)^\circ`$. Calcule-os e classifique o triângulo.
4. Em um triângulo isósceles, um ângulo externo em um vértice da base mede $`124^\circ`$. Calcule os três ângulos internos.

**Nível 2: aplicação**

5. Na situação do Exemplo 5, $`A\hat VB=110^\circ`$, e o ângulo agudo formado com $`r`$ mede $`62^\circ`$. Quanto mede o ângulo formado com $`s`$?
6. No triângulo $`ABC`$, $`\hat A=80^\circ`$ e $`\hat B=60^\circ`$. Seja $`H`$ o pé da perpendicular baixada de $`A`$ a $`\overline{BC}`$. Calcule o ângulo entre $`\overline{AH}`$ e a bissetriz de $`\hat A`$.
7. Um triângulo retângulo tem hipotenusa 14 e um ângulo de $`30^\circ`$. Calcule o cateto oposto a esse ângulo e a distância entre o vértice do ângulo reto e o ponto médio da hipotenusa.
8. No triângulo $`ABC`$, $`AB=AC`$. O ponto $`D`$ está entre $`A`$ e $`C`$, com $`AD=BD=BC`$. Calcule os ângulos do triângulo $`ABC`$.

**Nível 3: demonstração**

9. Prove que todo ponto $`P`$ da bissetriz de um ângulo agudo, diferente do vértice, está à mesma distância dos dois lados.
10. No triângulo $`ABC`$, $`AB=AC`$. Prove que a bissetriz de um ângulo externo de vértice $`A`$ é paralela a $`\overleftrightarrow{BC}`$.
11. (Recíproca da Proposição 5.) $`M`$ é o ponto médio de $`\overline{BC}`$ no triângulo $`ABC`$, e $`AM=\frac{BC}2`$. Prove que $`\hat A`$ é reto.
12. No triângulo acutângulo $`ABC`$, $`H`$ e $`K`$ são os pés das perpendiculares baixadas de $`B`$ a $`\overline{AC}`$ e de $`C`$ a $`\overline{AB}`$. Prove que, se $`BH=CK`$, então $`AB=AC`$.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Verdadeira: é o Corolário 1. (b) Falsa: a soma seria $`190^\circ`$. (c) Falsa: só quando as retas são paralelas. (d) Verdadeira: Corolário 3, item 4. (e) Falsa: a existência é a Proposição 4, que não usa o axioma; o que depende dele é a unicidade. (f) Verdadeira: Proposição 3.
2. $`7x-12=4x+33`$ dá $`x=15`$. Quatro ângulos medem $`93^\circ`$, e quatro medem $`87^\circ`$.
3. $`6x+30=180`$ dá $`x=25`$. Os ângulos medem $`35^\circ`$, $`45^\circ`$ e $`100^\circ`$. O triângulo é obtusângulo e escaleno.
4. Cada ângulo da base mede $`180^\circ-124^\circ=56^\circ`$. O do vértice mede $`180^\circ-112^\circ=68^\circ`$.
5. $`110^\circ-62^\circ=48^\circ`$.
6. $`\hat C=40^\circ`$. No triângulo $`ABH`$, $`B\hat AH=90^\circ-60^\circ=30^\circ`$. A bissetriz forma $`40^\circ`$ com $`\overline{AB}`$. A diferença é $`10^\circ`$.
7. O cateto mede $`14/2=7`$, pelo Corolário 4. A distância também é $`14/2=7`$, pela Proposição 5.
8. Seja $`\hat A=x`$. Como $`AD=BD`$, $`A\hat BD=x`$. O ângulo $`B\hat DC`$ é externo ao triângulo $`ABD`$, logo mede $`2x`$. Como $`BD=BC`$, $`\hat C=2x`$. Como $`AB=AC`$, $`A\hat BC=2x`$. Então $`5x=180^\circ`$ e $`x=36^\circ`$. Os ângulos são $`36^\circ`$, $`72^\circ`$ e $`72^\circ`$.
9. Sejam $`O`$ o vértice e $`E`$ e $`F`$ os pés das perpendiculares baixadas de $`P`$ às retas dos lados. Como $`P\hat OE`$ e $`P\hat OF`$ são agudos, os pés estão nos lados. Os triângulos $`POE`$ e $`POF`$ têm $`\overline{OP}`$ comum, ângulos retos em $`E`$ e $`F`$ e $`P\hat OE\equiv P\hat OF`$. Por LAA, são congruentes, e $`PE=PF`$.
10. Seja $`D`$ com $`A`$ entre $`B`$ e $`D`$. Pelo Corolário 3, $`D\hat AC=\hat B+\hat C=2\hat C`$. Se $`\overrightarrow{AE}`$ é a bissetriz de $`D\hat AC`$, então $`E\hat AC=\hat C=A\hat CB`$. Os pontos $`E`$ e $`B`$ estão em lados opostos de $`\overleftrightarrow{AC}`$, então esses ângulos são alternos internos. Pelo Teorema 1, $`\overleftrightarrow{AE}\parallel\overleftrightarrow{BC}`$. O outro externo de vértice $`A`$ é oposto pelo vértice a este e tem a bissetriz na mesma reta.
11. Como $`AM=MB=MC`$, os triângulos $`ABM`$ e $`ACM`$ são isósceles. Logo $`B\hat AM=\hat B`$ e $`C\hat AM=\hat C`$. Somando, $`\hat A=\hat B+\hat C`$. Como $`\hat A+\hat B+\hat C=180^\circ`$, temos $`2\hat A=180^\circ`$ e $`\hat A=90^\circ`$.
12. Os triângulos $`BHC`$ e $`CKB`$ são retângulos em $`H`$ e $`K`$, têm a hipotenusa $`\overline{BC}`$ comum e os catetos $`BH=CK`$. Por hipotenusa-cateto, $`BHC\equiv CKB`$. Logo $`H\hat CB\equiv K\hat BC`$, isto é, $`\hat C\equiv\hat B`$. Pela Proposição 2 da Aula 3, $`AB=AC`$.

</details>

## No computador

[`aula05.py`](aula05.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 4](../aula-04-angulos-externos) | [Início](../README.md) | [Aula 6](../aula-06-poligonos)
