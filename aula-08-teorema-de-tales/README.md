# Aula 8 – Teorema de Tales

**Conteúdo:** feixe de paralelas, princípio arquimediano, teorema de Tales e recíproca nos triângulos, base média do triângulo e do trapézio e divisão de um segmento em partes iguais.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- demonstrar que um feixe de paralelas transporta a igualdade de segmentos de uma transversal para outra;
- acompanhar a demonstração completa do teorema de Tales, inclusive quando a razão não é um número racional;
- calcular segmentos em feixes de paralelas e em triângulos;
- reconhecer retas paralelas a partir de proporções;
- demonstrar e aplicar as propriedades da base média.

**Notação.** A razão entre dois segmentos é a razão entre suas medidas: $`\frac{AB}{CD}`$ é um número. Ela não depende da unidade usada.

## 1. Feixe de paralelas

### Definição (feixe de paralelas)

Um **feixe de paralelas** é um conjunto de duas ou mais retas de um plano, paralelas duas a duas. Uma reta que corta uma delas corta todas, e chama-se **transversal** do feixe.

*Por que corta todas?* Se uma reta $`t`$ corta $`m`$ e não cortasse $`n`$, com $`m\parallel n`$, seria paralela a $`n`$. Pelo ponto de encontro de $`t`$ e $`m`$ passariam duas paralelas a $`n`$, contra o axioma das paralelas (Aula 5).

Outro fato que usaremos: **a ordem se conserva**. Se $`B`$ está entre $`A`$ e $`C`$ em uma transversal, a reta do feixe que passa por $`B`$ deixa as outras duas em lados opostos. Então os pontos correspondentes na outra transversal estão na mesma ordem.

### Proposição 1

*Sejam $`r`$, $`m`$ e $`n`$ paralelas, cortadas por uma transversal $`s`$ em $`A`$, $`B`$ e $`C`$, e por uma transversal $`t`$ em $`E`$, $`F`$ e $`G`$. Se $`AB=BC`$, então $`EF=FG`$.*

**Demonstração.** Trace por $`E`$ e por $`F`$ as paralelas a $`s`$. A primeira corta $`m`$ em $`H`$. A segunda corta $`n`$ em $`L`$.

Em $`ABHE`$, os lados opostos são paralelos, então ele é um paralelogramo e $`EH=AB`$. Do mesmo modo, em $`BCLF`$, $`FL=BC`$. (Se $`E=A`$, então $`H=B`$, e $`EH=AB`$ de imediato. O mesmo vale se $`F=B`$.) Logo $`EH=FL`$.

*Primeiro caso:* $`t\parallel s`$. Então $`H=F`$ e $`L=G`$, e $`EF=EH=FL=FG`$.

*Segundo caso:* $`t`$ não é paralela a $`s`$. Compare os triângulos $`EHF`$ e $`FLG`$:

- $`EH=FL`$, como vimos;
- $`H\hat EF\equiv L\hat FG`$, correspondentes nas paralelas $`\overleftrightarrow{EH}`$ e $`\overleftrightarrow{FL}`$, com a transversal $`t`$;
- $`E\hat FH\equiv F\hat GL`$, correspondentes nas paralelas $`m`$ e $`n`$, com a transversal $`t`$.

Por LAA, $`EHF\equiv FLG`$, e $`EF=FG`$. $`\blacksquare`$

### Corolário 1

*Se um feixe de paralelas determina, em uma transversal, segmentos consecutivos congruentes, determina segmentos consecutivos congruentes em qualquer outra transversal.*

**Demonstração.** Aplique a Proposição 1 a cada três retas consecutivas do feixe. $`\blacksquare`$

**Atenção.** Os segmentos de $`t`$ são congruentes **entre si**, mas não, em geral, aos de $`s`$.

![A proposição 1 e um feixe com partes iguais](figura-1.png)

## 2. Duas ferramentas sobre números

A demonstração do teorema de Tales precisa de uma ideia nova: provar que dois números são iguais mostrando que a diferença entre eles é menor que **qualquer** número positivo.

**Princípio arquimediano.** *Dado um número real $`x`$, existe um número natural $`n`$ com $`n>x`$.* É uma propriedade dos números reais, que aceitaremos.

Consequência: dados $`U>0`$ e $`d\ge0`$, existe um natural $`k`$ com $`kU\le d<(k+1)U`$. Basta tomar o maior $`k`$ tal que $`kU\le d`$. Em outras palavras, qualquer comprimento pode ser "medido por falta" com a unidade $`U`$.

### Lema 1

*Se $`\delta\ge0`$ e $`\delta<\frac1n`$ para todo natural $`n\ge1`$, então $`\delta=0`$.*

**Demonstração.** Se fosse $`\delta>0`$, existiria um natural $`n>\frac1\delta`$. Então $`\frac1n<\delta`$, contra a hipótese. $`\blacksquare`$

## 3. O teorema de Tales

### Teorema 1 (Tales)

*Três paralelas cortam uma transversal $`s`$ em $`A`$, $`B`$ e $`C`$, com $`B`$ entre $`A`$ e $`C`$, e uma transversal $`t`$ em $`E`$, $`F`$ e $`G`$, respectivamente. Então*

```math
\frac{AB}{BC}=\frac{EF}{FG}.
```

**Demonstração.** *Passo 1: outra forma da igualdade.* Como $`AC=AB+BC`$ e $`EG=EF+FG`$,

```math
\frac{AC}{AB}=1+\frac{BC}{AB},\qquad\frac{EG}{EF}=1+\frac{FG}{EF}.
```

Então basta provar que $`\frac{AC}{AB}=\frac{EG}{EF}`$.

*Passo 2: subdividir.* Fixe um natural $`n\ge1`$ e divida $`\overline{AB}`$ em $`n`$ partes de medida $`U=\frac{AB}n`$. Continue marcando pontos na semirreta $`\overrightarrow{AB}`$, à distância $`U`$ um do outro: $`P_0=A`$, $`P_1`$, ..., $`P_n=B`$, $`P_{n+1}`$, ... Seja $`k`$ o natural com

```math
kU\le AC<(k+1)U .
```

Então $`C`$ coincide com $`P_k`$ ou está entre $`P_k`$ e $`P_{k+1}`$.

Trace, por todos esses pontos, paralelas às retas dadas. Elas cortam $`t`$ em $`Q_0=E`$, $`Q_1`$, ..., $`Q_n=F`$, ... Pelo Corolário 1, os segmentos consecutivos em $`t`$ têm todos a mesma medida $`V`$. Logo $`EF=nV`$. Como a ordem se conserva, $`G`$ coincide com $`Q_k`$ ou está entre $`Q_k`$ e $`Q_{k+1}`$:

```math
kV\le EG<(k+1)V .
```

*Passo 3: comparar.* Divida a primeira desigualdade por $`AB=nU`$ e a segunda por $`EF=nV`$:

```math
\frac kn\le\frac{AC}{AB}<\frac{k+1}n,\qquad\frac kn\le\frac{EG}{EF}<\frac{k+1}n .
```

As duas razões estão no mesmo intervalo, de comprimento $`\frac1n`$. Logo

```math
\left|\frac{AC}{AB}-\frac{EG}{EF}\right|<\frac1n .
```

*Passo 4: concluir.* O lado esquerdo não depende de $`n`$, e a desigualdade vale para todo $`n\ge1`$. Pelo Lema 1, ele é zero. $`\blacksquare`$

![A ideia da demonstração, com n = 4](figura-2.png)

**Por que tanto trabalho?** Se existe um $`U`$ que cabe um número **inteiro** de vezes em $`\overline{AB}`$ e em $`\overline{AC}`$, o Corolário 1 resolve sozinho. Mas há segmentos para os quais nenhum $`U`$ serve, por menor que seja. Eles são chamados **incomensuráveis**, e veremos um exemplo na Aula 11: o lado e a diagonal de um quadrado. O passo 4 cobre esse caso.

**Outras formas.** Da mesma proporção saem

```math
\frac{AB}{AC}=\frac{EF}{EG},\qquad\frac{BC}{AC}=\frac{FG}{EG},\qquad\frac{AB}{EF}=\frac{BC}{FG}=\frac{AC}{EG}.
```

A última diz que todos os segmentos de $`s`$ são multiplicados pelo **mesmo fator** ao passar para $`t`$. Por isso o teorema vale também para feixes com mais de três retas.

### Corolário 2 (Tales no triângulo)

*Em um triângulo $`ABC`$, sejam $`D`$ em $`\overline{AB}`$ e $`E`$ em $`\overline{AC}`$, diferentes dos vértices. Se $`\overleftrightarrow{DE}\parallel\overleftrightarrow{BC}`$, então*

```math
\frac{AD}{DB}=\frac{AE}{EC}\qquad\text{e}\qquad\frac{AD}{AB}=\frac{AE}{AC}.
```

**Demonstração.** Trace por $`A`$ a paralela a $`\overleftrightarrow{BC}`$. Ela, $`\overleftrightarrow{DE}`$ e $`\overleftrightarrow{BC}`$ formam um feixe, cortado pelas transversais $`\overleftrightarrow{AB}`$ e $`\overleftrightarrow{AC}`$. $`\blacksquare`$

## 4. A recíproca no triângulo

### Teorema 2

*Em um triângulo $`ABC`$, sejam $`D`$ em $`\overline{AB}`$ e $`E`$ em $`\overline{AC}`$, diferentes dos vértices. Se $`\frac{AD}{AB}=\frac{AE}{AC}`$, então $`\overleftrightarrow{DE}\parallel\overleftrightarrow{BC}`$.*

**Demonstração.** Trace por $`D`$ a paralela a $`\overleftrightarrow{BC}`$. Ela corta $`\overleftrightarrow{AC}`$ em um ponto $`E'`$. Como $`D`$ está entre $`A`$ e $`B`$ e a ordem se conserva, $`E'`$ está entre $`A`$ e $`C`$. Pelo Corolário 2, $`\frac{AE'}{AC}=\frac{AD}{AB}=\frac{AE}{AC}`$. Logo $`AE'=AE`$. Como $`E`$ e $`E'`$ estão na mesma semirreta de origem $`A`$, $`E'=E`$. $`\blacksquare`$

A hipótese pode ser trocada por $`\frac{AD}{DB}=\frac{AE}{EC}`$: somando 1 às razões invertidas, obtém-se a forma do enunciado.

## 5. Base média

### Definição (base média)

A **base média** de um triângulo é o segmento que une os pontos médios de dois lados. A **base média** de um trapézio é o segmento que une os pontos médios dos lados não paralelos.

### Proposição 2 (base média do triângulo)

*Se $`M`$ e $`N`$ são os pontos médios de $`\overline{AB}`$ e $`\overline{AC}`$, então $`\overline{MN}\parallel\overline{BC}`$ e $`MN=\frac{BC}2`$.*

**Demonstração.** $`\frac{AM}{AB}=\frac{AN}{AC}=\frac12`$. Pelo Teorema 2, $`\overline{MN}\parallel\overline{BC}`$.

Trace por $`N`$ a paralela a $`\overleftrightarrow{AB}`$, que corta $`\overline{BC}`$ em $`P`$. Pelo Corolário 2, com o vértice $`C`$, $`\frac{CP}{CB}=\frac{CN}{CA}=\frac12`$. Logo $`P`$ é o ponto médio de $`\overline{BC}`$. O quadrilátero $`MBPN`$ tem os lados opostos paralelos, então é um paralelogramo, e $`MN=BP=\frac{BC}2`$. $`\blacksquare`$

### Corolário 3

*A reta que passa pelo ponto médio de um lado de um triângulo e é paralela a um segundo lado corta o terceiro lado no ponto médio.*

**Demonstração.** Pelo Corolário 2, ela divide o terceiro lado na mesma razão, $`\frac12`$. $`\blacksquare`$

### Proposição 3 (base média do trapézio)

*Em um trapézio de bases $`\overline{AB}`$ e $`\overline{CD}`$, a base média $`\overline{MN}`$ é paralela às bases, e*

```math
MN=\frac{AB+CD}2 .
```

**Demonstração.** Seja $`ABCD`$ o trapézio, com $`M`$ ponto médio de $`\overline{AD}`$ e $`N`$ ponto médio de $`\overline{BC}`$. Trace a diagonal $`\overline{AC}`$, e seja $`P`$ o seu ponto médio.

No triângulo $`ADC`$, $`\overline{MP}`$ é base média: $`\overline{MP}\parallel\overline{CD}`$ e $`MP=\frac{CD}2`$. No triângulo $`ABC`$, $`\overline{PN}`$ é base média: $`\overline{PN}\parallel\overline{AB}`$ e $`PN=\frac{AB}2`$.

Como $`\overline{AB}\parallel\overline{CD}`$, as retas $`\overleftrightarrow{MP}`$ e $`\overleftrightarrow{PN}`$ são paralelas à mesma reta e passam por $`P`$. Pela unicidade da paralela, são a mesma reta. Os pontos $`M`$ e $`N`$ estão em lados opostos de $`\overleftrightarrow{AC}`$, então $`P`$ está entre eles. Logo $`MN=MP+PN`$. $`\blacksquare`$

![Bases médias do triângulo e do trapézio](figura-3.png)

## 6. Dividir um segmento em partes iguais

**Construção com régua e compasso.** Para dividir $`\overline{AB}`$ em $`n`$ partes congruentes:

1. trace uma semirreta de origem $`A`$, fora da reta $`\overleftrightarrow{AB}`$;
2. com uma abertura qualquer do compasso, marque nela $`n`$ segmentos consecutivos congruentes, a partir de $`A`$. Seja $`D_n`$ o último ponto;
3. ligue $`D_n`$ a $`B`$;
4. pelos outros pontos marcados, trace paralelas a $`\overleftrightarrow{D_nB}`$.

Pelo Corolário 1, essas paralelas dividem $`\overline{AB}`$ em $`n`$ partes congruentes. A abertura escolhida no passo 2 não importa.

Para dividir em uma razão dada, como $`2:3`$, marque cinco partes na semirreta e use só a paralela pelo segundo ponto.

![Um segmento dividido em cinco partes](figura-4.png)

## 7. Exemplos resolvidos

**Exemplo 1 (feixe).** Três paralelas determinam em uma transversal $`AB=4`$ e $`BC=6`$. Na outra, $`EF=5`$. Calcule $`FG`$.

$`\frac46=\frac5{FG}`$ dá $`FG=\frac{30}4=7{,}5`$.

**Exemplo 2 (com incógnita).** Em um feixe, $`AB=x`$, $`BC=x+2`$, $`EF=6`$ e $`FG=9`$. Calcule $`x`$.

$`\frac x{x+2}=\frac69=\frac23`$. Então $`3x=2x+4`$ e $`x=4`$.

**Exemplo 3 (triângulo).** Em $`ABC`$, $`D\in\overline{AB}`$, $`E\in\overline{AC}`$ e $`\overline{DE}\parallel\overline{BC}`$. Se $`AD=3`$, $`DB=5`$ e $`AC=12`$, calcule $`AE`$ e $`EC`$.

$`\frac{AE}{12}=\frac{AD}{AB}=\frac38`$. $`AE=4{,}5`$ e $`EC=7{,}5`$.

**Exemplo 4 (são paralelas?).** Em $`ABC`$, $`AD=4`$, $`DB=6`$, $`AE=5`$ e $`EC=7{,}5`$, com $`D\in\overline{AB}`$ e $`E\in\overline{AC}`$. As retas $`\overleftrightarrow{DE}`$ e $`\overleftrightarrow{BC}`$ são paralelas?

$`\frac{AD}{AB}=\frac4{10}`$ e $`\frac{AE}{AC}=\frac5{12{,}5}=\frac4{10}`$. Sim, pelo Teorema 2.

**Exemplo 5 (terrenos).** Três lotes vizinhos têm divisas paralelas entre si e dão frente para duas ruas. Na rua 1, as frentes medem 20 m, 30 m e 25 m. Na rua 2, as três juntas medem 90 m. Quanto mede cada frente na rua 2?

O total na rua 1 é 75 m. O fator é $`\frac{90}{75}=1{,}2`$. As frentes medem 24 m, 36 m e 30 m.

**Exemplo 6 (triângulo dos pontos médios).** Os lados de um triângulo medem 7, 9 e 12. Qual é o perímetro do triângulo formado pelos pontos médios?

Cada lado é uma base média, metade de um lado do original: $`\frac{7+9+12}2=14`$.

**Exemplo 7 (trapézio).** As bases de um trapézio medem 14 e 8. Calcule a base média e a distância entre os pontos médios das diagonais.

Base média: $`\frac{14+8}2=11`$. Na demonstração da Proposição 3, o ponto médio $`P`$ de uma diagonal está na base média, a $`\frac82=4`$ do ponto $`M`$. Para a outra diagonal, $`\overline{DB}`$, o mesmo raciocínio no triângulo $`ABD`$ dá o ponto médio a $`\frac{14}2=7`$ de $`M`$. A distância é $`7-4=3`$, a semidiferença das bases.

**Exemplo 8 (quadrilátero de pontos médios).** Prove que os pontos médios dos lados de um quadrilátero convexo são vértices de um paralelogramo.

Sejam $`M`$, $`N`$, $`P`$ e $`Q`$ os pontos médios de $`\overline{AB}`$, $`\overline{BC}`$, $`\overline{CD}`$ e $`\overline{DA}`$. Em $`ABC`$, $`\overline{MN}`$ é base média: paralela a $`\overline{AC}`$, com $`MN=\frac{AC}2`$. Em $`ADC`$, $`\overline{QP}`$ também é paralela a $`\overline{AC}`$, com $`QP=\frac{AC}2`$. Os lados $`\overline{MN}`$ e $`\overline{QP}`$ são paralelos e congruentes. Pelo Teorema 4 da Aula 6, $`MNPQ`$ é um paralelogramo.

**Exemplo 9 (o terceiro segmento).** Em $`ABC`$, $`BC=18`$, $`D\in\overline{AB}`$, $`E\in\overline{AC}`$, $`\overline{DE}\parallel\overline{BC}`$ e $`\frac{AD}{AB}=\frac13`$. Calcule $`DE`$.

O Corolário 2 não fala de $`DE`$. Trace por $`E`$ a paralela a $`\overleftrightarrow{AB}`$, que corta $`\overline{BC}`$ em $`F`$. Então $`DBFE`$ é um paralelogramo, e $`DE=BF`$. Com o vértice $`C`$, $`\frac{BF}{BC}=\frac{AE}{AC}=\frac13`$. Logo $`DE=6`$. Na Aula 10, isso será imediato, com a semelhança de triângulos.

## 8. Erros comuns

- **Usar $`\frac{AD}{DB}`$ no lugar de $`\frac{AD}{AB}`$ para calcular $`DE`$.** No Exemplo 9, $`\frac{AD}{DB}=\frac12`$, e o resultado sairia errado.
- **Misturar as ordens.** Se o numerador é o segmento de cima em uma transversal, deve ser o de cima na outra.
- **Concluir que os segmentos são iguais.** O teorema garante **proporção**. A igualdade entre transversais só ocorre quando elas são paralelas ou em casos particulares.
- **Aplicar o teorema sem as paralelas.** Verifique a hipótese antes.
- **Achar que todo segmento que mede metade do terceiro lado é base média.** Ver a Questão 1(e).
- **Tirar a média das bases para outra paralela do trapézio.** Só vale para a que une os pontos médios.

## 9. Resumo

- Um feixe que determina partes iguais em uma transversal determina partes iguais em qualquer outra.
- Tales: $`\frac{AB}{BC}=\frac{EF}{FG}`$. O fator de uma transversal para a outra é o mesmo em todos os segmentos.
- No triângulo, $`\overline{DE}\parallel\overline{BC}`$ se, e somente se, $`\frac{AD}{AB}=\frac{AE}{AC}`$.
- Base média do triângulo: paralela ao terceiro lado e igual à metade dele. Do trapézio: paralela às bases e igual à média delas.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) um feixe de paralelas determina segmentos correspondentes congruentes em duas transversais quaisquer;  
   (b) se $`D\in\overline{AB}`$, $`E\in\overline{AC}`$ e $`\frac{AD}{DB}=\frac{AE}{EC}`$, então $`\overline{DE}\parallel\overline{BC}`$;  
   (c) se $`\overline{DE}\parallel\overline{BC}`$, então $`\frac{DE}{BC}=\frac{AD}{DB}`$;  
   (d) a base média de um trapézio passa pelos pontos médios das diagonais;  
   (e) um segmento com extremidades em dois lados de um triângulo e que mede metade do terceiro lado é base média.
2. Três paralelas determinam $`AB=3`$ e $`BC=4{,}5`$ em uma transversal, e $`EF=4`$ na outra. Calcule $`FG`$.
3. O triângulo dos pontos médios de $`ABC`$ tem perímetro 17. Qual é o perímetro de $`ABC`$?
4. Por que a demonstração do teorema de Tales não pode se limitar ao caso em que existe um segmento que cabe um número inteiro de vezes em $`\overline{AB}`$ e em $`\overline{BC}`$?

**Nível 2: aplicação**

5. Em $`ABC`$, com $`D\in\overline{AB}`$, $`E\in\overline{AC}`$ e $`\overline{DE}\parallel\overline{BC}`$, tem-se $`AD=x+1`$, $`DB=4`$, $`AE=6`$ e $`EC=x+3`$. Calcule $`x`$.
6. A base média de um trapézio mede 10, e uma base tem 4 unidades a mais que a outra. Calcule as bases.
7. Quatro ruas paralelas cortam duas avenidas. Na avenida A, os quarteirões medem 120 m, 180 m e 150 m. Na avenida B, o trecho inteiro mede 540 m. Calcule cada quarteirão da avenida B.
8. As diagonais de um quadrilátero convexo medem 10 e 16. Calcule o perímetro do quadrilátero dos pontos médios dos lados.
9. Em $`ABC`$, $`AB=10`$, $`BC=15`$ e $`CA=20`$. O ponto $`D`$ está em $`\overline{AC}`$, com $`CD=8`$. As paralelas a $`\overline{BC}`$ e a $`\overline{AB}`$ por $`D`$ cortam $`\overline{AB}`$ em $`F`$ e $`\overline{BC}`$ em $`E`$. Calcule os lados do paralelogramo $`FBED`$.

**Nível 3: demonstração**

10. Prove que os pontos médios dos lados de um retângulo são vértices de um losango.
11. No triângulo $`ABC`$, $`M`$ é o ponto médio de $`\overline{BC}`$, $`F`$ é o ponto médio de $`\overline{AB}`$, e a paralela a $`\overline{BC}`$ por $`F`$ corta $`\overline{AM}`$ em $`E`$ e $`\overline{AC}`$ em $`D`$. Prove que $`E`$ é o ponto médio de $`\overline{FD}`$.
12. No paralelogramo $`ABCD`$, $`M`$ é o ponto médio de $`\overline{AB}`$ e $`N`$, o de $`\overline{CD}`$. Prove que $`\overline{DM}`$ e $`\overline{BN}`$ dividem a diagonal $`\overline{AC}`$ em três partes congruentes.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Falsa: são proporcionais. (b) Verdadeira: é a outra forma do Teorema 2. (c) Falsa: a razão correta é $`\frac{AD}{AB}`$, como no Exemplo 9. (d) Verdadeira: na demonstração da Proposição 3, $`P`$ está em $`\overline{MN}`$, e o mesmo vale para a outra diagonal. (e) Falsa. Sejam $`M`$ e $`N`$ os pontos médios de $`\overline{AB}`$ e $`\overline{AC}`$, e $`N'`$ o reflexo de $`N`$ em relação à perpendicular a $`\overleftrightarrow{AC}`$ por $`M`$. Então $`MN'=MN=\frac{BC}2`$. Se $`N'\ne N`$ e $`N'`$ está em $`\overline{AC}`$, como em um triângulo com $`AB=6`$, $`BC=5`$ e $`CA=8`$, o segmento $`\overline{MN'}`$ não é base média.
2. $`FG=\frac{4\cdot4{,}5}3=6`$.
3. Cada lado do original é o dobro: 34.
4. Porque há segmentos incomensuráveis, para os quais não existe essa unidade comum. A demonstração precisa valer para eles, e isso é feito aproximando as razões por $`\frac kn`$ e usando o Lema 1.
5. $`\frac{x+1}4=\frac6{x+3}`$ dá $`x^2+4x-21=0`$, com raízes 3 e $`-7`$. Como $`AD>0`$, $`x=3`$. Conferindo: $`\frac44=\frac66`$.
6. $`\frac{b+(b+4)}2=10`$ dá $`b=8`$. As bases medem 8 e 12.
7. Total na avenida A: 450 m. Fator: $`\frac{540}{450}=1{,}2`$. Quarteirões: 144 m, 216 m e 180 m.
8. Pelo Exemplo 8, dois lados medem 5 e dois medem 8. O perímetro é 26, a soma das diagonais.
9. $`\frac{CE}{CB}=\frac{CD}{CA}=\frac8{20}`$, então $`CE=6`$ e $`BE=9`$. $`\frac{AF}{AB}=\frac{AD}{AC}=\frac{12}{20}`$, então $`AF=6`$ e $`FB=4`$. Os lados medem 9 e 4: $`FD=BE=9`$ e $`DE=FB=4`$.
10. Pelo Exemplo 8, eles formam um paralelogramo cujos lados medem metade das diagonais do retângulo. As diagonais de um retângulo são congruentes (Teorema 5 da Aula 6), então os quatro lados são congruentes.
11. Pelo Corolário 3, em $`ABC`$, $`D`$ é o ponto médio de $`\overline{AC}`$. Também por ele, em $`ABM`$, $`E`$ é o ponto médio de $`\overline{AM}`$. Então $`\overline{FE}`$ é base média de $`ABM`$, e $`\overline{ED}`$, de $`AMC`$: $`FE=\frac{BM}2=\frac{MC}2=ED`$. Como $`E`$ está entre $`F`$ e $`D`$, é o ponto médio.
12. $`\overline{MB}`$ e $`\overline{DN}`$ são paralelos e medem metade de lados opostos do paralelogramo, logo são congruentes. Pelo Teorema 4 da Aula 6, $`MBND`$ é um paralelogramo, e $`\overline{DM}\parallel\overline{BN}`$. Sejam $`X`$ e $`Y`$ os pontos em que $`\overline{DM}`$ e $`\overline{BN}`$ cortam $`\overline{AC}`$. Em $`ABY`$, a reta $`\overleftrightarrow{MX}`$ passa pelo ponto médio de $`\overline{AB}`$ e é paralela a $`\overline{BY}`$. Pelo Corolário 3, $`AX=XY`$. Em $`CDX`$, a reta $`\overleftrightarrow{NY}`$ passa pelo ponto médio de $`\overline{CD}`$ e é paralela a $`\overline{DX}`$, e $`CY=YX`$. Logo $`AX=XY=YC`$.

</details>

## No computador

[`aula08.py`](aula08.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 7](../aula-07-circulos) | [Início](../README.md) | [Aula 9](../aula-09-pontos-notaveis)
