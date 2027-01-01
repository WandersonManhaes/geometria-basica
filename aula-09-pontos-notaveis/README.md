# Aula 9 – Pontos notáveis de um triângulo

**Conteúdo:** mediatrizes e circuncentro, bissetrizes e incentro, medianas e baricentro, alturas e ortocentro, círculos circunscrito e inscrito.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- distinguir mediana, bissetriz interna, altura e mediatriz;
- demonstrar que cada uma dessas quatro famílias de retas passa por um único ponto;
- localizar o circuncentro e o ortocentro conforme o tipo do triângulo;
- traçar os círculos circunscrito e inscrito e calcular seus elementos em casos simples;
- usar a razão $`2:1`$ do baricentro.

**O fato surpreendente desta aula.** Duas retas não paralelas sempre se encontram. Três retas escolhidas ao acaso quase nunca passam pelo mesmo ponto. Em todo triângulo, porém, isso acontece quatro vezes. Retas que passam por um mesmo ponto são chamadas de **concorrentes**.

## 1. Quatro famílias de retas

### Definições

Em um triângulo $`ABC`$:

- a **mediana** relativa a $`\overline{BC}`$ é o segmento que une $`A`$ ao ponto médio de $`\overline{BC}`$;
- a **bissetriz interna** relativa a $`\overline{BC}`$ é o segmento $`\overline{AD}`$, com $`D`$ em $`\overline{BC}`$, que divide $`\hat A`$ em dois ângulos congruentes;
- a **altura** relativa a $`\overline{BC}`$ é o segmento $`\overline{AR}`$, em que $`R`$ é o pé da perpendicular baixada de $`A`$ à reta $`\overleftrightarrow{BC}`$;
- as **mediatrizes** do triângulo são as mediatrizes dos seus lados.

Cada triângulo tem três de cada. As palavras *bissetriz* e *altura* também indicam as retas que contêm esses segmentos, e *altura* indica ainda a medida.

**Dois cuidados.** A mediatriz, em geral, **não passa pelo vértice** oposto. E o pé da altura pode cair fora do lado: em um triângulo obtusângulo, duas das alturas ficam do lado de fora.

| | Passa pelo vértice? | Passa pelo ponto médio do lado? | É perpendicular ao lado? |
|---|---|---|---|
| Mediana | sim | sim | não, em geral |
| Bissetriz interna | sim | não, em geral | não, em geral |
| Altura | sim | não, em geral | sim |
| Mediatriz | não, em geral | sim | sim |

![Mediana, bissetriz, altura e mediatriz relativas ao mesmo lado](figura-1.png)

**A estratégia.** Em três das quatro demonstrações, a ideia é a mesma. O ponto de encontro de duas retas tem duas propriedades de distância, e delas sai a que o coloca na terceira.

## 2. Mediatrizes e circuncentro

Lembre a Proposição 3 da Aula 5: $`P`$ está na mediatriz de $`\overline{AB}`$ se, e somente se, $`PA=PB`$.

### Teorema 1

*As mediatrizes dos lados de um triângulo são concorrentes, em um ponto que está à mesma distância dos três vértices.*

**Demonstração.** Sejam $`r`$ e $`s`$ as mediatrizes de $`\overline{AB}`$ e $`\overline{BC}`$.

*Elas se encontram.* Se fossem paralelas ou coincidentes, $`\overleftrightarrow{AB}`$, perpendicular a $`r`$, seria também perpendicular a $`s`$. Então $`\overleftrightarrow{AB}`$ e $`\overleftrightarrow{BC}`$ seriam duas perpendiculares a $`s`$ pelo ponto $`B`$, contra a unicidade da perpendicular.

*O encontro está na terceira.* Seja $`O`$ o ponto comum. De $`O\in r`$, vem $`OA=OB`$. De $`O\in s`$, vem $`OB=OC`$. Logo $`OA=OC`$, e $`O`$ pertence à mediatriz de $`\overline{AC}`$. $`\blacksquare`$

### Definição (circuncentro)

O ponto comum às mediatrizes é o **circuncentro** do triângulo.

### Corolário 1

*Por três pontos não alinhados passa um único círculo.*

**Demonstração.** O círculo de centro $`O`$ e raio $`R=OA=OB=OC`$ passa pelos três. Se outro círculo também passa, seu centro está à mesma distância de $`A`$, $`B`$ e $`C`$. Então está nas mediatrizes, e é o ponto $`O`$. $`\blacksquare`$

É o **círculo circunscrito** ao triângulo, e $`R`$ é o **circunraio**.

### Proposição 1 (onde fica o circuncentro)

*(a) Se $`\hat A`$ é agudo, $`O`$ e $`A`$ estão do mesmo lado de $`\overleftrightarrow{BC}`$.*

*(b) Se $`\hat A`$ é reto, $`O`$ é o ponto médio de $`\overline{BC}`$.*

*(c) Se $`\hat A`$ é obtuso, $`O`$ e $`A`$ estão em lados opostos de $`\overleftrightarrow{BC}`$.*

**Demonstração.** (b) O ponto médio da hipotenusa está à mesma distância dos três vértices (Proposição 5 da Aula 5). Pelo Corolário 1, é $`O`$.

Para (a) e (c), use que $`\hat A`$ é inscrito no círculo circunscrito e subentende o arco $`BC`$ que não contém $`A`$, de medida $`2\hat A`$. Precisamos de um fato: *os pontos do arco menor $`BC`$, fora $`B`$ e $`C`$, são os pontos do círculo separados de $`O`$ pela reta $`\overleftrightarrow{BC}`$.* De fato, se $`X`$ está no arco menor, $`\overline{OX}`$ está no interior de $`B\hat OC`$, e a semirreta $`\overrightarrow{OX}`$ corta $`\overline{BC}`$ em um ponto $`Y`$. Como $`Y`$ está entre $`B`$ e $`C`$, $`OY<R=OX`$, e $`Y`$ está entre $`O`$ e $`X`$. Reciprocamente, se $`\overline{OX}`$ corta $`\overleftrightarrow{BC}`$ em $`Y`$, então $`OY<R`$, e $`Y`$ está na corda $`\overline{BC}`$. Logo $`X`$ está no interior de $`B\hat OC`$, isto é, no arco menor.

Se $`\hat A<90^\circ`$, o arco subentendido mede menos de $`180^\circ`$: é o menor. Então $`A`$ está no arco maior, do lado de $`O`$. Se $`\hat A>90^\circ`$, o arco subentendido é o maior. Então $`A`$ está no menor, do lado oposto. $`\blacksquare`$

**Conclusão.** O circuncentro está no **interior** de um triângulo acutângulo, no **ponto médio da hipotenusa** de um retângulo e no **exterior** de um obtusângulo.

![O circuncentro nos três tipos de triângulo](figura-2.png)

## 3. Bissetrizes e incentro

A mediatriz reúne os pontos equidistantes de dois **pontos**. A bissetriz faz o mesmo com duas **retas**.

### Proposição 2

*Um ponto $`P`$ do interior do ângulo $`B\hat AC`$ está na bissetriz desse ângulo se, e somente se, está à mesma distância de $`\overleftrightarrow{AB}`$ e de $`\overleftrightarrow{AC}`$.*

**Demonstração.** Sejam $`E`$ e $`F`$ os pés das perpendiculares baixadas de $`P`$ a $`\overleftrightarrow{AB}`$ e a $`\overleftrightarrow{AC}`$.

($`\Rightarrow`$) Se $`P`$ está na bissetriz, $`P\hat AB=P\hat AC<90^\circ`$, e os pés estão nos lados do ângulo. Os triângulos $`PAE`$ e $`PAF`$ têm $`\overline{PA}`$ comum, ângulos retos em $`E`$ e $`F`$ e ângulos congruentes em $`A`$. Por LAA, são congruentes, e $`PE=PF`$.

($`\Leftarrow`$) Suponha $`PE=PF`$. Nenhum dos pés é $`A`$: se $`E=A`$, então $`PF=PE=PA`$, e $`F=A`$, porque só o pé realiza a menor distância. Assim, $`\overleftrightarrow{AB}`$ e $`\overleftrightarrow{AC}`$ seriam ambas perpendiculares a $`\overleftrightarrow{PA}`$ em $`A`$ e coincidiriam, o que é falso.

Os triângulos retângulos $`PAE`$ e $`PAF`$ têm a hipotenusa $`\overline{PA}`$ comum e $`PE=PF`$. Pelo caso hipotenusa-cateto, são congruentes, e $`P\hat AE=P\hat AF=x`$, com $`x<90^\circ`$. Falta ver que $`E`$ e $`F`$ estão nos **lados** do ângulo, e não nos prolongamentos. Se um deles está no prolongamento, o ângulo de $`\overrightarrow{AP}`$ com o lado correspondente é $`180^\circ-x`$. A soma $`P\hat AB+P\hat AC=\hat A`$ seria $`180^\circ`$, com um no prolongamento, ou $`360^\circ-2x>180^\circ`$, com os dois. Ambas são impossíveis, pois $`\hat A<180^\circ`$. Logo $`P\hat AB=P\hat AC=x`$. $`\blacksquare`$

### Teorema 2

*As bissetrizes internas de um triângulo são concorrentes, em um ponto do interior que está à mesma distância dos três lados.*

**Demonstração.** A bissetriz de $`\hat A`$ corta $`\overline{BC}`$ em um ponto $`D`$. No triângulo $`ABD`$, a bissetriz de $`\hat B`$ corta $`\overline{AD}`$ em um ponto $`I`$, entre $`A`$ e $`D`$. Logo $`I`$ está no interior de $`ABC`$.

Pela Proposição 2, $`I`$ equidista de $`\overleftrightarrow{AB}`$ e $`\overleftrightarrow{AC}`$, por estar na bissetriz de $`\hat A`$, e de $`\overleftrightarrow{AB}`$ e $`\overleftrightarrow{BC}`$, por estar na de $`\hat B`$. Então equidista de $`\overleftrightarrow{AC}`$ e $`\overleftrightarrow{BC}`$. Como está no interior de $`\hat C`$, está na sua bissetriz, pela recíproca. $`\blacksquare`$

### Definição (incentro)

O ponto comum às bissetrizes internas é o **incentro** $`I`$. Sua distância comum aos lados é o **inraio** $`r`$.

O círculo de centro $`I`$ e raio $`r`$ passa pelos pés das perpendiculares e, pelo Teorema 1 da Aula 7, é tangente aos três lados. É o **círculo inscrito** no triângulo.

### Proposição 3 (segmentos tangentes)

*Sejam $`a=BC`$, $`b=CA`$, $`c=AB`$ e $`p=\frac{a+b+c}2`$. O círculo inscrito toca os lados que saem de $`A`$ a uma distância $`p-a`$ de $`A`$. Do mesmo modo, $`p-b`$ para $`B`$ e $`p-c`$ para $`C`$.*

**Demonstração.** Pela Aula 7, os dois segmentos tangentes que saem de um mesmo ponto são congruentes. Sejam $`x`$, $`y`$ e $`z`$ os que saem de $`A`$, $`B`$ e $`C`$. Então $`x+y=c`$, $`y+z=a`$ e $`z+x=b`$. Somando, $`x+y+z=p`$. Subtraindo $`y+z=a`$, $`x=p-a`$. $`\blacksquare`$

### Proposição 4

```math
B\hat IC=90^\circ+\frac{\hat A}2 .
```

**Demonstração.** No triângulo $`BIC`$, $`B\hat IC=180^\circ-\frac{\hat B}2-\frac{\hat C}2=180^\circ-\frac{180^\circ-\hat A}2`$. $`\blacksquare`$

![O incentro e o círculo inscrito](figura-3.png)

## 4. Medianas e baricentro

Aqui não há propriedade de distância. A ferramenta é o teorema de Tales.

### Teorema 3

*As medianas de um triângulo são concorrentes, em um ponto $`G`$ que divide cada uma na razão $`2:1`$ a partir do vértice:*

```math
AG=2\,GD,\qquad\text{ou}\qquad AG=\frac23AD .
```

**Demonstração.** Sejam $`\overline{AD}`$ e $`\overline{BE}`$ medianas, que se cortam em um ponto $`G`$ do interior do triângulo. Trace por $`D`$ a paralela a $`\overleftrightarrow{BE}`$, que corta $`\overline{CE}`$ em $`L`$.

No triângulo $`CBE`$, $`D`$ é ponto médio de $`\overline{CB}`$ e $`\overline{DL}\parallel\overline{BE}`$. Pelo Corolário 3 da Aula 8, $`L`$ é o ponto médio de $`\overline{CE}`$. Como $`AE=EC`$, temos $`AE=2\,EL`$.

No triângulo $`ADL`$, $`\overline{GE}\parallel\overline{DL}`$. Por Tales,

```math
\frac{AG}{GD}=\frac{AE}{EL}=2 .
```

Portanto, a mediana de $`B`$ corta $`\overline{AD}`$ no ponto que está a $`\frac23AD`$ de $`A`$. Repetindo o raciocínio com a mediana de $`C`$ no lugar da de $`B`$, ela corta $`\overline{AD}`$ **no mesmo ponto**, pois só há um ponto de $`\overline{AD}`$ a essa distância de $`A`$. Logo as três passam por $`G`$. A escolha de $`\overline{AD}`$ foi arbitrária, e a razão $`2:1`$ vale nas três. $`\blacksquare`$

### Definição (baricentro)

O ponto comum às medianas é o **baricentro** $`G`$.

**Na Física,** $`G`$ é o centro de massa de uma chapa triangular homogênea. Um triângulo de papelão se equilibra na ponta de um lápis apoiado em $`G`$. Experimente.

![A demonstração da razão 2 para 1](figura-4.png)

## 5. Alturas e ortocentro

### Teorema 4

*As retas que contêm as alturas de um triângulo são concorrentes.*

**Demonstração.** A ideia é transformar alturas em mediatrizes de **outro** triângulo. Trace por $`A`$, $`B`$ e $`C`$ as paralelas aos lados opostos. Elas formam um triângulo $`DEF`$, com $`A\in\overleftrightarrow{DE}`$, $`B\in\overleftrightarrow{DF}`$ e $`C\in\overleftrightarrow{EF}`$.

Os quadriláteros $`ADBC`$ e $`ABCE`$ têm os lados opostos paralelos: são paralelogramos. Logo $`DA=BC=AE`$. Os pontos $`D`$ e $`E`$ são distintos, pois $`D`$ está do mesmo lado de $`\overleftrightarrow{AC}`$ que $`B`$ (porque $`\overleftrightarrow{DB}\parallel\overleftrightarrow{AC}`$), e $`E`$, do outro. Então $`A`$ é o ponto médio de $`\overline{DE}`$.

A altura por $`A`$ é perpendicular a $`\overleftrightarrow{BC}`$, e portanto à sua paralela $`\overleftrightarrow{DE}`$. Logo ela é a **mediatriz** de $`\overline{DE}`$. Do mesmo modo, as alturas por $`B`$ e $`C`$ são as mediatrizes de $`\overline{DF}`$ e $`\overline{EF}`$. Pelo Teorema 1, aplicado a $`DEF`$, são concorrentes. $`\blacksquare`$

### Definição (ortocentro)

O ponto comum às retas das alturas é o **ortocentro** $`H`$.

![As alturas de ABC são as mediatrizes de DEF](figura-5.png)

**Onde fica.** No triângulo retângulo, os catetos são alturas, e $`H`$ é o vértice do ângulo reto. No acutângulo, os pés das alturas estão nos lados, e $`H`$ está no interior. No obtusângulo, $`H`$ está no exterior.

## 6. Quando os pontos se alinham ou coincidem

### Proposição 5

*Se $`AB=AC`$, a mediana, a bissetriz interna e a altura por $`A`$ e a mediatriz de $`\overline{BC}`$ estão na mesma reta, e os quatro pontos notáveis estão nela. Se o triângulo é equilátero, os quatro pontos coincidem, e $`R=2r`$.*

**Demonstração.** Seja $`M`$ o ponto médio de $`\overline{BC}`$. Pela Proposição 3 da Aula 3, $`\overline{AM}`$ é também bissetriz e é perpendicular a $`\overline{BC}`$. Então as quatro retas são $`\overleftrightarrow{AM}`$, e cada ponto notável está em uma delas.

No triângulo equilátero, isso vale a partir de cada vértice. Os quatro pontos estão nas três retas, que só têm um ponto comum. Nele, $`R=AG=2\,GM=2r`$. $`\blacksquare`$

**A reta de Euler.** Em um triângulo qualquer, o incentro costuma ficar fora do alinhamento. Mas $`O`$, $`G`$ e $`H`$ estão **sempre** alinhados, e $`GH=2\,GO`$. Você provará isso nas Questões 11 e 12, para triângulos acutângulos.

## 7. Exemplos resolvidos

**Exemplo 1 (baricentro).** Em $`ABC`$, a mediana $`\overline{AD}`$ mede 12, e $`BG=6`$. Calcule $`AG`$, $`GD`$ e a mediana $`\overline{BE}`$.

$`AG=\frac23\cdot12=8`$ e $`GD=4`$. Como $`BG=\frac23BE`$, $`BE=9`$.

**Exemplo 2 (ângulo no incentro).** Se $`\hat A=50^\circ`$, quanto mede $`B\hat IC`$? E se $`B\hat IC=130^\circ`$, quanto mede $`\hat A`$?

$`90^\circ+25^\circ=115^\circ`$. No segundo caso, $`\frac{\hat A}2=40^\circ`$, e $`\hat A=80^\circ`$. Observe que $`B\hat IC`$ é sempre obtuso.

**Exemplo 3 (triângulo retângulo).** Um triângulo retângulo tem catetos 6 e 8 e hipotenusa 10. Calcule $`R`$, $`r`$ e a distância do baricentro ao vértice do ângulo reto.

$`R=5`$, metade da hipotenusa. Sejam $`A`$ o vértice do ângulo reto e $`E`$ e $`F`$ os pontos em que o círculo inscrito toca os catetos. O quadrilátero $`AEIF`$ tem três ângulos retos e $`IE=IF`$: é um quadrado, e $`r=AE=p-a=12-10=2`$. A mediana relativa à hipotenusa mede 5, e $`AG=\frac{10}3`$.

**Exemplo 4 (segmentos tangentes).** Os lados de um triângulo são $`a=7`$, $`b=8`$ e $`c=9`$. A que distância de cada vértice o círculo inscrito toca os lados?

$`p=12`$. De $`A`$: 5. De $`B`$: 4. De $`C`$: 3. Confira: $`5+4=9=c`$.

**Exemplo 5 (circuncentro).** Em um triângulo acutângulo, $`\hat A=70^\circ`$. Calcule $`B\hat OC`$ e $`O\hat BC`$.

O ângulo central é o dobro do inscrito: $`B\hat OC=140^\circ`$. Como $`OB=OC`$, $`O\hat BC=\frac{180^\circ-140^\circ}2=20^\circ`$.

**Exemplo 6 (ortocentro).** Em um triângulo acutângulo, $`\hat A=65^\circ`$. Calcule $`B\hat HC`$.

Sejam $`S`$ e $`T`$ os pés das alturas de $`B`$ e de $`C`$. O quadrilátero $`ATHS`$ tem ângulos retos em $`T`$ e $`S`$. Logo $`T\hat HS=180^\circ-65^\circ=115^\circ`$, e $`B\hat HC`$ é o seu oposto pelo vértice: $`115^\circ`$.

**Exemplo 7 (que ponto escolher?).** Três bairros, não alinhados, querem um posto de saúde à mesma distância de todos. Três estradas retas formam um triângulo, e se quer um depósito, dentro dele, à mesma distância das três. Onde construir?

O posto, no **circuncentro** do triângulo dos bairros. O depósito, no **incentro** do triângulo das estradas. No primeiro caso, se o triângulo é obtusângulo, o ponto fica fora dele, e pode não ser uma boa solução prática.

**Exemplo 8 (equilátero).** A altura de um triângulo equilátero mede 9. Calcule $`R`$ e $`r`$.

A altura é também mediana: $`R=\frac23\cdot9=6`$ e $`r=3`$.

**Exemplo 9 (prato quebrado).** De um prato circular restou só um pedaço da borda. Como achar o raio original?

Marque três pontos na borda. Eles formam um triângulo, cujo círculo circunscrito é a borda. O encontro de duas mediatrizes dá o centro.

**Exemplo 10 (baricentro escondido).** No paralelogramo $`ABCD`$, $`AC=18`$ e $`M`$ é o ponto médio de $`\overline{AB}`$. O segmento $`\overline{DM}`$ corta $`\overline{AC}`$ em $`P`$. Calcule $`AP`$.

Seja $`O`$ o encontro das diagonais, ponto médio de $`\overline{BD}`$. No triângulo $`ABD`$, $`\overline{AO}`$ e $`\overline{DM}`$ são medianas, e $`P`$ é o baricentro. Então $`AP=\frac23AO=\frac23\cdot9=6`$, um terço da diagonal, como na Questão 12 da Aula 8.

## 8. Erros comuns

- **Confundir mediatriz com mediana.** A mediatriz é perpendicular ao lado e, em geral, não passa pelo vértice.
- **Desenhar sempre triângulos acutângulos.** Circuncentro e ortocentro podem estar fora.
- **Trocar as distâncias.** O circuncentro equidista dos **vértices**. O incentro equidista dos **lados**.
- **Inverter a razão do baricentro.** A parte maior é a que contém o vértice.
- **Medir a distância do incentro ao lado pela bissetriz.** A distância é pela perpendicular. O ponto em que a bissetriz corta o lado, em geral, não é o ponto de tangência.
- **Concluir que um ponto é notável com uma reta só.** São necessárias duas.

## 9. Resumo

| Ponto | Encontro das | Propriedade | Posição |
|---|---|---|---|
| Circuncentro $`O`$ | mediatrizes | equidista dos vértices | interior, hipotenusa ou exterior |
| Incentro $`I`$ | bissetrizes internas | equidista dos lados | sempre no interior |
| Baricentro $`G`$ | medianas | divide cada mediana em $`2:1`$ | sempre no interior |
| Ortocentro $`H`$ | alturas | vértice do ângulo reto, se houver | interior, vértice ou exterior |

- Por três pontos não alinhados passa um único círculo.
- O círculo inscrito toca os lados a $`p-a`$, $`p-b`$ e $`p-c`$ dos vértices.
- $`B\hat IC=90^\circ+\frac{\hat A}2`$.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) o circuncentro está sempre no interior do triângulo;  
   (b) o incentro está sempre no interior do triângulo;  
   (c) o baricentro equidista dos três vértices em todo triângulo;  
   (d) o ortocentro pode ser um vértice;  
   (e) se uma mediana é também altura, o triângulo é isósceles.
2. As medianas $`\overline{AD}`$ e $`\overline{BE}`$ se cortam em $`G`$. Se $`AD=15`$ e $`GE=4`$, calcule $`AG`$, $`GD`$, $`BG`$ e $`BE`$.
3. Que ponto notável procurar? (a) O centro de um círculo que passa por três árvores; (b) o centro do maior círculo que cabe em um canteiro triangular; (c) o ponto de apoio para equilibrar uma chapa triangular; (d) o ponto que, em um triângulo retângulo, é um dos vértices.
4. Em $`ABC`$, $`\hat A=40^\circ`$ e $`\hat B=60^\circ`$. Calcule $`A\hat IB`$, $`B\hat IC`$ e $`C\hat IA`$.

**Nível 2: aplicação**

5. No triângulo da Questão 4, calcule $`B\hat OC`$, $`C\hat OA`$ e $`A\hat OB`$, e também $`B\hat HC`$, $`C\hat HA`$ e $`A\hat HB`$.
6. Os lados de um triângulo são $`a=13`$, $`b=14`$ e $`c=15`$. Calcule a distância de cada vértice aos pontos em que o círculo inscrito toca os lados que saem dele.
7. Um triângulo retângulo tem catetos 5 e 12 e hipotenusa 13. Calcule o circunraio e o inraio.
8. No paralelogramo $`ABCD`$, $`E`$ é o ponto médio de $`\overline{BC}`$, e $`\overline{AE}`$ corta a diagonal $`\overline{BD}`$ em $`P`$. Se $`BD=24`$, calcule $`BP`$ e $`PD`$.
9. Em $`ABC`$, $`AB=8`$ e $`AC=11`$. A paralela a $`\overline{BC}`$ pelo incentro $`I`$ corta $`\overline{AB}`$ em $`M`$ e $`\overline{AC}`$ em $`N`$. Calcule o perímetro de $`AMN`$.

**Nível 3: demonstração**

10. Prove que, se duas medianas de um triângulo são congruentes, o triângulo é isósceles.
11. Em um triângulo acutângulo $`ABC`$, $`M`$ é o ponto médio de $`\overline{BC}`$. Prove que $`AH=2\,OM`$. *Sugestão:* seja $`\overline{BB'}`$ um diâmetro do círculo circunscrito. Mostre que $`AHCB'`$ é um paralelogramo.
12. (**Reta de Euler.**) Em um triângulo acutângulo com $`AB\ne AC`$, prove que $`G`$ está em $`\overline{OH}`$ e que $`GH=2\,GO`$. *Sugestão:* seja $`P`$ o ponto em que $`\overline{AM}`$ e $`\overline{OH}`$ se cortam, e use os pontos médios de $`\overline{PA}`$ e $`\overline{PH}`$.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Falsa: no retângulo, está na hipotenusa, e no obtusângulo, fora. (b) Verdadeira: Teorema 2. (c) Falsa: quem equidista dos vértices é o circuncentro, e os dois só coincidem no triângulo equilátero. (d) Verdadeira: no triângulo retângulo. (e) Verdadeira: se $`\overline{AM}`$ é mediana e altura, $`\overleftrightarrow{AM}`$ é a mediatriz de $`\overline{BC}`$, e $`AB=AC`$.
2. $`AG=10`$ e $`GD=5`$. Como $`BG=2\,GE`$, $`BG=8`$ e $`BE=12`$.
3. (a) Circuncentro. (b) Incentro. (c) Baricentro. (d) Ortocentro.
4. $`\hat C=80^\circ`$. $`A\hat IB=90^\circ+40^\circ=130^\circ`$, $`B\hat IC=90^\circ+20^\circ=110^\circ`$ e $`C\hat IA=90^\circ+30^\circ=120^\circ`$. A soma é $`360^\circ`$.
5. O triângulo é acutângulo. Em $`O`$, o dobro dos ângulos opostos: $`80^\circ`$, $`120^\circ`$ e $`160^\circ`$. Em $`H`$, os suplementos, como no Exemplo 6: $`140^\circ`$, $`120^\circ`$ e $`100^\circ`$. As duas somas são $`360^\circ`$.
6. $`p=21`$. De $`A`$: 8. De $`B`$: 7. De $`C`$: 6.
7. $`R=\frac{13}2`$. $`p=15`$ e $`r=p-13=2`$, como no Exemplo 3.
8. Seja $`O`$ o encontro das diagonais. Em $`ABC`$, $`\overline{AE}`$ e $`\overline{BO}`$ são medianas, e $`P`$ é o baricentro. Como $`BO=12`$, $`BP=8`$ e $`PD=16`$.
9. $`M\hat IB=I\hat BC`$, alternos internos, e $`I\hat BC=M\hat BI`$. Logo $`MI=MB`$, e do mesmo modo $`NI=NC`$. Como $`I`$ está entre $`M`$ e $`N`$, o perímetro é $`AM+MI+IN+NA=AM+MB+NC+AN=AB+AC=19`$. Não depende de $`BC`$.
10. Sejam $`\overline{BE}`$ e $`\overline{CF}`$ as medianas congruentes. Pelo Teorema 3, $`GB=\frac23BE=\frac23CF=GC`$ e $`GE=GF`$. Os ângulos $`F\hat GB`$ e $`E\hat GC`$ são opostos pelo vértice. Por LAL, $`FGB\equiv EGC`$, e $`FB=EC`$. Dobrando, $`AB=AC`$.
11. $`B\hat AB'`$ e $`B\hat CB'`$ são retos, pois subentendem um semicírculo. Então $`\overleftrightarrow{B'A}`$ e $`\overleftrightarrow{CH}`$ são perpendiculares a $`\overleftrightarrow{AB}`$, e portanto paralelas. Do mesmo modo, $`\overleftrightarrow{B'C}`$ e $`\overleftrightarrow{AH}`$ são perpendiculares a $`\overleftrightarrow{BC}`$, e paralelas. (São retas distintas, porque os pés das alturas de um triângulo acutângulo não são vértices.) Logo $`AHCB'`$ é um paralelogramo, e $`AH=B'C`$. No triângulo $`BB'C`$, $`O`$ e $`M`$ são pontos médios de $`\overline{BB'}`$ e $`\overline{BC}`$. Pela base média, $`OM=\frac{B'C}2=\frac{AH}2`$.
12. $`\overleftrightarrow{AH}`$ e $`\overleftrightarrow{OM}`$ são perpendiculares a $`\overleftrightarrow{BC}`$. São distintas, porque $`AB\ne AC`$, e portanto paralelas. Como $`O`$ e $`H`$ estão no interior do triângulo, os sentidos de $`A`$ para $`H`$ e de $`O`$ para $`M`$ são o mesmo, o de quem se aproxima de $`\overleftrightarrow{BC}`$. Por isso $`\overline{AM}`$ e $`\overline{OH}`$ são as diagonais do quadrilátero $`AHMO`$ e se cortam em um ponto $`P`$. Sejam $`X`$ e $`Y`$ os pontos médios de $`\overline{PA}`$ e $`\overline{PH}`$. No triângulo $`PAH`$, $`\overline{XY}`$ é base média: paralela a $`\overline{AH}`$, com $`XY=\frac{AH}2=OM`$, pela Questão 11. No quadrilátero $`XYMO`$, os lados $`\overline{XY}`$ e $`\overline{OM}`$ são paralelos e congruentes. Pelo Teorema 4 da Aula 6, ele é um paralelogramo, e suas diagonais se cortam ao meio em $`P`$: $`PM=PX=\frac{PA}2`$ e $`PO=PY=\frac{PH}2`$. Pela primeira igualdade, $`P`$ divide a mediana $`\overline{AM}`$ na razão $`2:1`$, e $`P=G`$. A segunda diz que $`GH=2\,GO`$.

</details>

## No computador

[`aula09.py`](aula09.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 8](../aula-08-teorema-de-tales) | [Início](../README.md) | [Aula 10](../aula-10-semelhanca-triangulos)
