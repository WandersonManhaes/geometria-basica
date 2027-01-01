# Aula 10 – Semelhança de triângulos

**Conteúdo:** definição de semelhança, lema fundamental, casos AA, LAL e LLL, razão entre elementos correspondentes, medidas indiretas e potência de um ponto.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- reconhecer triângulos semelhantes e escrever a correspondência na ordem correta;
- demonstrar e aplicar os casos AA, LAL e LLL;
- calcular medidas desconhecidas por proporção;
- medir distâncias inacessíveis;
- demonstrar e usar a potência de um ponto em relação a um círculo.

**A ideia.** Triângulos congruentes têm a mesma forma e o mesmo tamanho. Triângulos **semelhantes** têm a mesma forma, e um é ampliação ou redução do outro. Com semelhança, um triângulo desenhado no papel permite medir a altura de um prédio ou a largura de um rio.

## 1. Definição

### Definição (triângulos semelhantes)

Dois triângulos são **semelhantes** se há uma correspondência entre os vértices em que os ângulos correspondentes são congruentes e os lados correspondentes são proporcionais. Escreve-se $`ABC\sim DEF`$ quando $`A\leftrightarrow D`$, $`B\leftrightarrow E`$ e $`C\leftrightarrow F`$, isto é,

```math
\hat A=\hat D,\quad\hat B=\hat E,\quad\hat C=\hat F\qquad\text{e}\qquad\frac{DE}{AB}=\frac{EF}{BC}=\frac{FD}{CA}=k.
```

O número $`k`$ é a **razão de semelhança** de $`ABC`$ para $`DEF`$. Se $`k>1`$, $`DEF`$ é uma ampliação. Se $`k<1`$, uma redução. No sentido contrário, a razão é $`\frac1k`$.

**A ordem das letras importa.** Ela diz quem corresponde a quem. De $`ABC\sim DEF`$, lê-se a proporção sem olhar o desenho: 1ª e 2ª letras com 1ª e 2ª letras, e assim por diante.

**Como achar os lados correspondentes.** São os **opostos a ângulos congruentes**.

![Triângulos semelhantes: mesma forma, tamanhos diferentes](figura-1.png)

### Proposição 1

*(a) Todo triângulo é semelhante a si mesmo. (b) Se $`ABC\sim DEF`$, então $`DEF\sim ABC`$. (c) Se $`ABC\sim DEF`$ e $`DEF\sim GHI`$, então $`ABC\sim GHI`$. (d) Triângulos congruentes são os semelhantes de razão 1.*

**Demonstração.** As congruências de ângulos passam de um triângulo ao outro. As razões são, respectivamente, $`1`$, $`\frac1k`$ e o produto $`k\,k'`$. Com $`k=1`$, lados e ângulos correspondentes são congruentes. $`\blacksquare`$

A definição tem seis condições. Como na congruência, bem menos já garante as outras.

## 2. O lema fundamental

### Lema 1

*No triângulo $`ABC`$, sejam $`D`$ em $`\overline{AB}`$ e $`E`$ em $`\overline{AC}`$, diferentes dos vértices. Se $`\overleftrightarrow{DE}\parallel\overleftrightarrow{BC}`$, então $`ADE\sim ABC`$, e em particular*

```math
\frac{AD}{AB}=\frac{AE}{AC}=\frac{DE}{BC}.
```

**Demonstração.** *Ângulos.* $`\hat A`$ é comum, e $`A\hat DE=\hat B`$ e $`A\hat ED=\hat C`$ são correspondentes das paralelas.

*Lados.* A primeira igualdade é o teorema de Tales (Corolário 2 da Aula 8). Para a segunda, trace por $`E`$ a paralela a $`\overleftrightarrow{AB}`$, que corta $`\overline{BC}`$ em $`F`$. O quadrilátero $`DBFE`$ é um paralelogramo, e $`DE=BF`$. Por Tales, no vértice $`C`$, $`\frac{CF}{CB}=\frac{CE}{CA}`$. Subtraindo de 1 os dois lados, $`\frac{BF}{BC}=\frac{AE}{AC}`$. Logo, $`\frac{DE}{BC}=\frac{AE}{AC}`$. $`\blacksquare`$

O teorema de Tales compara pedaços dos lados cortados. O lema acrescenta o que faltava: a razão entre os **segmentos paralelos**.

![O lema fundamental e a paralela auxiliar](figura-2.png)

## 3. Os casos de semelhança

As três demonstrações seguem o mesmo plano: **construir dentro do triângulo maior uma cópia do menor**, usando o lema.

### Teorema 1 (AA)

*Se dois ângulos de um triângulo são congruentes a dois ângulos de outro, então os triângulos são semelhantes.*

**Demonstração.** Sejam $`\hat A=\hat A'`$ e $`\hat B=\hat B'`$. Se $`AB=A'B'`$, os triângulos são congruentes por ALA. Senão, troque os nomes, se preciso, para que $`A'B'<AB`$.

Marque $`D`$ em $`\overline{AB}`$ com $`AD=A'B'`$, e trace por $`D`$ a paralela a $`\overleftrightarrow{BC}`$, que corta $`\overline{AC}`$ em $`E`$. Então $`A\hat DE=\hat B=\hat B'`$. Por ALA, $`ADE\equiv A'B'C'`$. Pelo lema, $`ADE\sim ABC`$. Logo, $`A'B'C'\sim ABC`$. $`\blacksquare`$

O terceiro ângulo não precisa ser verificado: a soma é $`180^\circ`$ nos dois.

**Consequências imediatas.** São semelhantes entre si:

- todos os triângulos equiláteros;
- todos os triângulos retângulos isósceles;
- dois triângulos retângulos com um ângulo agudo congruente.

### Teorema 2 (LAL)

*Se $`\hat A=\hat A'`$ e $`\frac{A'B'}{AB}=\frac{A'C'}{AC}`$, então $`A'B'C'\sim ABC`$.*

**Demonstração.** Seja $`k`$ a razão comum. Se $`k=1`$, há congruência por LAL. Senão, podemos supor $`k<1`$, trocando os nomes se preciso. Marque $`D`$ em $`\overline{AB}`$ e $`E`$ em $`\overline{AC}`$ com $`AD=A'B'`$ e $`AE=A'C'`$. Como $`\frac{AD}{AB}=\frac{AE}{AC}`$, a recíproca do teorema de Tales (Teorema 2 da Aula 8) dá $`\overleftrightarrow{DE}\parallel\overleftrightarrow{BC}`$. Pelo lema, $`ADE\sim ABC`$. Por LAL de congruência, $`ADE\equiv A'B'C'`$. $`\blacksquare`$

O ângulo deve ser o **formado** pelos dois lados proporcionais.

### Teorema 3 (LLL)

*Se $`\frac{A'B'}{AB}=\frac{B'C'}{BC}=\frac{C'A'}{CA}`$, então $`A'B'C'\sim ABC`$.*

**Demonstração.** Seja $`k`$ a razão comum. Se $`k=1`$, há congruência por LLL. Senão, suponha $`k<1`$, e construa $`D`$ e $`E`$ como antes. De novo, $`\overleftrightarrow{DE}\parallel\overleftrightarrow{BC}`$, e $`ADE\sim ABC`$ com razão $`k`$. Em particular, $`DE=k\cdot BC=B'C'`$. Por LLL, $`ADE\equiv A'B'C'`$. $`\blacksquare`$

| Caso | O que verificar |
|---|---|
| AA | dois ângulos |
| LAL | dois pares de lados proporcionais e o ângulo entre eles |
| LLL | três pares de lados proporcionais |

Na prática, o AA resolve a maioria dos problemas. Procure ângulos comuns, opostos pelo vértice, correspondentes e alternos de paralelas, ângulos retos e inscritos no mesmo arco.

### Três desenhos que se repetem

![Paralela, borboleta e antiparalela](figura-3.png)

- **Paralela:** $`ADE\sim ABC`$.
- **Borboleta:** $`\overline{AB}\parallel\overline{DC}`$, com $`\overline{AC}`$ e $`\overline{BD}`$ cortando-se em $`P`$. Os alternos internos dão $`PAB\sim PCD`$.
- **Antiparalela:** $`A\hat DE=\hat C`$, com $`\hat A`$ comum. Aqui, $`ADE\sim ACB`$: a ordem muda! $`D`$ corresponde a $`C`$, e $`\overline{DE}`$ **não** é paralelo a $`\overline{BC}`$, em geral.

## 4. Tudo aumenta na mesma razão

### Proposição 2

*Se $`ABC\sim DEF`$ com razão $`k`$, então também estão na razão $`k`$ as alturas, as medianas e as bissetrizes correspondentes, e os perímetros.*

**Demonstração.** *Alturas.* Sejam $`R`$ e $`S`$ os pés das alturas de $`A`$ e de $`D`$. Se $`\hat B`$ é reto, as alturas são os próprios lados $`\overline{AB}`$ e $`\overline{DE}`$. Senão, os triângulos $`ABR`$ e $`DES`$ têm um ângulo reto e os ângulos em $`B`$ e $`E`$ congruentes (são $`\hat B`$ e $`\hat E`$, ou seus suplementos, se obtusos). Por AA, são semelhantes, com razão $`\frac{DE}{AB}=k`$. Logo $`DS=k\cdot AR`$.

*Medianas.* Sejam $`M`$ e $`N`$ os pontos médios de $`\overline{BC}`$ e $`\overline{EF}`$. Como $`\frac{EN}{BM}=\frac{EF}{BC}=k=\frac{DE}{AB}`$ e $`\hat B=\hat E`$, $`ABM\sim DEN`$ por LAL, com razão $`k`$.

*Bissetrizes.* Se $`\overline{AX}`$ e $`\overline{DY}`$ são as bissetrizes, $`ABX`$ e $`DEY`$ têm os ângulos $`\frac{\hat A}2=\frac{\hat D}2`$ e $`\hat B=\hat E`$. São semelhantes por AA.

*Perímetros.* $`k\,AB+k\,BC+k\,CA=k\,(AB+BC+CA)`$. $`\blacksquare`$

As **áreas** não seguem essa regra: a razão é $`k^2`$, como veremos na Aula 12.

## 5. Potência de um ponto

### Teorema 4

*Seja $`P`$ um ponto fora de um círculo ou no seu interior.*

*(a) Se duas retas por $`P`$ cortam o círculo, uma em $`A`$ e $`B`$, e outra em $`C`$ e $`D`$, então $`PA\cdot PB=PC\cdot PD`$.*

*(b) Se $`P`$ é exterior, $`\overleftrightarrow{PT}`$ é tangente em $`T`$ e uma secante por $`P`$ corta o círculo em $`A`$ e $`B`$, então $`PT^2=PA\cdot PB`$.*

**Demonstração.** (a) Trace $`\overline{AD}`$ e $`\overline{CB}`$, e compare $`PAD`$ e $`PCB`$.

- *$`P`$ no interior.* Os ângulos em $`P`$ são opostos pelo vértice. $`P\hat DA`$ e $`P\hat BC`$ são inscritos no mesmo arco $`AC`$.
- *$`P`$ no exterior*, com $`A`$ entre $`P`$ e $`B`$, e $`C`$ entre $`P`$ e $`D`$. O ângulo $`\hat P`$ é comum, e $`P\hat DA=C\hat DA`$ e $`P\hat BC=A\hat BC`$ são inscritos no mesmo arco $`AC`$.

Nos dois casos, $`PAD\sim PCB`$ por AA. Logo, $`\frac{PA}{PC}=\frac{PD}{PB}`$, que é a igualdade pedida.

(b) Seja $`A`$ entre $`P`$ e $`B`$. Os triângulos $`PTA`$ e $`PBT`$ têm $`\hat P`$ comum. O ângulo $`P\hat TA`$, formado pela tangente e pela corda $`\overline{TA}`$, mede a metade do arco $`TA`$ no seu interior (Teorema 3 da Aula 7), e $`P\hat BT`$, inscrito, também. Por AA, $`PTA\sim PBT`$, e $`\frac{PT}{PB}=\frac{PA}{PT}`$. $`\blacksquare`$

O produto **não depende da reta** escolhida, só de $`P`$ e do círculo. É a **potência** de $`P`$. Calcule-a com a reta que passa pelo centro: se $`OP=d`$ e o raio é $`r`$, as distâncias de $`P`$ aos dois pontos são $`d+r`$ e $`|d-r|`$, e

```math
PA\cdot PB=|d^2-r^2|.
```

![Potência de um ponto: três situações, um só produto](figura-4.png)

## 6. Exemplos resolvidos

**Exemplo 1 (razão).** Os lados de um triângulo são 6, 8 e 12, e os de outro, 9, 12 e 18. São semelhantes?

$`\frac96=\frac{12}8=\frac{18}{12}=\frac32`$. Sim, por LLL, com razão $`\frac32`$. Compare sempre o menor com o menor, o médio com o médio e o maior com o maior.

**Exemplo 2 (sombra).** Uma estaca vertical de 1,5 m faz uma sombra de 2 m. No mesmo instante, a sombra de um prédio mede 24 m. Qual é a altura do prédio?

Os raios de sol são praticamente paralelos, e os triângulos são retângulos com um ângulo agudo congruente. $`\frac h{1{,}5}=\frac{24}2`$, e $`h=18`$ m.

**Exemplo 3 (paralela).** Em $`ABC`$, $`\overline{DE}\parallel\overline{BC}`$, $`AD=4`$, $`DB=2`$ e $`DE=6`$. Calcule $`BC`$.

$`\frac{DE}{BC}=\frac{AD}{AB}=\frac46`$, e $`BC=9`$. Cuidado: a razão usa $`AB=6`$, e não $`DB=2`$.

**Exemplo 4 (borboleta).** As bases de um trapézio são $`AB=6`$ e $`CD=9`$, e as diagonais se cortam em $`P`$. Se $`AP=4`$, calcule $`PC`$.

$`PAB\sim PCD`$, e $`\frac{PC}{PA}=\frac{CD}{AB}=\frac32`$. Logo, $`PC=6`$.

**Exemplo 5 (antiparalela).** Em $`ABC`$, $`AB=12`$, $`AC=9`$ e $`BC=10{,}5`$. $`D`$ está em $`\overline{AB}`$, com $`AD=3`$, e $`E`$ em $`\overline{AC}`$, com $`AE=4`$. Calcule $`DE`$.

$`\frac{AD}{AB}=\frac14`$ e $`\frac{AE}{AC}=\frac49`$: não são iguais, e $`\overline{DE}`$ não é paralelo a $`\overline{BC}`$. Mas $`\frac{AD}{AC}=\frac39=\frac13`$ e $`\frac{AE}{AB}=\frac4{12}=\frac13`$. Por LAL, $`ADE\sim ACB`$, com razão $`\frac13`$, e $`DE=\frac{CB}3=3{,}5`$.

**Exemplo 6 (largura de um rio).** De um ponto $`B`$ na margem, vê-se uma árvore $`A`$ na margem oposta, na direção perpendicular ao rio. Andando pela margem, marcam-se $`C`$, com $`BC=20`$ m, e $`D`$, com $`C`$ entre $`B`$ e $`D`$ e $`CD=5`$ m. De $`D`$, caminha-se para longe do rio, na perpendicular, até o ponto $`E`$ alinhado com $`C`$ e $`A`$. Mede-se $`DE=12`$ m. Qual é a largura $`AB`$?

$`ABC`$ e $`EDC`$ têm ângulos retos em $`B`$ e $`D`$ e ângulos opostos pelo vértice em $`C`$. $`\frac{AB}{ED}=\frac{BC}{DC}=4`$, e $`AB=48`$ m.

**Exemplo 7 (quadrado inscrito).** Um triângulo tem base 12 e altura 6, e os ângulos da base são agudos. Um quadrado tem um lado sobre a base e os outros dois vértices nos outros lados. Calcule o lado $`x`$.

O lado de cima do quadrado é paralelo à base e forma um triângulo menor, semelhante ao original, de base $`x`$ e altura $`6-x`$. Pela Proposição 2, $`\frac x{12}=\frac{6-x}6`$, e $`x=4`$.

**Exemplo 8 (cordas).** Duas cordas $`\overline{AB}`$ e $`\overline{CD}`$ se cortam em $`P`$, com $`PA=3`$, $`PB=8`$ e $`PC=4`$. Calcule $`PD`$.

$`3\cdot8=4\cdot PD`$, e $`PD=6`$.

**Exemplo 9 (tangente).** O centro de um círculo de raio 5 está a 13 de $`P`$. Quanto mede o segmento tangente traçado de $`P`$?

A potência é $`13^2-5^2=144`$, e $`PT=12`$.

Repare no que aconteceu. O triângulo $`OTP`$ é retângulo em $`T`$, e obtivemos $`PT^2=OP^2-OT^2`$, isto é, $`OP^2=OT^2+PT^2`$. É o **teorema de Pitágoras**, que será o centro da próxima aula.

## 7. Erros comuns

- **Escrever a correspondência fora de ordem.** A proporção montada a partir dela sai errada.
- **Trocar o lado inteiro por um pedaço** ao aplicar o lema. $`\frac{AD}{DB}`$ não é a razão entre $`DE`$ e $`BC`$.
- **Supor paralelismo** porque há um triângulo dentro do outro.
- **Usar LAL com um ângulo que não está entre os lados.**
- **Somar em vez de multiplicar.** Aumentar todos os lados em 2 cm não dá um triângulo semelhante, em geral. Multiplicar todos por 2 dá.
- **Medir a potência a partir do círculo.** Em $`PA\cdot PB`$, as duas distâncias são medidas de $`P`$. Em uma secante externa, não é $`PA\cdot AB`$.

## 8. Resumo

- $`ABC\sim DEF`$: ângulos congruentes e lados proporcionais, na ordem das letras.
- Uma paralela a um lado forma um triângulo semelhante ao original.
- Casos: AA, LAL e LLL.
- Alturas, medianas, bissetrizes e perímetros ficam na mesma razão dos lados.
- $`PA\cdot PB=PC\cdot PD=|d^2-r^2|`$. Na tangente, $`PT^2=PA\cdot PB`$.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) triângulos congruentes são semelhantes;  
   (b) todos os triângulos isósceles são semelhantes entre si;  
   (c) todos os triângulos retângulos isósceles são semelhantes entre si;  
   (d) se dois triângulos têm dois pares de lados proporcionais e um par de ângulos congruentes, são semelhantes;  
   (e) se $`ABC\sim DEF`$, então $`\frac{AB}{DE}=\frac{AC}{DF}`$.
2. $`ABC\sim DEF`$, com $`AB=6`$, $`BC=8`$, $`CA=10`$ e $`DE=9`$. Calcule $`EF`$, $`FD`$ e os perímetros.
3. Os triângulos são semelhantes? Por qual caso? (a) Um tem ângulos de $`50^\circ`$ e $`60^\circ`$, e o outro, de $`60^\circ`$ e $`70^\circ`$; (b) um tem lados 3, 4 e 6, e o outro, 6, 8 e 11; (c) um tem lados 4 e 6 que formam $`40^\circ`$, e o outro, lados 6 e 9 que formam $`40^\circ`$.
4. Os lados de um triângulo medem 5, 6 e 9. Um triângulo semelhante tem perímetro 50. Calcule seus lados.

**Nível 2: aplicação**

5. Uma pessoa de 1,60 m está a 6 m de um poste cuja lâmpada fica a 4 m do chão. Quanto mede a sombra da pessoa?
6. As bases de um trapézio são $`AB=10`$ e $`CD=6`$. As diagonais se cortam em $`P`$, e $`AC=12`$. Calcule $`AP`$ e $`PC`$.
7. Um triângulo tem base 20 e altura 10, e os ângulos da base são agudos. Um retângulo tem um lado sobre a base e os outros dois vértices nos outros lados do triângulo. A base do retângulo é o dobro da altura. Calcule suas dimensões.
8. De um ponto $`P`$ exterior a um círculo, uma secante encontra-o em $`A`$ e depois em $`B`$, com $`PA=5`$ e $`AB=15`$. Calcule o segmento tangente traçado de $`P`$. Outra secante encontra o círculo em $`C`$, com $`PC=8`$, e depois em $`D`$. Calcule $`CD`$.
9. Em $`ABC`$, $`AB=9`$, $`AC=6`$ e $`BC=12`$. $`D`$ é o ponto de $`\overline{AB}`$ tal que $`A\hat CD=\hat B`$. Calcule $`AD`$, $`DB`$ e $`CD`$.

**Nível 3: demonstração**

10. Em um triângulo acutângulo $`ABC`$, $`\overline{AD}`$ e $`\overline{BE}`$ são alturas. Prove que $`CDE\sim CAB`$.
11. Sejam $`\overline{AH}`$ a altura relativa a $`\overline{BC}`$ e $`R`$ o circunraio de um triângulo $`ABC`$ com $`\hat B`$ e $`\hat C`$ agudos. Prove que $`AB\cdot AC=2R\cdot AH`$. *Sugestão:* trace o diâmetro $`\overline{AA'}`$ do círculo circunscrito.
12. (**Recíproca da potência.**) Os segmentos $`\overline{AB}`$ e $`\overline{CD}`$, de retas distintas, cortam-se em um ponto $`P`$ interior a ambos, e $`PA\cdot PB=PC\cdot PD`$. Prove que $`A`$, $`B`$, $`C`$ e $`D`$ estão em um mesmo círculo.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Verdadeira: razão 1. (b) Falsa: um equilátero e um retângulo isósceles são isósceles e têm ângulos diferentes. (c) Verdadeira: os ângulos são $`45^\circ`$, $`45^\circ`$ e $`90^\circ`$. (d) Falsa: o ângulo deve ser o formado pelos dois lados. (e) Verdadeira: são as razões entre lados correspondentes, ambas iguais a $`\frac1k`$.
2. $`k=\frac96=\frac32`$. $`EF=12`$, $`FD=15`$. Perímetros: 24 e $`36=\frac32\cdot24`$.
3. (a) Sim, por AA: o terceiro ângulo do primeiro é $`70^\circ`$. (b) Não: $`\frac63=\frac84=2`$, mas $`\frac{11}6\ne2`$. (c) Sim, por LAL: $`\frac64=\frac96`$.
4. O perímetro é 20, e $`k=\frac{50}{20}=2{,}5`$. Lados: $`12{,}5`$, 15 e $`22{,}5`$.
5. Seja $`x`$ a sombra. Os triângulos da pessoa e do poste são retângulos e têm em comum o ângulo na ponta da sombra: $`\frac x{x+6}=\frac{1{,}6}4`$. Então $`4x=1{,}6x+9{,}6`$, e $`x=4`$ m.
6. $`PAB\sim PCD`$, e $`\frac{AP}{PC}=\frac{10}6=\frac53`$. Como $`AP+PC=12`$, $`AP=7{,}5`$ e $`PC=4{,}5`$.
7. Seja $`x`$ a altura do retângulo. O triângulo de cima tem base $`2x`$ e altura $`10-x`$: $`\frac{2x}{20}=\frac{10-x}{10}`$, e $`x=5`$. O retângulo é 10 por 5.
8. $`PB=20`$, e a potência é 100. $`PT=10`$. $`8\cdot PD=100`$ dá $`PD=12{,}5`$ e $`CD=4{,}5`$.
9. $`ACD`$ e $`ABC`$ têm $`\hat A`$ comum e $`A\hat CD=\hat B`$: $`ACD\sim ABC`$. Logo, $`\frac{AD}{AC}=\frac{AC}{AB}=\frac{CD}{BC}`$, isto é, $`\frac{AD}6=\frac69=\frac{CD}{12}`$. $`AD=4`$, $`DB=5`$ e $`CD=8`$.
10. Os triângulos $`CAD`$ e $`CBE`$ são retângulos em $`D`$ e $`E`$ e têm $`\hat C`$ comum. Por AA, $`\frac{CD}{CE}=\frac{CA}{CB}`$, ou $`\frac{CD}{CA}=\frac{CE}{CB}`$. Os triângulos $`CDE`$ e $`CAB`$ têm $`\hat C`$ comum e os lados que o formam proporcionais. Por LAL, $`CDE\sim CAB`$. É uma situação antiparalela.
11. $`A\hat CA'`$ é reto, pois subentende um semicírculo, e $`A\hat HB`$ também é reto. Os ângulos $`A\hat BH=A\hat BC`$ e $`A\hat A'C`$ são inscritos e subentendem o mesmo arco $`AC`$. De fato, $`B`$ e $`A'`$ estão do mesmo lado de $`\overleftrightarrow{AC}`$: $`B`$ está do lado do centro porque $`\hat B`$ é agudo (Proposição 1 da Aula 9), e $`A'`$ também, por estar na semirreta $`\overrightarrow{AO}`$. Por AA, $`ABH\sim AA'C`$, e $`\frac{AB}{AA'}=\frac{AH}{AC}`$. Como $`AA'=2R`$, segue a igualdade.
12. $`A`$, $`B`$ e $`C`$ não são alinhados, e há um círculo que passa por eles (Aula 9). $`P`$ está entre $`A`$ e $`B`$, logo no interior do círculo. A reta $`\overleftrightarrow{CP}`$ corta o círculo em outro ponto $`D'`$, com $`P`$ entre $`C`$ e $`D'`$. Pelo Teorema 4, $`PC\cdot PD'=PA\cdot PB=PC\cdot PD`$, e $`PD'=PD`$. Como $`D`$ e $`D'`$ estão na mesma semirreta de origem $`P`$, são o mesmo ponto.

</details>

## No computador

[`aula10.py`](aula10.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 9](../aula-09-pontos-notaveis) | [Início](../README.md) | [Aula 11](../aula-11-consequencias-semelhanca)
