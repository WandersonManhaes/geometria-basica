# Aula 2 – Congruência de segmentos e ângulos

**Conteúdo:** congruência e transporte de segmentos, medida e distância, ponto médio, segmentos comensuráveis, congruência e medida de ângulos, ângulos suplementares, complementares, retos, agudos e obtusos.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- explicar a diferença entre figuras iguais e figuras congruentes;
- usar os axiomas de congruência, de transporte e de medida de segmentos e de ângulos;
- calcular medidas de segmentos e de ângulos a partir de relações entre elas;
- transportar segmentos e ângulos com régua e compasso;
- demonstrar que dois ângulos suplementares adjacentes somam $`180^\circ`$.

## 1. A ideia de congruência

Desenhe um triângulo em papel transparente e coloque o papel sobre outro triângulo. Se as duas figuras coincidem por completo, sem sobrar nem faltar nenhum ponto, elas são **congruentes**. Vale deslizar o papel, girá-lo e até virá-lo do avesso.

**Congruente não é o mesmo que igual.** Duas figuras são *iguais* quando são o mesmo conjunto de pontos. São *congruentes* quando têm a mesma forma e o mesmo tamanho, mesmo que estejam em lugares diferentes.

Sobrepor papéis é uma experiência, não uma demonstração. Por isso, vamos traduzir a ideia em axiomas, começando pelas figuras mais simples: segmentos e ângulos. O símbolo de congruência é $`\equiv`$.

## 2. Congruência de segmentos

> **C1.** Para quaisquer segmentos:
>
> - $`\overline{AB}\equiv\overline{AB}`$ (reflexiva);
> - se $`\overline{AB}\equiv\overline{CD}`$, então $`\overline{CD}\equiv\overline{AB}`$ (simétrica);
> - se $`\overline{AB}\equiv\overline{CD}`$ e $`\overline{CD}\equiv\overline{EF}`$, então $`\overline{AB}\equiv\overline{EF}`$ (transitiva).
>
> **C2 (adição).** Se $`B`$ está entre $`A`$ e $`C`$, $`E`$ está entre $`D`$ e $`F`$, $`\overline{AB}\equiv\overline{DE}`$ e $`\overline{BC}\equiv\overline{EF}`$, então $`\overline{AC}\equiv\overline{DF}`$.
>
> **C3 (transporte).** Dados um segmento $`\overline{AB}`$ e uma semirreta $`\overrightarrow{CD}`$, existe um único ponto $`E`$ em $`\overrightarrow{CD}`$, diferente de $`C`$, tal que $`\overline{AB}\equiv\overline{CE}`$.

O axioma C1 diz que a congruência é uma **relação de equivalência**. O axioma C3 é a versão teórica do compasso: ele garante que podemos copiar um segmento em qualquer lugar e que só há uma cópia a partir de $`C`$ em cada sentido.

Nos desenhos, segmentos congruentes recebem o mesmo número de tracinhos.

### Soma e múltiplos de segmentos

Para somar $`\overline{AB}`$ e $`\overline{CD}`$, tome uma semirreta de origem $`E`$. Transporte $`\overline{AB}`$ para $`\overline{EG}`$. Depois, a partir de $`G`$ e no mesmo sentido, transporte $`\overline{CD}`$ para $`\overline{GH}`$. O segmento $`\overline{EH}`$ é a soma.

Repetindo o mesmo segmento $`n`$ vezes, obtemos um **múltiplo**: $`\overline{CD}\equiv n\,\overline{AB}`$. Nesse caso, $`\overline{AB}`$ é um **submúltiplo** de $`\overline{CD}`$, e escrevemos $`\overline{AB}\equiv\frac1n\,\overline{CD}`$.

![Soma de segmentos e segmento múltiplo](figura-1.png)

## 3. Medida de segmentos

Medir é comparar com uma unidade. Fixe um segmento $`u`$. Se um segmento é congruente a $`m`$ cópias de $`\frac1n\,u`$, a medida dele é $`\frac mn`$.

Isso basta para todos os segmentos? Não. Dois segmentos são **comensuráveis** quando ambos são múltiplos de um mesmo segmento. Existem segmentos **incomensuráveis**, como o lado e a diagonal de um quadrado. Essa descoberta é atribuída aos pitagóricos, e voltaremos a ela na Aula 11. Nesse caso, a medida é um número irracional.

> **M1.** Fixada uma unidade, a cada segmento $`\overline{AB}`$ corresponde um número real positivo, a sua medida. Dois segmentos são congruentes se, e somente se, têm a mesma medida. Para todo número real $`c>0`$, existem segmentos de medida $`c`$.
>
> **M2.** Se $`B`$ está entre $`A`$ e $`C`$, então $`AC=AB+BC`$.

**Notação.** Com a barra, $`\overline{AB}`$ é o segmento, um conjunto de pontos. Sem a barra, $`AB`$ é a medida, um número. Assim, $`\overline{AB}\equiv\overline{CD}`$ equivale a $`AB=CD`$.

### Definição (distância)

A **distância** entre dois pontos distintos $`A`$ e $`B`$ é a medida $`AB`$. Se $`A=B`$, a distância é zero.

### Proposição 1

*Sejam $`A`$, $`B`$ e $`C`$ pontos distintos de uma reta. Então $`B`$ está entre $`A`$ e $`C`$ se, e somente se, $`AC=AB+BC`$.*

**Demonstração.** Se $`B`$ está entre $`A`$ e $`C`$, a igualdade é o axioma M2.

Reciprocamente, suponha $`AC=AB+BC`$. Pelo axioma O1, um dos três pontos está entre os outros dois.

- Se fosse $`A`$, teríamos $`BC=AB+AC`$. Substituindo, $`AC=2\,AB+AC`$, então $`AB=0`$, o que é impossível.
- Se fosse $`C`$, teríamos $`AB=AC+BC`$. Substituindo, $`AC=AC+2\,BC`$, então $`BC=0`$, o que é impossível.

Logo $`B`$ está entre $`A`$ e $`C`$. $`\blacksquare`$

### Definição (ponto médio)

O **ponto médio** de $`\overline{AB}`$ é o ponto $`M`$ entre $`A`$ e $`B`$ tal que $`\overline{AM}\equiv\overline{MB}`$.

### Proposição 2

*Todo segmento tem um único ponto médio.*

**Demonstração.** *Existência.* Por M1, há segmentos de medida $`\frac{AB}2`$. Por C3, existe $`M`$ em $`\overrightarrow{AB}`$ com $`AM=\frac{AB}2`$. Vejamos que $`M`$ está entre $`A`$ e $`B`$. Temos $`M\ne B`$, pois $`AM\neq AB`$. Como $`M`$ e $`B`$ estão na mesma semirreta de origem $`A`$, o ponto $`A`$ não está entre eles. Se $`B`$ estivesse entre $`A`$ e $`M`$, seria $`AM=AB+BM>AB`$, o que é falso. Resta $`M`$ entre $`A`$ e $`B`$, e então $`MB=AB-AM=\frac{AB}2`$.

*Unicidade.* Se $`M`$ é ponto médio, então $`AB=AM+MB=2\,AM`$, e $`AM=\frac{AB}2`$. Por C3, só há um ponto de $`\overrightarrow{AB}`$ a essa distância de $`A`$. $`\blacksquare`$

## 4. Congruência e medida de ângulos

> **C4 (transporte).** Dados um ângulo $`B\hat AC`$ e uma semirreta $`\overrightarrow{DE}`$, em cada semiplano determinado por $`\overleftrightarrow{DE}`$ existe uma única semirreta $`\overrightarrow{DF}`$ tal que $`B\hat AC\equiv E\hat DF`$.
>
> **M3.** A cada ângulo $`B\hat AC`$ corresponde um número real maior que 0 e menor que 180, a sua medida em graus, $`m(B\hat AC)`$. Dois ângulos são congruentes se, e somente se, têm a mesma medida. Para todo número real $`c`$ com $`0<c<180`$, existem ângulos de medida $`c`$.
>
> **M4 (adição).** Se a semirreta $`\overrightarrow{AD}`$ divide o ângulo $`B\hat AC`$, então $`m(B\hat AC)=m(B\hat AD)+m(D\hat AC)`$.

Uma semirreta **divide** um ângulo quando sua origem é o vértice e seus outros pontos estão no interior do ângulo.

Como a congruência de ângulos equivale à igualdade das medidas, ela também é reflexiva, simétrica e transitiva.

**Submúltiplos do grau.** $`1^\circ=60'`$ (minutos) e $`1'=60''`$ (segundos). A base 60 é uma herança da Mesopotâmia.

### Proposição 3

*Sejam $`B`$ e $`E`$ pontos do mesmo semiplano determinado por $`\overleftrightarrow{AC}`$, com $`m(C\hat AB)<m(C\hat AE)`$. Então $`\overrightarrow{AB}`$ divide $`C\hat AE`$, e os pontos $`C`$ e $`E`$ estão em lados opostos de $`\overleftrightarrow{AB}`$.*

**Demonstração.** O ponto $`E`$ não está em $`\overleftrightarrow{AB}`$: como $`B`$ e $`E`$ estão do mesmo lado de $`\overleftrightarrow{AC}`$, ele estaria em $`\overrightarrow{AB}`$, e os dois ângulos seriam iguais.

Se $`C`$ e $`E`$ estivessem do mesmo lado de $`\overleftrightarrow{AB}`$, o ponto $`E`$ estaria no interior de $`C\hat AB`$. Por M4, $`m(C\hat AB)=m(C\hat AE)+m(E\hat AB)>m(C\hat AE)`$, contra a hipótese. Logo $`C`$ e $`E`$ estão em lados opostos de $`\overleftrightarrow{AB}`$.

Então $`\overline{CE}`$ corta $`\overleftrightarrow{AB}`$ em um ponto $`X`$ entre $`C`$ e $`E`$. O ponto $`X`$ está:

- do mesmo lado de $`\overleftrightarrow{AC}`$ que $`E`$, pois $`\overline{XE}`$ não corta $`\overleftrightarrow{AC}`$ (a reta $`\overleftrightarrow{CE}`$ só corta $`\overleftrightarrow{AC}`$ em $`C`$);
- do mesmo lado de $`\overleftrightarrow{AE}`$ que $`C`$, pelo mesmo motivo.

Portanto $`X`$ está no interior de $`C\hat AE`$. Além disso, $`X`$ está do mesmo lado de $`\overleftrightarrow{AC}`$ que $`B`$, logo $`X\in\overrightarrow{AB}`$. A semirreta $`\overrightarrow{AB}=\overrightarrow{AX}`$ divide $`C\hat AE`$. $`\blacksquare`$

## 5. Ângulos suplementares adjacentes

### Definição

Sejam $`B\hat AC`$ um ângulo e $`D`$ um ponto tal que $`A`$ está entre $`C`$ e $`D`$. Os ângulos $`B\hat AC`$ e $`B\hat AD`$ são **suplementares adjacentes**.

![Ângulos suplementares adjacentes e classificação](figura-2.png)

### Teorema 1

*A soma das medidas de dois ângulos suplementares adjacentes é $`180^\circ`$.*

**Demonstração.** Sejam $`x=m(B\hat AC)`$ e $`y=m(B\hat AD)`$. Mostremos que $`x+y<180`$ e $`x+y>180`$ são impossíveis. Note que $`C`$ e $`D`$ estão em lados opostos de $`\overleftrightarrow{AB}`$, pois $`A`$ está entre eles.

*Caso $`x+y<180`$.* Por M3 e C4, existe $`E`$, do mesmo lado de $`\overleftrightarrow{AC}`$ que $`B`$, com $`m(C\hat AE)=x+y`$. Como $`x<x+y`$, a Proposição 3 garante que $`\overrightarrow{AB}`$ divide $`C\hat AE`$ e que $`C`$ e $`E`$ estão em lados opostos de $`\overleftrightarrow{AB}`$. Por M4, $`m(B\hat AE)=y`$. Assim, $`E`$ e $`D`$ estão do mesmo lado de $`\overleftrightarrow{AB}`$, e $`B\hat AE\equiv B\hat AD`$. Pela unicidade em C4, $`\overrightarrow{AE}=\overrightarrow{AD}`$. Mas $`D\in\overleftrightarrow{AC}`$ e $`E\notin\overleftrightarrow{AC}`$. Contradição.

*Caso $`x+y>180`$.* Temos $`0<180-x<y`$. Existe $`E`$, do mesmo lado de $`\overleftrightarrow{AB}`$ que $`D`$, com $`m(B\hat AE)=180-x`$. Pela Proposição 3, com a reta $`\overleftrightarrow{AB}`$ no papel de $`\overleftrightarrow{AC}`$, a semirreta $`\overrightarrow{AE}`$ divide $`B\hat AD`$. Em particular, $`E`$ está do mesmo lado de $`\overleftrightarrow{AC}`$ que $`B`$. Além disso, $`C`$ e $`E`$ estão em lados opostos de $`\overleftrightarrow{AB}`$. Como na demonstração da Proposição 3, segue que $`\overrightarrow{AB}`$ divide $`C\hat AE`$. Por M4, $`m(C\hat AE)=x+(180-x)=180`$, o que contradiz M3.

Resta $`x+y=180`$. $`\blacksquare`$

### Ângulo nulo e ângulo raso

Agora é natural ampliar a definição da Aula 1. Se os lados são semirretas coincidentes, o ângulo é **nulo** e mede $`0^\circ`$. Se são semirretas opostas, o ângulo é **raso** e mede $`180^\circ`$.

### Nomenclatura

| Nome | Condição |
|---|---|
| Ângulo reto | medida igual a $`90^\circ`$ |
| Ângulo agudo | medida entre $`0^\circ`$ e $`90^\circ`$ |
| Ângulo obtuso | medida entre $`90^\circ`$ e $`180^\circ`$ |
| Ângulos complementares | a soma das medidas é $`90^\circ`$ |
| Ângulos suplementares | a soma das medidas é $`180^\circ`$ |

### Proposição 4

*(a) Se dois ângulos suplementares adjacentes são congruentes, cada um deles é reto. (b) Suplementos de ângulos congruentes são congruentes.*

**Demonstração.** (a) Pelo Teorema 1, $`x+x=180`$, então $`x=90`$. (b) Se $`x=y`$, então $`180-x=180-y`$. $`\blacksquare`$

Euclides usava a parte (a) como **definição** de ângulo reto: um ângulo congruente ao seu suplementar adjacente.

## 6. Construções com régua e compasso

![Transporte de um ângulo com régua e compasso](figura-3.png)

**Transportar um segmento.** Abra o compasso com as pontas em $`A`$ e $`B`$. Sem mudar a abertura, coloque a ponta seca em $`C`$ e marque o ponto $`E`$ sobre a semirreta $`\overrightarrow{CD}`$. Então $`\overline{CE}\equiv\overline{AB}`$.

**Transportar um ângulo** $`\hat A`$ para uma semirreta de origem $`P`$:

1. Com centro em $`A`$, trace um arco que corte os lados do ângulo em $`E`$ e $`F`$.
2. Com a mesma abertura e centro em $`P`$, trace um arco que corte a semirreta em $`G`$.
3. Abra o compasso com a medida $`EF`$. Com centro em $`G`$, corte o segundo arco em $`H`$.
4. Trace $`\overrightarrow{PH}`$. O ângulo $`G\hat PH`$ é congruente a $`\hat A`$.

A justificativa do passo 4 usa congruência de triângulos, assunto da Aula 3. Por enquanto, confira com um transferidor.

## 7. Exemplos resolvidos

**Exemplo 1 (razão entre partes).** $`B`$ está entre $`A`$ e $`C`$, $`AC=20`$ e $`BC=3\,AB`$. Calcule $`AB`$ e $`BC`$.

Por M2, $`AB+3\,AB=20`$. Logo $`AB=5`$ e $`BC=15`$.

**Exemplo 2 (atenção à posição).** $`A`$, $`B`$ e $`C`$ são colineares, $`AB=7`$ e $`BC=3`$. Calcule $`AC`$.

- Se $`B`$ está entre $`A`$ e $`C`$: $`AC=7+3=10`$.
- Se $`C`$ está entre $`A`$ e $`B`$: $`AC=7-3=4`$.
- $`A`$ não pode estar entre $`B`$ e $`C`$, pois $`BC<AB`$.

Há duas respostas: 10 ou 4.

**Exemplo 3 (mudança de unidade).** $`\overline{CD}\equiv3\,\overline{AB}`$ e $`\overline{CD}\equiv4\,\overline{EF}`$. Tomando $`\overline{AB}`$ como unidade, qual é a medida de $`\overline{EF}`$?

Com $`AB=1`$, $`CD=3`$ e $`EF=\frac34`$.

**Exemplo 4 (comensuráveis).** Um segmento mede 0,9 m e outro mede 2,4 m. Encontre o maior segmento que cabe um número inteiro de vezes em ambos.

Em decímetros, as medidas são 9 e 24, e $`\mathrm{mdc}(9,24)=3`$. O segmento de 0,3 m cabe 3 vezes no primeiro e 8 vezes no segundo. A razão entre eles é $`\frac83`$.

**Exemplo 5 (pontos médios).** $`B`$ está entre $`A`$ e $`C`$, $`AB=6`$ e $`BC=10`$. Se $`M`$ e $`N`$ são os pontos médios de $`\overline{AB}`$ e $`\overline{BC}`$, calcule $`MN`$.

$`B`$ está entre $`M`$ e $`N`$, então $`MN=MB+BN=3+5=8`$. Em geral, $`MN=\frac{AB+BC}2=\frac{AC}2`$.

**Exemplo 6 (semirreta que divide um ângulo).** $`\overrightarrow{AD}`$ divide $`B\hat AC`$, que mede $`74^\circ`$. A medida de $`B\hat AD`$ supera o dobro da medida de $`D\hat AC`$ em $`8^\circ`$. Calcule as duas.

Com $`x=m(D\hat AC)`$, M4 dá $`x+(2x+8)=74`$, então $`x=22`$. Os ângulos medem $`22^\circ`$ e $`52^\circ`$.

**Exemplo 7 (suplemento e complemento).** O suplemento de um ângulo supera o dobro do seu complemento em $`20^\circ`$. Quanto mede o ângulo?

$`180-x=2(90-x)+20`$ dá $`180-x=200-2x`$, então $`x=20`$. O ângulo mede $`20^\circ`$.

**Exemplo 8 (graus, minutos e segundos).** Calcule o complemento de $`37^\circ25'40''`$.

Escreva $`90^\circ=89^\circ59'60''`$. Subtraindo cada parte: $`52^\circ34'20''`$.

**Exemplo 9 (relógio).** Qual é o menor ângulo entre os ponteiros às 2h20?

O ponteiro dos minutos anda $`6^\circ`$ por minuto: $`20\cdot6=120^\circ`$. O das horas anda $`30^\circ`$ por hora, ou $`0{,}5^\circ`$ por minuto: $`2\cdot30+20\cdot0{,}5=70^\circ`$. O ângulo é $`120^\circ-70^\circ=50^\circ`$.

## 8. Erros comuns

- **Trocar "igual" por "congruente".** $`\overline{AB}\equiv\overline{CD}`$ não diz que os segmentos são o mesmo conjunto de pontos.
- **Escrever $`\overline{AB}=5`$.** O segmento é um conjunto; quem vale 5 é a medida: $`AB=5`$.
- **Somar medidas sem conhecer a ordem dos pontos.** $`AC=AB+BC`$ exige $`B`$ entre $`A`$ e $`C`$.
- **Concluir que $`B`$ é ponto médio só porque $`AB=BC`$.** Falta verificar que $`B`$ está entre $`A`$ e $`C`$.
- **Pensar que ângulos suplementares são sempre adjacentes.** Dois ângulos de $`70^\circ`$ e $`110^\circ`$ são suplementares em qualquer posição.
- **Parar o ponteiro das horas.** Às 2h20 ele já passou do 2.

## 9. Resumo

- Congruência é uma relação de equivalência; congruente não quer dizer igual.
- Segmentos e ângulos podem ser transportados, e a cópia é única em cada semirreta ou semiplano.
- Congruência equivale à igualdade das medidas.
- Medidas se somam quando há um ponto entre as extremidades, ou uma semirreta que divide o ângulo.
- Todo segmento tem um único ponto médio.
- Ângulos suplementares adjacentes somam $`180^\circ`$.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) dois segmentos congruentes são o mesmo conjunto de pontos;  
   (b) se $`AB=BC`$, então $`B`$ é o ponto médio de $`\overline{AC}`$;  
   (c) dois ângulos agudos podem ser suplementares;  
   (d) todo ângulo obtuso tem complemento;  
   (e) é possível que $`AB=2\,BA`$;  
   (f) se dois ângulos são suplementares e congruentes, ambos são retos.
2. Classifique os ângulos de $`37^\circ`$, $`90^\circ`$ e $`128^\circ`$. Dê o suplemento de cada um e, quando existir um ângulo complementar não nulo, o complemento.
3. $`B`$ está entre $`A`$ e $`C`$, $`AC=24`$ e $`BC`$ supera $`AB`$ em 4. Calcule $`AB`$ e $`BC`$.
4. Os pontos $`A`$, $`B`$, $`C`$ e $`D`$ estão nessa ordem em uma reta. Se $`AD=35`$, $`AB=2\,BC`$ e $`CD=BC+3`$, calcule $`AB`$, $`BC`$ e $`CD`$.

**Nível 2: aplicação**

5. $`\overline{CD}\equiv3\,\overline{AB}`$ e $`\overline{CD}\equiv7\,\overline{EF}`$. Determine a medida de $`\overline{EF}`$ na unidade $`\overline{AB}`$ e a medida de $`\overline{AB}`$ na unidade $`\overline{EF}`$.
6. $`A`$, $`B`$ e $`C`$ são colineares, $`AB=9`$ e $`BC=4`$. Quais são os valores possíveis de $`AC`$? E da distância entre os pontos médios de $`\overline{AB}`$ e $`\overline{BC}`$?
7. O suplemento de um ângulo é o quádruplo do seu complemento. Quanto mede o ângulo?
8. Dois ângulos suplementares adjacentes têm medidas na razão de 2 para 7. Calcule as medidas.
9. Qual é o menor ângulo formado pelos ponteiros de um relógio às 4h10?
10. Calcule o complemento e o suplemento de $`41^\circ37'12''`$.

**Nível 3: demonstração**

11. $`A`$, $`B`$, $`C`$ e $`D`$ estão nessa ordem em uma reta e $`\overline{AC}\equiv\overline{BD}`$. Prove que $`\overline{AB}\equiv\overline{CD}`$ e que $`\overline{BC}`$ e $`\overline{AD}`$ têm o mesmo ponto médio.
12. Duas retas concorrentes formam quatro ângulos. Prove que, se um deles é reto, os outros três também são.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Falsa: têm a mesma medida, mas podem estar em lugares diferentes. (b) Falsa: os três pontos podem não ser colineares. (c) Falsa: a soma é menor que $`90^\circ+90^\circ=180^\circ`$. (d) Falsa: a medida já passa de $`90^\circ`$. (e) Falsa: $`AB=BA`$, e $`AB=2\,AB`$ daria $`AB=0`$, mas a medida é positiva. (f) Verdadeira: $`2x=180`$ dá $`x=90`$.
2. $`37^\circ`$: agudo, suplemento $`143^\circ`$ e complemento $`53^\circ`$. $`90^\circ`$: reto, suplemento $`90^\circ`$; só o ângulo nulo o completa até $`90^\circ`$. $`128^\circ`$: obtuso, suplemento $`52^\circ`$, sem complemento.
3. $`AB+(AB+4)=24`$, então $`AB=10`$ e $`BC=14`$.
4. Com $`BC=x`$: $`2x+x+(x+3)=35`$, então $`x=8`$. $`AB=16`$, $`BC=8`$ e $`CD=11`$.
5. Com $`AB=1`$: $`CD=3`$ e $`EF=\frac37`$. Com $`EF=1`$: $`CD=7`$ e $`AB=\frac73`$. As duas medidas são inversas.
6. Se $`B`$ está entre $`A`$ e $`C`$: $`AC=13`$, e a distância entre os pontos médios é $`4{,}5+2=6{,}5`$. Se $`C`$ está entre $`A`$ e $`B`$: $`AC=5`$, e a distância é $`4{,}5-2=2{,}5`$. Nos dois casos, ela é a metade de $`AC`$.
7. $`180-x=4(90-x)`$ dá $`3x=180`$, então $`x=60`$. O ângulo mede $`60^\circ`$.
8. $`2k+7k=180`$, então $`k=20`$. Os ângulos medem $`40^\circ`$ e $`140^\circ`$.
9. Horas: $`4\cdot30+10\cdot0{,}5=125^\circ`$. Minutos: $`10\cdot6=60^\circ`$. O ângulo é $`65^\circ`$.
10. Complemento: $`89^\circ59'60''-41^\circ37'12''=48^\circ22'48''`$. Suplemento: $`179^\circ59'60''-41^\circ37'12''=138^\circ22'48''`$.
11. Por M2, $`AC=AB+BC`$ e $`BD=BC+CD`$. Como $`AC=BD`$, cancelando $`BC`$, temos $`AB=CD`$. Seja $`M`$ o ponto médio de $`\overline{BC}`$. Então $`M`$ está entre $`A`$ e $`D`$, com $`AM=AB+BM`$ e $`MD=MC+CD`$. Como $`AB=CD`$ e $`BM=MC`$, resulta $`AM=MD`$, e $`M`$ é o ponto médio de $`\overline{AD}`$.
12. Sejam $`C`$, $`A`$ e $`D`$ em uma das retas, com $`A`$ entre $`C`$ e $`D`$, e $`B`$, $`A`$ e $`E`$ na outra, com $`A`$ entre $`B`$ e $`E`$. Suponha $`m(B\hat AC)=90^\circ`$. Os ângulos $`B\hat AC`$ e $`B\hat AD`$ são suplementares adjacentes, logo $`m(B\hat AD)=90^\circ`$. Também são suplementares adjacentes $`C\hat AB`$ e $`C\hat AE`$, logo $`m(C\hat AE)=90^\circ`$. Por fim, $`C\hat AE`$ e $`E\hat AD`$ são suplementares adjacentes, logo $`m(E\hat AD)=90^\circ`$.

</details>

## No computador

[`aula02.py`](aula02.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 1](../aula-01-nocoes-elementares) | [Início](../README.md) | [Aula 3](../aula-03-triangulos-congruencia)
