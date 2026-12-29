# Aula 4 – Ângulos externos de um triângulo

**Conteúdo:** bissetriz, ângulos opostos pelo vértice, teorema do ângulo externo, relação entre lados e ângulos de um triângulo, desigualdade triangular e condição de existência.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- definir bissetriz e demonstrar que todo ângulo tem exatamente uma;
- reconhecer ângulos opostos pelo vértice e usar a sua congruência;
- identificar os ângulos externos de um triângulo;
- demonstrar e aplicar o teorema do ângulo externo;
- comparar lados a partir de ângulos, e ângulos a partir de lados;
- usar a desigualdade triangular para decidir se três medidas podem ser lados de um triângulo.

Até aqui, comparamos figuras por **igualdade** (congruência). Nesta aula, passamos às **desigualdades**: qual ângulo é maior, qual lado é maior, qual caminho é mais curto.

## 1. Bissetriz de um ângulo

### Definição (bissetriz)

A **bissetriz** de $`B\hat AC`$ é a semirreta $`\overrightarrow{AD}`$ que divide o ângulo e forma com os lados dois ângulos congruentes: $`B\hat AD\equiv D\hat AC`$.

A bissetriz faz com o ângulo o que o ponto médio faz com o segmento.

### Proposição 1

*Todo ângulo tem uma única bissetriz.*

**Demonstração.** *Existência.* Marque $`B`$ e $`C`$ nos lados do ângulo de vértice $`A`$, com $`AB=AC`$. Seja $`D`$ o ponto médio de $`\overline{BC}`$, que existe pela Proposição 2 da Aula 2. O triângulo $`ABC`$ é isósceles de base $`\overline{BC}`$. Pela Proposição 3 da Aula 3, $`B\hat AD\equiv C\hat AD`$. Como $`D`$ está entre $`B`$ e $`C`$, ele está no interior do ângulo, e $`\overrightarrow{AD}`$ divide $`B\hat AC`$.

*Unicidade.* Se $`\overrightarrow{AE}`$ é bissetriz, então, por M4, $`m(B\hat AC)=2\,m(B\hat AE)`$. Logo $`m(B\hat AE)=\frac12 m(B\hat AC)`$. Além disso, $`E`$ está do mesmo lado de $`\overleftrightarrow{AB}`$ que $`C`$. Por C4, só há uma semirreta nesse semiplano com essa medida. $`\blacksquare`$

**Consequência.** Se $`\overrightarrow{AD}`$ é bissetriz de $`B\hat AC`$, cada parte mede $`\frac12 m(B\hat AC)<90^\circ`$. A bissetriz sempre forma ângulos **agudos** com os lados.

## 2. Ângulos opostos pelo vértice

### Definição

Dois ângulos de mesmo vértice são **opostos pelo vértice** se os lados de um são as semirretas opostas aos lados do outro.

Duas retas que se cortam em $`O`$ formam quatro ângulos e dois pares de opostos pelo vértice.

### Proposição 2

*Ângulos opostos pelo vértice são congruentes.*

**Demonstração.** Sejam $`\overline{AC}`$ e $`\overline{BD}`$ segmentos que se cortam em $`O`$, ponto entre $`A`$ e $`C`$ e entre $`B`$ e $`D`$. Os ângulos $`A\hat OB`$ e $`C\hat OD`$ são, ambos, suplementares adjacentes de $`B\hat OC`$. Pela Proposição 4(b) da Aula 2, são congruentes. $`\blacksquare`$

Esse argumento já apareceu nos Exemplos 5 e 6 da Aula 3. Agora ele tem nome.

![Bissetriz e ângulos opostos pelo vértice](figura-1.png)

## 3. O teorema do ângulo externo

### Definição (ângulo externo)

Um **ângulo externo** do triângulo $`ABC`$ é um ângulo suplementar adjacente a um de seus ângulos internos.

Em outras palavras, ele é formado por um lado do triângulo e pelo prolongamento de outro. Em cada vértice há **dois** ângulos externos, conforme o lado prolongado. Eles são opostos pelo vértice e, portanto, congruentes. O triângulo tem ao todo seis ângulos externos, em três pares.

O ângulo formado pelos **dois** prolongamentos em um vértice não é externo: ele é oposto pelo vértice ao ângulo interno e tem a mesma medida que ele.

Se $`C`$ está entre $`B`$ e $`D`$, o ângulo externo $`A\hat CD`$ tem:

- um interno **adjacente**: $`A\hat CB`$, com $`m(A\hat CD)=180^\circ-m(A\hat CB)`$;
- dois internos **não adjacentes**: $`\hat A`$ e $`\hat B`$.

### Teorema 1 (ângulo externo)

*Todo ângulo externo de um triângulo é maior que cada um dos ângulos internos não adjacentes a ele.*

**Demonstração.** Seja $`D`$ um ponto com $`C`$ entre $`B`$ e $`D`$. Provemos que $`A\hat CD>\hat A`$ e que $`A\hat CD>\hat B`$.

*Comparação com $`\hat A`$.* Seja $`M`$ o ponto médio de $`\overline{AC}`$. Prolongue $`\overline{BM}`$ até o ponto $`E`$, com $`M`$ entre $`B`$ e $`E`$ e $`ME=BM`$. Nos triângulos $`AMB`$ e $`CME`$:

- $`AM=CM`$, pois $`M`$ é ponto médio;
- $`A\hat MB\equiv C\hat ME`$, opostos pelo vértice;
- $`MB=ME`$, por construção.

Por LAL, $`AMB\equiv CME`$. Logo $`\hat A\equiv M\hat CE=A\hat CE`$.

*O ponto $`E`$ está no interior de $`A\hat CD`$.* Dois fatos bastam:

- $`E`$ e $`A`$ estão do mesmo lado de $`\overleftrightarrow{BC}`$, pois ambos estão do mesmo lado que $`M`$: $`M`$ e $`E`$ estão na mesma semirreta de origem $`B`$, e $`M`$ e $`A`$ na mesma semirreta de origem $`C`$;
- $`E`$ e $`D`$ estão do mesmo lado de $`\overleftrightarrow{AC}`$, pois ambos estão do lado oposto ao de $`B`$: $`\overline{BE}`$ corta essa reta em $`M`$, e $`\overline{BD}`$ a corta em $`C`$.

Então $`\overrightarrow{CE}`$ divide $`A\hat CD`$. Por M4,

```math
m(A\hat CD)=m(A\hat CE)+m(E\hat CD)>m(A\hat CE)=m(\hat A).
```

*Comparação com $`\hat B`$.* Seja $`F`$ um ponto com $`C`$ entre $`A`$ e $`F`$. O ângulo $`B\hat CF`$ é o outro externo de vértice $`C`$. Repetindo o argumento, com $`A`$ e $`B`$ em papéis trocados e o ponto médio de $`\overline{BC}`$, obtemos $`B\hat CF>\hat B`$. Como $`B\hat CF\equiv A\hat CD`$, segue que $`A\hat CD>\hat B`$. $`\blacksquare`$

![Ângulos externos e demonstração do teorema](figura-2.png)

**O detalhe que costuma faltar.** A desigualdade depende de $`E`$ estar no interior do ângulo externo. Ver isso no desenho não é demonstrar. Por isso a prova recorre aos semiplanos da Aula 1.

**Notação.** Daqui em diante, quando não houver risco de confusão, $`\hat A`$ indicará tanto o ângulo quanto a sua medida. Escreveremos $`\hat A=30^\circ`$ e $`\hat A>\hat B`$.

### Corolário 1

*A soma de dois ângulos internos quaisquer de um triângulo é menor que $`180^\circ`$.*

**Demonstração.** Pelo Teorema 1, $`\hat A<180^\circ-\hat C`$, isto é, $`\hat A+\hat C<180^\circ`$. O mesmo vale para os outros pares. $`\blacksquare`$

### Corolário 2

*Todo triângulo tem pelo menos dois ângulos agudos.*

**Demonstração.** Se dois ângulos fossem retos ou obtusos, a soma deles seria pelo menos $`180^\circ`$, contra o Corolário 1. $`\blacksquare`$

Isso justifica os nomes da Aula 3: um triângulo tem **no máximo um** ângulo reto ou obtuso.

**Observação.** Na Aula 5 provaremos mais: o ângulo externo é **igual à soma** dos dois internos não adjacentes, e a soma dos três internos é $`180^\circ`$. Essas igualdades dependem do axioma das paralelas. O Teorema 1 e tudo o que há nesta aula **não** dependem dele.

## 4. Maior lado, maior ângulo

Na Aula 3, vimos que lados congruentes se opõem a ângulos congruentes. E quando os lados são diferentes?

### Teorema 2

*Em um triângulo $`ABC`$:*

*(a) se $`AC>AB`$, então $`\hat B>\hat C`$ (ao maior lado opõe-se o maior ângulo);*

*(b) se $`\hat B>\hat C`$, então $`AC>AB`$ (ao maior ângulo opõe-se o maior lado).*

**Demonstração.** (a) Como $`AB<AC`$, existe $`D`$ entre $`A`$ e $`C`$ com $`AD=AB`$. O triângulo $`ABD`$ é isósceles de base $`\overline{BD}`$, então $`A\hat BD\equiv A\hat DB`$.

Como $`D`$ está entre $`A`$ e $`C`$, a semirreta $`\overrightarrow{BD}`$ divide $`A\hat BC`$, e $`\hat B>A\hat BD`$. Já $`A\hat DB`$ é externo ao triângulo $`DBC`$, no vértice $`D`$, e não é adjacente a $`\hat C`$. Pelo Teorema 1, $`A\hat DB>\hat C`$. Reunindo:

```math
\hat B>A\hat BD=A\hat DB>\hat C .
```

(b) Há três possibilidades para os lados: $`AC=AB`$, $`AC<AB`$ ou $`AC>AB`$.

- Se $`AC=AB`$, o triângulo é isósceles e $`\hat B=\hat C`$, contra a hipótese.
- Se $`AC<AB`$, a parte (a), com $`B`$ e $`C`$ trocados, dá $`\hat C>\hat B`$, contra a hipótese.

Resta $`AC>AB`$. $`\blacksquare`$

### Corolário 3

*Em um triângulo retângulo ou obtusângulo, o maior lado é o oposto ao ângulo reto ou obtuso.*

**Demonstração.** Pelo Corolário 2, os outros dois ângulos são agudos. O ângulo reto ou obtuso é, portanto, o maior dos três. Aplique o Teorema 2(b). $`\blacksquare`$

## 5. A desigualdade triangular

### Teorema 3 (desigualdade triangular)

*Em todo triângulo, cada lado é menor que a soma dos outros dois.*

**Demonstração.** Provemos que $`BC<AB+AC`$. Prolongue $`\overline{BA}`$ até o ponto $`D`$, com $`A`$ entre $`B`$ e $`D`$ e $`AD=AC`$. O triângulo $`ACD`$ é isósceles de base $`\overline{CD}`$, então $`A\hat CD\equiv A\hat DC`$.

Como $`A`$ está entre $`B`$ e $`D`$, a semirreta $`\overrightarrow{CA}`$ divide $`B\hat CD`$. Logo

```math
B\hat CD>A\hat CD=A\hat DC=B\hat DC .
```

No triângulo $`BCD`$, o lado $`\overline{BD}`$ é oposto a $`B\hat CD`$, e o lado $`\overline{BC}`$ é oposto a $`B\hat DC`$. Pelo Teorema 2(b), $`BD>BC`$. Mas $`BD=BA+AD=AB+AC`$. Para os outros lados, o argumento é o mesmo. $`\blacksquare`$

![Demonstrações dos Teoremas 2 e 3](figura-3.png)

### Corolário 4

*Se $`a`$, $`b`$ e $`c`$ são os lados de um triângulo, então $`|b-c|<a<b+c`$.*

**Demonstração.** A segunda desigualdade é o Teorema 3. De $`b<a+c`$ vem $`b-c<a`$, e de $`c<a+b`$ vem $`c-b<a`$. Juntas, dão $`|b-c|<a`$. $`\blacksquare`$

### Corolário 5

*Para três pontos distintos $`A`$, $`B`$ e $`C`$, vale $`AC\le AB+BC`$. A igualdade ocorre se, e somente se, $`B`$ está entre $`A`$ e $`C`$.*

**Demonstração.** Se os pontos não são colineares, o Teorema 3 dá $`AC<AB+BC`$. Suponha-os colineares. Se $`B`$ está entre $`A`$ e $`C`$, então $`AC=AB+BC`$, por M2. Se $`A`$ está entre $`B`$ e $`C`$, então $`AC=BC-AB<AB+BC`$. Se $`C`$ está entre $`A`$ e $`B`$, então $`AC=AB-BC<AB+BC`$. $`\blacksquare`$

É o significado geométrico da frase "a menor distância entre dois pontos é medida em linha reta": passar por um terceiro ponto fora do segmento sempre alonga o caminho.

### Quando três números são lados de um triângulo?

O Teorema 3 dá uma condição **necessária**. Ela também é **suficiente**: se cada um dos números positivos $`a`$, $`b`$ e $`c`$ é menor que a soma dos outros dois, existe um triângulo com esses lados. Para construí-lo, trace um segmento de medida $`a`$ e, com o compasso, dois arcos, de centros nas extremidades e raios $`b`$ e $`c`$. O vértice que falta é o encontro dos arcos.

Que os arcos realmente se encontram é um fato que **admitiremos** agora. Com o teorema de Pitágoras (Aula 11) é possível justificá-lo por cálculo.

**Teste rápido.** Basta verificar se o **maior** dos três números é menor que a soma dos outros dois. As outras duas desigualdades são automáticas.

## 6. Exemplos resolvidos

**Exemplo 1 (opostos pelo vértice).** Duas retas se cortam. Dois ângulos opostos pelo vértice medem $`(3x+10)^\circ`$ e $`(5x-30)^\circ`$. Calcule os quatro ângulos.

$`3x+10=5x-30`$ dá $`x=20`$. Dois ângulos medem $`70^\circ`$, e os outros dois, $`180^\circ-70^\circ=110^\circ`$.

**Exemplo 2 (o que o ângulo externo informa).** Um ângulo externo de vértice $`C`$ do triângulo $`ABC`$ mede $`110^\circ`$. O que se pode afirmar sobre os ângulos internos?

O interno adjacente mede $`\hat C=180^\circ-110^\circ=70^\circ`$. Pelo Teorema 1, $`\hat A<110^\circ`$ e $`\hat B<110^\circ`$. Com o que já foi demonstrado, nada mais se conclui.

**Exemplo 3 (ordenar lados).** Em um triângulo, $`\hat A=50^\circ`$, $`\hat B=60^\circ`$ e $`\hat C=70^\circ`$. Coloque os lados em ordem crescente.

O lado oposto a $`\hat A`$ é $`\overline{BC}`$, a $`\hat B`$ é $`\overline{AC}`$ e a $`\hat C`$ é $`\overline{AB}`$. Pelo Teorema 2(b), $`BC<AC<AB`$.

**Exemplo 4 (ordenar ângulos).** Em um triângulo, $`AB=5`$, $`BC=7`$ e $`AC=6`$. Coloque os ângulos em ordem crescente.

$`AB<AC<BC`$, e os ângulos opostos são, nessa ordem, $`\hat C`$, $`\hat B`$ e $`\hat A`$. Pelo Teorema 2(a), $`\hat C<\hat B<\hat A`$.

**Exemplo 5 (existência).** Existe triângulo de lados (a) 5, 6 e 10? (b) 5, 6 e 11? (c) 5, 6 e 12?

(a) Sim: $`10<5+6`$. (b) Não: $`11=5+6`$, e os pontos ficariam colineares. (c) Não: $`12>5+6`$, e os arcos não se encontram.

**Exemplo 6 (terceiro lado).** Dois lados de um triângulo medem 7 e 12. Entre que valores varia o terceiro? Quantos valores inteiros ele pode ter?

Pelo Corolário 4, $`12-7<x<12+7`$, ou seja, $`5<x<19`$. Os inteiros vão de 6 a 18: são 13 valores.

**Exemplo 7 (isósceles).** Um triângulo isósceles tem um lado de 4 cm e outro de 9 cm. Qual é o perímetro?

O terceiro lado mede 4 ou 9. Com 4, 4 e 9 não há triângulo, pois $`4+4<9`$. Com 4, 9 e 9 há. O perímetro é 22 cm.

**Exemplo 8 (ângulo visto de um ponto interno).** $`P`$ é um ponto do interior do triângulo $`ABC`$. Prove que $`B\hat PC>\hat A`$.

A semirreta $`\overrightarrow{BP}`$ corta $`\overline{AC}`$ em um ponto $`Q`$, entre $`A`$ e $`C`$, com $`P`$ entre $`B`$ e $`Q`$. Use o Teorema 1 duas vezes:

- $`B\hat PC`$ é externo ao triângulo $`PQC`$, no vértice $`P`$, logo $`B\hat PC>P\hat QC`$;
- $`P\hat QC=B\hat QC`$ é externo ao triângulo $`ABQ`$, no vértice $`Q`$, logo $`B\hat QC>\hat A`$.

Portanto $`B\hat PC>\hat A`$.

**Exemplo 9 (segmento até o ponto médio).** $`M`$ é o ponto médio do lado $`\overline{BC}`$ do triângulo $`ABC`$. Prove que $`AM<\dfrac{AB+AC}{2}`$.

Repita a construção do Teorema 1: prolongue $`\overline{AM}`$ até $`E`$, com $`M`$ entre $`A`$ e $`E`$ e $`ME=AM`$. Por LAL, $`AMB\equiv EMC`$, pois os ângulos em $`M`$ são opostos pelo vértice. Logo $`CE=AB`$.

No triângulo $`ACE`$, a desigualdade triangular dá $`AE<AC+CE`$, ou seja, $`2\,AM<AC+AB`$.

![Figuras dos Exemplos 8 e 9](figura-4.png)

## 7. Erros comuns

- **Achar que todo ângulo externo é obtuso.** Se o interno adjacente é obtuso, o externo é agudo.
- **Comparar o externo com o interno adjacente.** O teorema só fala dos **não adjacentes**. O externo pode ser menor que o adjacente.
- **Chamar de externo o ângulo entre os dois prolongamentos.** Ele é oposto pelo vértice ao interno.
- **Usar "a soma dos ângulos é 180°" nesta aula.** Ainda não foi demonstrado.
- **Relacionar o lado com o ângulo errado.** O lado oposto a $`\hat A`$ é o que **não** contém $`A`$.
- **Aceitar a igualdade na desigualdade triangular.** Se $`a=b+c`$, não há triângulo.
- **Verificar só uma soma qualquer.** O teste rápido vale para o **maior** lado. Para 3, 4 e 8, a conta $`3<4+8`$ é verdadeira, mas não há triângulo.
- **Comparar lados de triângulos diferentes pelo Teorema 2.** Ele vale dentro de um **mesmo** triângulo.

## 8. Resumo

- Todo ângulo tem uma única bissetriz.
- Ângulos opostos pelo vértice são congruentes.
- Um ângulo externo é maior que cada interno não adjacente.
- A soma de dois ângulos internos é menor que $`180^\circ`$. Há pelo menos dois agudos.
- Ao maior lado opõe-se o maior ângulo, e vice-versa.
- Cada lado é menor que a soma dos outros dois e maior que a diferença entre eles.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) todo ângulo externo de um triângulo é obtuso;  
   (b) um ângulo externo é maior que qualquer ângulo interno do triângulo;  
   (c) dois ângulos opostos pelo vértice podem ser suplementares;  
   (d) existe triângulo de lados 6, 6 e 12;  
   (e) a bissetriz de um ângulo obtuso forma dois ângulos agudos;  
   (f) existe triângulo com um ângulo reto e um obtuso.
2. Duas retas se cortam. Dois ângulos opostos pelo vértice medem $`(4x+5)^\circ`$ e $`(6x-35)^\circ`$. Calcule os quatro ângulos.
3. $`\overrightarrow{AD}`$ é a bissetriz de $`B\hat AC`$, com $`m(B\hat AD)=(3x+4)^\circ`$ e $`m(D\hat AC)=(5x-18)^\circ`$. Calcule $`m(B\hat AC)`$.
4. Ordene:  
   (a) os ângulos do triângulo $`ABC`$ em que $`AB=8`$, $`BC=5`$ e $`AC=10`$;  
   (b) os lados do triângulo $`ABC`$ em que $`\hat A=100^\circ`$, $`\hat B=45^\circ`$ e $`\hat C=35^\circ`$.

**Nível 2: aplicação**

5. Dois lados de um triângulo medem 6 e 10, e o terceiro tem medida inteira. Quantos valores são possíveis? Quais são o menor e o maior perímetro?
6. Quantos triângulos isósceles têm lados inteiros e perímetro 20? Liste-os.
7. A distância, em linha reta, entre as cidades $`A`$ e $`B`$ é 30 km, e entre $`B`$ e $`C`$ é 18 km. Quais são os valores possíveis para a distância entre $`A`$ e $`C`$? Em que situações ocorrem os extremos?
8. No triângulo $`ABC`$, um ângulo externo de vértice $`B`$ mede $`100^\circ`$, e um de vértice $`C`$ mede $`130^\circ`$. Qual é maior, $`AB`$ ou $`AC`$? Justifique.

**Nível 3: demonstração**

9. Prove que as bissetrizes de dois ângulos suplementares adjacentes formam um ângulo reto.
10. $`P`$ é um ponto do interior do triângulo $`ABC`$. Prove que $`PA+PB+PC`$ é maior que a metade do perímetro de $`ABC`$.
11. No quadrilátero $`ABCD`$, as diagonais $`\overline{AC}`$ e $`\overline{BD}`$ cortam-se em um ponto $`O`$, entre $`A`$ e $`C`$ e entre $`B`$ e $`D`$. Seja $`p`$ o perímetro. Prove que $`\dfrac p2<AC+BD<p`$.
12. No triângulo $`ABC`$, $`AC>AB`$, e a bissetriz de $`\hat A`$ corta $`\overline{BC}`$ em $`D`$. Prove que $`A\hat DC`$ é obtuso.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Falsa: se o interno mede $`120^\circ`$, o externo adjacente a ele mede $`60^\circ`$. (b) Falsa: no mesmo caso, $`60^\circ<120^\circ`$; o teorema só trata dos não adjacentes. (c) Verdadeira: como são congruentes, somam $`180^\circ`$ quando ambos são retos. (d) Falsa: $`12=6+6`$. (e) Verdadeira: cada parte mede metade de um número menor que 180, logo menos de $`90^\circ`$. (f) Falsa: pelo Corolário 2, há pelo menos dois agudos.
2. $`4x+5=6x-35`$ dá $`x=20`$. Os ângulos medem $`85^\circ`$, $`85^\circ`$, $`95^\circ`$ e $`95^\circ`$.
3. $`3x+4=5x-18`$ dá $`x=11`$. Cada parte mede $`37^\circ`$, e $`m(B\hat AC)=74^\circ`$.
4. (a) $`BC<AB<AC`$, então $`\hat A<\hat C<\hat B`$. (b) $`\hat C<\hat B<\hat A`$, então $`AB<AC<BC`$.
5. $`4<x<16`$. Os inteiros vão de 5 a 15: são 11 valores. O menor perímetro é $`6+10+5=21`$, e o maior, $`6+10+15=31`$.
6. Sejam $`\ell`$ os lados congruentes e $`b`$ o outro. De $`2\ell+b=20`$, $`b`$ é par. De $`b<2\ell=20-b`$, $`b<10`$. Então $`b`$ é 2, 4, 6 ou 8. São quatro triângulos: $`(9,9,2)`$, $`(8,8,4)`$, $`(7,7,6)`$ e $`(6,6,8)`$.
7. Se as cidades não são colineares, $`12<AC<48`$, pelo Corolário 4. Se são, $`AC=48`$ km, com $`B`$ entre $`A`$ e $`C`$, ou $`AC=12`$ km, com $`C`$ entre $`A`$ e $`B`$. Logo $`12\le AC\le48`$.
8. $`\hat B=80^\circ`$ e $`\hat C=50^\circ`$. Como $`\hat B>\hat C`$, o Teorema 2(b) dá $`AC>AB`$.
9. Sejam $`A\hat OB`$ e $`B\hat OC`$ os ângulos, com $`O`$ entre $`A`$ e $`C`$, e $`\overrightarrow{OM}`$ e $`\overrightarrow{ON}`$ as bissetrizes. Sejam $`x=m(A\hat OM)`$ e $`y=m(N\hat OC)`$. Pelo Teorema 1 da Aula 2, $`2x+2y=180`$, então $`x+y=90`$. Como $`O`$ está entre $`A`$ e $`C`$, $`m(C\hat OM)=180-x`$. Os pontos $`M`$ e $`N`$ estão do mesmo lado de $`\overleftrightarrow{AC}`$, e $`y<180-x`$. Pela Proposição 3 da Aula 2, $`\overrightarrow{ON}`$ divide $`C\hat OM`$. Logo $`m(M\hat ON)=(180-x)-y=90`$.
10. Pela desigualdade triangular em $`PAB`$, $`PBC`$ e $`PCA`$: $`PA+PB>AB`$, $`PB+PC>BC`$ e $`PC+PA>CA`$. Somando, $`2(PA+PB+PC)>AB+BC+CA`$. Divida por 2.
11. *Direita:* $`AC<AB+BC`$ e $`AC<CD+DA`$, então $`2\,AC<p`$. Do mesmo modo, $`2\,BD<p`$. Somando, $`AC+BD<p`$. *Esquerda:* $`AB<OA+OB`$, $`BC<OB+OC`$, $`CD<OC+OD`$ e $`DA<OD+OA`$. Somando, $`p<2(OA+OB+OC+OD)=2(AC+BD)`$.
12. Como $`AB<AC`$, existe $`E`$ entre $`A`$ e $`C`$ com $`AE=AB`$. Os triângulos $`ABD`$ e $`AED`$ têm $`AB=AE`$, $`B\hat AD\equiv E\hat AD`$ e $`\overline{AD}`$ comum. Por LAL, são congruentes, e $`A\hat DB\equiv A\hat DE`$. Como $`E`$ está entre $`A`$ e $`C`$, $`\overrightarrow{DE}`$ divide $`A\hat DC`$, então $`A\hat DC>A\hat DE=A\hat DB`$. Mas $`A\hat DC`$ e $`A\hat DB`$ são suplementares adjacentes: somam $`180^\circ`$. O maior deles, $`A\hat DC`$, passa de $`90^\circ`$.

</details>

## No computador

[`aula04.py`](aula04.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 3](../aula-03-triangulos-congruencia) | [Início](../README.md) | [Aula 5](../aula-05-perpendicularidade-paralelismo)
