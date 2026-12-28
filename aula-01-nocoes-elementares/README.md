# Aula 1 – Noções elementares

**Conteúdo:** elementos primitivos, axiomas de incidência, de ordem e de separação do plano, posições relativas de retas, segmento, semirreta, semiplano, ângulo e interior de um ângulo.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- explicar por que uma teoria precisa de elementos primitivos e de axiomas;
- enunciar e usar os axiomas de incidência, de ordem e de separação do plano;
- distinguir reta, semirreta e segmento, e usar a notação correta;
- decidir se dois pontos estão no mesmo semiplano e se um ponto está no interior de um ângulo;
- escrever demonstrações curtas usando apenas os axiomas.

## 1. Como se constrói a Geometria

A palavra *geometria* vem do grego: *geo* (terra) e *metrein* (medir). As primeiras regras surgiram de problemas práticos, como demarcar terrenos. Por volta de 300 a.C., Euclides organizou esse conhecimento em *Os Elementos*: a partir de poucas afirmações iniciais, todas as outras são deduzidas. É o **método dedutivo**.

### 1.1 Elementos primitivos

Definir é explicar um termo usando outros, já conhecidos. Se todo termo exigisse uma definição, o processo não teria fim ou andaria em círculo: "reta é uma linha que não é curva" e "curva é uma linha que não é reta" não explicam nada.

Por isso, alguns termos ficam **sem definição**. Na Geometria plana, são o **ponto**, a **reta** e o **plano**. O significado deles é dado pelas propriedades que os axiomas estabelecem.

Esses objetos são modelos ideais. Um grão de areia sugere um ponto, mas tem volume. Um fio esticado sugere uma reta, mas tem espessura e termina.

| Objeto | Notação |
|---|---|
| Pontos | letras maiúsculas: $`A,B,C,\dots`$ |
| Retas | letras minúsculas: $`r,s,t,\dots`$ |
| Planos | letras gregas: $`\alpha,\beta,\gamma,\dots`$ |
| Ponto $`A`$ pertence à reta $`r`$ | $`A\in r`$ |
| Reta $`r`$ contida no plano $`\alpha`$ | $`r\subset\alpha`$ |

Tratamos retas e planos como **conjuntos de pontos**. Por isso usamos $`\in`$ entre ponto e reta, e $`\subset`$ entre reta e plano.

### 1.2 Axiomas, definições e teoremas

- **Axioma** (ou postulado): afirmação aceita sem demonstração.
- **Definição:** dá nome a um objeto ou a uma propriedade.
- **Teorema** (ou proposição): afirmação que se demonstra a partir de axiomas, definições e teoremas anteriores.

### 1.3 Por que não basta olhar a figura

![Duas ilusões de óptica](figura-1.png)

À esquerda, os dois segmentos horizontais têm a mesma medida, embora o de baixo pareça maior. À direita, o vertical e o horizontal também têm a mesma medida. Uma figura ajuda a ter ideias, mas **não prova nada**. Só a dedução garante o resultado.

## 2. Axiomas de incidência

> **I1.** No plano existem infinitos pontos.
>
> **I2.** Por dois pontos distintos passa uma única reta.
>
> **I3.** Dada uma reta, existem infinitos pontos que pertencem a ela e infinitos pontos que não pertencem a ela.

A reta que passa por $`A`$ e $`B`$ é indicada por $`\overleftrightarrow{AB}`$. O axioma I2 contém duas afirmações: a reta **existe** e é **única**.

**Pontos colineares** são pontos contidos em uma mesma reta. Dois pontos são sempre colineares. Três pontos podem ser ou não.

### Proposição 1

*Duas retas distintas têm no máximo um ponto em comum.*

**Demonstração.** Suponha que as retas distintas $`r`$ e $`s`$ tenham dois pontos distintos em comum, $`A`$ e $`B`$. Pelo axioma I2, só uma reta passa por $`A`$ e $`B`$. Logo $`r=s`$, uma contradição. $`\blacksquare`$

Essa é uma **demonstração por absurdo**: supõe-se o contrário do que se quer provar e chega-se a uma contradição.

### Posições relativas de duas retas no plano

Pela Proposição 1, só há três casos:

| Posição | Pontos em comum |
|---|---|
| Paralelas | nenhum |
| Concorrentes | exatamente um |
| Coincidentes | todos (são a mesma reta) |

### Proposição 2

*Por qualquer ponto do plano passam infinitas retas.*

**Demonstração.** Seja $`P`$ um ponto.

1. *Existe uma reta que não passa por $`P`$.* Por I1, existe $`Q\ne P`$. Por I3, existe $`R\notin\overleftrightarrow{PQ}`$. A reta $`t=\overleftrightarrow{QR}`$ não contém $`P`$: se contivesse, $`t`$ e $`\overleftrightarrow{PQ}`$ teriam em comum $`P`$ e $`Q`$, seriam iguais por I2, e $`R`$ estaria em $`\overleftrightarrow{PQ}`$.
2. *Cada ponto de $`t`$ dá uma reta diferente por $`P`$.* Sejam $`X`$ e $`Y`$ pontos distintos de $`t`$. Se $`\overleftrightarrow{PX}=\overleftrightarrow{PY}`$, essa reta conteria $`X`$ e $`Y`$ e seria igual a $`t`$, por I2. Mas $`P\notin t`$.
3. Por I3, $`t`$ tem infinitos pontos. Logo, há infinitas retas por $`P`$. $`\blacksquare`$

## 3. Axiomas de ordem

A relação "**estar entre**" só faz sentido para pontos **distintos e colineares**.

> **O1.** Dados três pontos colineares e distintos dois a dois, um deles, e apenas um, está entre os outros dois.
>
> **O2.** Dados dois pontos distintos $`A`$ e $`B`$, existe um ponto $`C`$ entre $`A`$ e $`B`$ e existe um ponto $`D`$ tal que $`A`$ está entre $`D`$ e $`B`$.

Dizer que "$`B`$ está entre $`A`$ e $`C`$" é o mesmo que dizer que "$`B`$ está entre $`C`$ e $`A`$".

O axioma O1 exclui, por exemplo, o círculo: em uma linha fechada, não faz sentido dizer qual de três pontos está entre os outros dois. O axioma O2 diz que a reta não tem "buracos" entre dois pontos e nunca termina.

**Consequência.** Entre dois pontos distintos $`A`$ e $`B`$ existem infinitos pontos. Por O2, há $`C_1`$ entre $`A`$ e $`B`$, depois $`C_2`$ entre $`A`$ e $`C_1`$, depois $`C_3`$ entre $`A`$ e $`C_2`$, e assim por diante. (Usamos aqui, sem demonstrar, que um ponto entre $`A`$ e $`C_1`$ também está entre $`A`$ e $`B`$ e é diferente de $`C_1`$.)

### Definição (segmento de reta)

O **segmento** $`\overline{AB}`$ é o conjunto formado por $`A`$, por $`B`$ e por todos os pontos que estão entre $`A`$ e $`B`$. Os pontos $`A`$ e $`B`$ são as **extremidades**. Temos $`\overline{AB}=\overline{BA}`$.

### Definição (semirreta)

Um ponto $`A`$ de uma reta $`r`$ separa os demais pontos de $`r`$ em dois lados: dois pontos estão em lados opostos quando $`A`$ está entre eles.

A **semirreta** $`\overrightarrow{AB}`$, com $`B\ne A`$, é formada pela origem $`A`$ e por todos os pontos da reta que estão do mesmo lado que $`B`$. Se $`A`$ está entre $`B`$ e $`C`$, as semirretas $`\overrightarrow{AB}`$ e $`\overrightarrow{AC}`$ são **opostas**.

![Reta, semirreta e segmento](figura-2.png)

| Notação | Objeto | Tem começo? | Tem fim? |
|---|---|---|---|
| $`\overleftrightarrow{AB}`$ | reta | não | não |
| $`\overrightarrow{AB}`$ | semirreta de origem $`A`$ | sim | não |
| $`\overline{AB}`$ | segmento | sim | sim |

**Atenção à ordem das letras.** $`\overleftrightarrow{AB}=\overleftrightarrow{BA}`$ e $`\overline{AB}=\overline{BA}`$, mas $`\overrightarrow{AB}\ne\overrightarrow{BA}`$, pois as origens são diferentes.

## 4. Separação do plano

> **S.** Uma reta $`r`$ separa os pontos do plano que não pertencem a ela em dois conjuntos disjuntos e não vazios, $`\alpha'`$ e $`\alpha''`$, tais que:
>
> - se $`A\in\alpha'`$ e $`B\in\alpha''`$, então $`\overline{AB}`$ intersecta $`r`$;
> - se $`A`$ e $`B`$ estão ambos em $`\alpha'`$, ou ambos em $`\alpha''`$, então $`\overline{AB}`$ não intersecta $`r`$.

### Definição (semiplano)

Os conjuntos $`\alpha'`$ e $`\alpha''`$ são os **semiplanos** determinados por $`r`$. Se $`A`$ e $`B`$ estão no mesmo semiplano, dizemos que estão **do mesmo lado** de $`r`$. Se não, estão **em lados opostos**. Aqui, os pontos de $`r`$ não pertencem a nenhum dos dois semiplanos.

O axioma fornece um **teste**: para saber se dois pontos fora de $`r`$ estão do mesmo lado, verifique se o segmento que os une corta $`r`$.

### Proposição 3

*Se uma reta $`r`$ não passa por nenhum dos três pontos não colineares $`A`$, $`B`$ e $`C`$ e corta $`\overline{AB}`$, então ela corta exatamente um dos segmentos $`\overline{AC}`$ e $`\overline{BC}`$.*

**Demonstração.** Como $`r`$ corta $`\overline{AB}`$, os pontos $`A`$ e $`B`$ estão em lados opostos de $`r`$. O ponto $`C`$ não está em $`r`$, então está em um dos dois lados.

- Se $`C`$ está do lado de $`A`$, então $`r`$ não corta $`\overline{AC}`$ e corta $`\overline{BC}`$.
- Se $`C`$ está do lado de $`B`$, então $`r`$ corta $`\overline{AC}`$ e não corta $`\overline{BC}`$. $`\blacksquare`$

Em outras palavras: uma reta que entra em um triângulo por um lado, sem passar por vértices, sai por exatamente um dos outros dois. Esse fato é conhecido como **propriedade de Pasch**.

## 5. Ângulos

### Definição (ângulo)

**Ângulo** é a figura formada por duas semirretas distintas, não opostas, de mesma origem. A origem é o **vértice**, e as semirretas são os **lados**.

O ângulo de lados $`\overrightarrow{AB}`$ e $`\overrightarrow{AC}`$ é indicado por $`B\hat AC`$, com o vértice no meio. Se não houver dúvida, escreve-se apenas $`\hat A`$. Temos $`B\hat AC=C\hat AB`$.

*Observação.* Esta definição, a mesma da apostila de referência, exclui o "ângulo nulo" e o "ângulo raso". Outros livros os incluem. Confira sempre a convenção usada.

### Definição (interior de um ângulo)

O **interior** de $`B\hat AC`$ é a interseção de dois semiplanos:

- o determinado por $`\overleftrightarrow{AB}`$ que contém $`C`$;
- o determinado por $`\overleftrightarrow{AC}`$ que contém $`B`$.

![Semiplanos e interior de um ângulo](figura-3.png)

Os lados do ângulo não pertencem ao interior.

### Conjuntos convexos

Um conjunto é **convexo** se, para quaisquer dois de seus pontos, o segmento que os une está contido nele.

### Proposição 4

*Todo semiplano é convexo, e o interior de todo ângulo é convexo.*

**Demonstração.** Sejam $`A`$ e $`B`$ no semiplano $`\alpha'`$ de $`r`$, e $`X`$ um ponto entre $`A`$ e $`B`$. Pelo axioma S, $`\overline{AB}`$ não corta $`r`$, então $`X\notin r`$. Se $`X`$ estivesse em $`\alpha''`$, o segmento $`\overline{AX}`$ cortaria $`r`$. Como $`\overline{AX}\subset\overline{AB}`$, teríamos uma contradição. Logo $`X\in\alpha'`$.

Sejam agora $`P`$ e $`Q`$ no interior de um ângulo. Eles pertencem aos dois semiplanos que o definem. Como cada semiplano é convexo, $`\overline{PQ}`$ está contido nos dois e, portanto, na interseção. $`\blacksquare`$

## 6. Exemplos resolvidos

**Exemplo 1 (quantas retas?).** Quatro pontos distintos do plano determinam quantas retas?

Depende da posição:

- os quatro colineares: 1 reta;
- exatamente três colineares: a reta dos três e mais uma do quarto ponto a cada um deles, isto é, $`1+3=4`$ retas;
- três quaisquer não colineares: uma reta para cada par, $`\binom42=6`$ retas.

A pergunta "quantas retas?" só tem resposta única quando se conhece a posição dos pontos.

**Exemplo 2 (ordem).** Em uma reta, $`B`$ está entre $`A`$ e $`C`$, e $`C`$ está entre $`B`$ e $`D`$. Liste os segmentos com extremidades nesses pontos.

A ordem na reta é $`A`$, $`B`$, $`C`$, $`D`$. Cada par de pontos dá um segmento: $`\overline{AB}`$, $`\overline{AC}`$, $`\overline{AD}`$, $`\overline{BC}`$, $`\overline{BD}`$, $`\overline{CD}`$. São $`\binom42=6`$.

**Exemplo 3 (operações com semirretas).** Sejam $`A\neq B`$. Então:

- $`\overrightarrow{AB}\cap\overrightarrow{BA}=\overline{AB}`$, pois os pontos comuns são $`A`$, $`B`$ e os que estão entre eles;
- $`\overrightarrow{AB}\cup\overrightarrow{BA}=\overleftrightarrow{AB}`$, pois todo ponto da reta está em pelo menos uma das duas.

**Exemplo 4 (segmentos que não se cortam).** Se $`\overline{AB}\cap\overline{CD}=\varnothing`$, as retas $`\overleftrightarrow{AB}`$ e $`\overleftrightarrow{CD}`$ são paralelas?

Não necessariamente. Em coordenadas, tome $`A=(0,0)`$, $`B=(2,0)`$, $`C=(4,1)`$ e $`D=(4,3)`$. Os segmentos não têm ponto comum, mas as retas se cortam em $`(4,0)`$. Também pode ocorrer $`\overleftrightarrow{AB}=\overleftrightarrow{CD}`$, com dois segmentos separados na mesma reta.

**Exemplo 5 (colinearidade e ordem em coordenadas).** Verifique se $`A=(1,2)`$, $`B=(3,6)`$ e $`C=(-1,-2)`$ são colineares e diga qual está entre os outros dois.

Os três satisfazem $`y=2x`$, logo são colineares. As abscissas em ordem são $`-1<1<3`$. Portanto $`A`$ está entre $`C`$ e $`B`$.

**Exemplo 6 (semiplanos em coordenadas).** Seja $`r`$ a reta $`2x-y+1=0`$. Os pontos $`P=(0,0)`$, $`Q=(1,5)`$ e $`R=(3,2)`$ estão de que lados de $`r`$?

O sinal de $`f(x,y)=2x-y+1`$ identifica o semiplano: $`f(P)=1`$, $`f(Q)=-2`$ e $`f(R)=5`$. Então $`P`$ e $`R`$ estão do mesmo lado, e $`Q`$ está do lado oposto. O segmento $`\overline{PQ}`$ corta $`r`$: em $`(t,5t)`$, a equação $`2t-5t+1=0`$ dá $`t=\frac13`$, isto é, o ponto $`\left(\frac13,\frac53\right)`$.

**Exemplo 7 (interior de um ângulo).** Sejam $`A=(0,0)`$, $`B=(4,0)`$ e $`C=(1,3)`$. Os pontos $`D=(2,1)`$ e $`E=(-1,2)`$ estão no interior de $`B\hat AC`$?

- $`\overleftrightarrow{AB}`$ é $`y=0`$, e $`C`$ está no lado $`y>0`$.
- $`\overleftrightarrow{AC}`$ é $`3x-y=0`$, e $`B`$ está no lado $`3x-y>0`$.

Para $`D`$: $`1>0`$ e $`3\cdot2-1=5>0`$. Está no interior. Para $`E`$: $`2>0`$, mas $`3\cdot(-1)-2=-5<0`$. Não está.

**Exemplo 8 (regiões do plano).** Quatro retas, duas a duas concorrentes e sem três passando pelo mesmo ponto, dividem o plano em quantas regiões?

Com zero retas há 1 região. A $`k`$-ésima reta corta as $`k-1`$ anteriores em $`k-1`$ pontos e fica dividida em $`k`$ partes. Cada parte divide uma região em duas, o que acrescenta $`k`$ regiões. O total é $`1+1+2+3+4=11`$. Em geral, com $`n`$ retas:

```math
R(n)=1+\frac{n(n+1)}2 .
```

## 7. Erros comuns

- **Concluir pela figura.** "Parece paralela" ou "parece maior" não é argumento.
- **Confundir $`\in`$ e $`\subset`$.** Escreve-se $`A\in r`$ e $`\overline{AB}\subset r`$.
- **Supor que três pontos são sempre colineares**, ou que nunca são. Leia a hipótese.
- **Trocar a ordem em $`\overrightarrow{AB}`$.** A primeira letra é a origem.
- **Dizer que segmentos que não se cortam são paralelos.** Veja o Exemplo 4.
- **Colocar o vértice fora do meio.** Em $`B\hat AC`$, o vértice é $`A`$.

## 8. Resumo

- Ponto, reta e plano são elementos primitivos: não têm definição.
- Axiomas são aceitos; teoremas são demonstrados.
- Dois pontos distintos determinam uma única reta. Por isso, retas distintas têm no máximo um ponto em comum.
- De três pontos distintos de uma reta, exatamente um está entre os outros dois.
- Uma reta separa o plano em dois semiplanos. O segmento que une dois pontos fora dela corta a reta somente se eles estão em lados opostos.
- O interior de um ângulo é a interseção de dois semiplanos e é convexo.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) por um ponto passam infinitas retas;  
   (b) por três pontos distintos passa sempre uma reta;  
   (c) quatro pontos distintos determinam sempre seis retas;  
   (d) duas retas com dois pontos distintos em comum são coincidentes;  
   (e) se $`B`$ está entre $`A`$ e $`C`$, então $`B`$ está entre $`C`$ e $`A`$;  
   (f) $`\overrightarrow{AB}=\overrightarrow{BA}`$.
2. Marcam-se 5 pontos distintos em uma reta. Quantos segmentos têm extremidades nesses pontos? Quantas semirretas da reta têm origem em um deles?
3. Os pontos $`A`$, $`B`$, $`C`$ e $`D`$ estão nessa ordem em uma reta. Determine:  
   (a) $`\overrightarrow{AB}\cap\overrightarrow{DC}`$;  
   (b) $`\overrightarrow{BD}\cap\overrightarrow{CA}`$;  
   (c) $`\overrightarrow{BA}\cap\overrightarrow{CD}`$.
4. Quais são os possíveis números de pontos de interseção de três retas distintas do plano? Faça um desenho para cada caso.

**Nível 2: aplicação**

5. Cinco pontos do plano são tais que exatamente três deles são colineares, e não há outro trio colinear. Quantas retas eles determinam?
6. Seja $`r`$ a reta $`x+2y-4=0`$. Considere $`A=(0,0)`$, $`B=(6,1)`$, $`C=(2,3)`$ e $`D=(1,1)`$. Quais dos seis segmentos determinados por esses pontos cortam $`r`$? Em que ponto $`\overline{AC}`$ corta $`r`$?
7. Sejam $`A=(1,1)`$, $`B=(5,1)`$ e $`C=(1,4)`$. Decida se $`P=(3,2)`$, $`Q=(0,3)`$ e $`R=(3,1)`$ estão no interior de $`B\hat AC`$.
8. Seis retas são duas a duas concorrentes, sem três passando pelo mesmo ponto. Quantos são os pontos de interseção? Em quantas regiões o plano fica dividido?

**Nível 3: demonstração**

9. As retas $`r`$ e $`s`$ são concorrentes em $`A`$. Os pontos $`B`$ e $`C`$ pertencem a $`r`$ e estão em lados opostos de $`s`$. Prove que $`A`$ está entre $`B`$ e $`C`$.
10. Os pontos $`D`$ e $`E`$ estão em lados opostos da reta $`r`$. Prove que as retas $`\overleftrightarrow{DE}`$ e $`r`$ são concorrentes.
11. Uma reta pode cortar os três lados de um triângulo sem passar por nenhum vértice? Justifique.
12. Prove que a interseção de dois conjuntos convexos é convexa. A união de dois conjuntos convexos é sempre convexa?

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Verdadeira: Proposição 2. (b) Falsa: os pontos podem não ser colineares. (c) Falsa: podem ser 1, 4 ou 6, como no Exemplo 1. (d) Verdadeira: axioma I2. (e) Verdadeira: as duas frases têm o mesmo significado. (f) Falsa: as origens são diferentes.
2. Segmentos: $`\binom52=10`$. Semirretas: cada ponto é origem de duas, em um total de 10.
3. (a) $`\overline{AD}`$: a primeira semirreta contém tudo a partir de $`A`$ no sentido de $`D`$, e a segunda, tudo a partir de $`D`$ no sentido de $`A`$. (b) $`\overline{BC}`$. (c) $`\varnothing`$: as semirretas se afastam uma da outra, e $`B\ne C`$.
4. São possíveis 0, 1, 2 ou 3 pontos. Zero: três paralelas. Um: três retas pelo mesmo ponto. Dois: duas paralelas cortadas pela terceira. Três: duas a duas concorrentes, em pontos diferentes. Mais de três é impossível, pois há só três pares de retas, e cada par tem no máximo um ponto comum.
5. São $`\binom52=10`$ pares. Os 3 pares formados pelos pontos colineares dão a mesma reta. Total: $`10-3+1=8`$.
6. Com $`f(x,y)=x+2y-4`$: $`f(A)=-4`$, $`f(B)=4`$, $`f(C)=4`$ e $`f(D)=-1`$. $`A`$ e $`D`$ estão de um lado; $`B`$ e $`C`$, do outro. Cortam $`r`$: $`\overline{AB}`$, $`\overline{AC}`$, $`\overline{DB}`$ e $`\overline{DC}`$. Em $`\overline{AC}`$, o ponto $`(2t,3t)`$ satisfaz $`8t=4`$, logo $`t=\frac12`$ e o ponto é $`\left(1,\frac32\right)`$.
7. $`\overleftrightarrow{AB}`$ é $`y=1`$, com $`C`$ no lado $`y>1`$. $`\overleftrightarrow{AC}`$ é $`x=1`$, com $`B`$ no lado $`x>1`$. $`P`$ está no interior, pois $`2>1`$ e $`3>1`$. $`Q`$ não está, pois $`0<1`$. $`R`$ não está: pertence ao lado $`\overrightarrow{AB}`$, e os lados não fazem parte do interior.
8. Cada par de retas dá um ponto: $`\binom62=15`$. Regiões: $`1+\frac{6\cdot7}2=22`$.
9. Como $`B`$ e $`C`$ estão em lados opostos de $`s`$, o segmento $`\overline{BC}`$ corta $`s`$ em um ponto $`X`$, pelo axioma S. Como $`\overline{BC}\subset r`$, temos $`X\in r\cap s=\{A\}`$, então $`X=A`$. Logo $`A\in\overline{BC}`$. Além disso, $`A\ne B`$ e $`A\ne C`$, pois $`B`$ e $`C`$ não pertencem a $`s`$. Portanto $`A`$ está entre $`B`$ e $`C`$.
10. Pelo axioma S, $`\overline{DE}`$ corta $`r`$, então $`\overleftrightarrow{DE}`$ e $`r`$ têm um ponto em comum. As retas são distintas, pois $`D\notin r`$. Pela Proposição 1, esse ponto comum é único. Logo são concorrentes.
11. Não. Se corta $`\overline{AB}`$ sem passar por vértices, pela Proposição 3 ela corta exatamente um dos outros dois lados. Outro modo de ver: a reta define só dois lados do plano, então dois dos três vértices estão do mesmo lado, e o segmento que os une não é cortado.
12. Sejam $`K`$ e $`L`$ convexos, e $`P,Q\in K\cap L`$. Então $`\overline{PQ}\subset K`$ e $`\overline{PQ}\subset L`$, logo $`\overline{PQ}\subset K\cap L`$. A união pode não ser convexa: tome dois segmentos disjuntos da mesma reta. Um ponto que está entre eles não pertence à união.

</details>

## No computador

[`aula01.py`](aula01.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Início](../README.md) | [Aula 2](../aula-02-congruencia-segmentos-angulos)
