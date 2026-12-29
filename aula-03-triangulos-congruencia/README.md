# Aula 3 – Triângulos: classificação e congruência

**Conteúdo:** elementos de um triângulo, classificação quanto aos lados e aos ângulos, triângulos congruentes, casos LAL, ALA e LLL, triângulo isósceles, rigidez e medida de distâncias inacessíveis.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- identificar vértices, lados, ângulos internos e interior de um triângulo;
- classificar triângulos quanto aos lados e quanto aos ângulos;
- escrever uma congruência de triângulos com os vértices na ordem correta;
- reconhecer e usar os casos LAL, ALA e LLL;
- demonstrar as propriedades básicas do triângulo isósceles.

## 1. Triângulos

### Definição (triângulo)

Sejam $`A`$, $`B`$ e $`C`$ três pontos **não colineares**. O **triângulo** $`ABC`$ é a união dos segmentos $`\overline{AB}`$, $`\overline{BC}`$ e $`\overline{AC}`$.

- **Vértices:** os pontos $`A`$, $`B`$ e $`C`$.
- **Lados:** os três segmentos.
- **Ângulos internos:** $`B\hat AC`$, $`A\hat BC`$ e $`A\hat CB`$, ou apenas $`\hat A`$, $`\hat B`$ e $`\hat C`$.
- **Interior:** a interseção dos interiores dos três ângulos internos.

O lado $`\overline{BC}`$ é **oposto** ao ângulo $`\hat A`$. O ângulo $`\hat B`$ está **entre** os lados $`\overline{AB}`$ e $`\overline{BC}`$. O lado $`\overline{BC}`$ está **entre** os ângulos $`\hat B`$ e $`\hat C`$.

### Classificação

| Quanto aos lados | Condição |
|---|---|
| Equilátero | três lados congruentes |
| Isósceles | pelo menos dois lados congruentes |
| Escaleno | não há dois lados congruentes |

| Quanto aos ângulos | Condição |
|---|---|
| Acutângulo | três ângulos agudos |
| Retângulo | um ângulo reto |
| Obtusângulo | um ângulo obtuso |

No triângulo isósceles com $`\overline{AB}\equiv\overline{AC}`$, o lado $`\overline{BC}`$ é a **base**, $`\hat B`$ e $`\hat C`$ são os **ângulos da base**, e $`\hat A`$ é o ângulo do vértice. Com a definição acima, todo triângulo equilátero é também isósceles.

![Seis combinações de classificação](figura-1.png)

As duas classificações se combinam. A figura mostra seis exemplos. O triângulo equilátero é sempre acutângulo, o que ficará claro na Aula 5.

## 2. Congruência de triângulos

### Definição (triângulos congruentes)

Os triângulos $`ABC`$ e $`DEF`$ são **congruentes**, e escreve-se $`ABC\equiv DEF`$, se na correspondência $`A\leftrightarrow D`$, $`B\leftrightarrow E`$, $`C\leftrightarrow F`$ valem as seis congruências:

```math
\overline{AB}\equiv\overline{DE},\quad\overline{BC}\equiv\overline{EF},\quad\overline{AC}\equiv\overline{DF},\quad\hat A\equiv\hat D,\quad\hat B\equiv\hat E,\quad\hat C\equiv\hat F .
```

**A ordem das letras importa.** $`ABC\equiv DEF`$ informa que $`A`$ corresponde a $`D`$, $`B`$ a $`E`$ e $`C`$ a $`F`$. Escrever $`ABC\equiv EDF`$ é fazer outra afirmação.

Não é preciso verificar as seis condições. Os **casos de congruência** dizem quais grupos de três bastam.

### 2.1 Caso LAL (lado, ângulo, lado)

> **C5 (axioma LAL).** Se $`\overline{AB}\equiv\overline{DE}`$, $`\hat B\equiv\hat E`$ e $`\overline{BC}\equiv\overline{EF}`$, então $`ABC\equiv DEF`$.

O ângulo deve estar **entre** os dois lados. Intuitivamente, fixados dois lados e a abertura entre eles, só há um modo de fechar o triângulo.

Este é o último axioma de congruência. Os outros dois casos são teoremas.

### Proposição 1

*Se $`\overline{AB}\equiv\overline{AC}`$, então $`\hat B\equiv\hat C`$. Ou seja, os ângulos da base de um triângulo isósceles são congruentes.*

**Demonstração.** Compare o triângulo $`ABC`$ com ele mesmo, na correspondência $`A\leftrightarrow A`$, $`B\leftrightarrow C`$, $`C\leftrightarrow B`$. Temos $`\overline{AB}\equiv\overline{AC}`$, $`\hat A\equiv\hat A`$ e $`\overline{AC}\equiv\overline{AB}`$. Por LAL, $`ABC\equiv ACB`$. Logo $`\hat B\equiv\hat C`$. $`\blacksquare`$

A ideia é virar o triângulo do avesso: um triângulo isósceles coincide com a sua própria imagem no espelho.

### 2.2 Caso ALA (ângulo, lado, ângulo)

### Teorema 1 (ALA)

*Se $`\hat B\equiv\hat E`$, $`\overline{BC}\equiv\overline{EF}`$ e $`\hat C\equiv\hat F`$, então $`ABC\equiv DEF`$.*

**Demonstração.** Basta provar que $`AB=DE`$, pois então vale LAL. Suponha $`AB\ne DE`$. Trocando os nomes dos triângulos, se necessário, podemos supor $`AB<DE`$.

Seja $`G`$ o ponto de $`\overrightarrow{ED}`$ com $`EG=AB`$. Como $`EG<DE`$, o ponto $`G`$ está entre $`E`$ e $`D`$. Nos triângulos $`ABC`$ e $`GEF`$, temos $`\overline{AB}\equiv\overline{GE}`$, $`\hat B\equiv\hat E`$ e $`\overline{BC}\equiv\overline{EF}`$. Por LAL, $`ABC\equiv GEF`$, e portanto $`A\hat CB\equiv G\hat FE`$.

Por hipótese, $`A\hat CB\equiv D\hat FE`$. Logo $`m(G\hat FE)=m(D\hat FE)`$. Mas $`G`$ está entre $`E`$ e $`D`$, então $`\overrightarrow{FG}`$ divide $`D\hat FE`$. Por M4, $`m(G\hat FE)<m(D\hat FE)`$. Contradição. $`\blacksquare`$

### Proposição 2

*Se $`\hat B\equiv\hat C`$, então $`\overline{AB}\equiv\overline{AC}`$. Ou seja, um triângulo com dois ângulos congruentes é isósceles.*

**Demonstração.** Na correspondência $`A\leftrightarrow A`$, $`B\leftrightarrow C`$, $`C\leftrightarrow B`$, temos $`\hat B\equiv\hat C`$, $`\overline{BC}\equiv\overline{CB}`$ e $`\hat C\equiv\hat B`$. Por ALA, $`ABC\equiv ACB`$. Logo $`\overline{AB}\equiv\overline{AC}`$. $`\blacksquare`$

**Consequência.** Um triângulo é equilátero se, e somente se, seus três ângulos são congruentes.

### 2.3 Caso LLL (lado, lado, lado)

### Teorema 2 (LLL)

*Se $`\overline{AB}\equiv\overline{DE}`$, $`\overline{BC}\equiv\overline{EF}`$ e $`\overline{AC}\equiv\overline{DF}`$, então $`ABC\equiv DEF`$.*

**Demonstração.** A ideia é copiar $`DEF`$ do outro lado de $`\overleftrightarrow{AC}`$ e usar triângulos isósceles.

*Construção.* Por C4 e C3, existe um ponto $`G`$, no semiplano de $`\overleftrightarrow{AC}`$ que **não** contém $`B`$, com $`C\hat AG\equiv\hat D`$ e $`AG=DE`$. Como $`AC=DF`$, por LAL temos $`AGC\equiv DEF`$. Em particular, $`AG=DE=AB`$ e $`GC=EF=BC`$.

Falta provar que $`A\hat BC\equiv A\hat GC`$. Como $`B`$ e $`G`$ estão em lados opostos de $`\overleftrightarrow{AC}`$, o segmento $`\overline{BG}`$ corta essa reta em um ponto $`X`$.

*Caso 1: $`X`$ está entre $`A`$ e $`C`$.* Os triângulos $`ABG`$ e $`CBG`$ são isósceles de base $`\overline{BG}`$. Pela Proposição 1, $`A\hat BG\equiv A\hat GB`$ e $`C\hat BG\equiv C\hat GB`$. Como $`\overrightarrow{BG}`$ divide $`A\hat BC`$ e $`\overrightarrow{GB}`$ divide $`A\hat GC`$, somando as medidas obtemos $`A\hat BC\equiv A\hat GC`$.

*Caso 2: $`X=A`$ ou $`X=C`$.* Se $`X=A`$, o ponto $`A`$ está em $`\overline{BG}`$, e o triângulo $`CBG`$ é isósceles. Logo $`C\hat BG\equiv C\hat GB`$, que são os ângulos $`A\hat BC`$ e $`A\hat GC`$. Se $`X=C`$, o argumento é o mesmo com o triângulo $`ABG`$.

*Caso 3: $`X`$ está fora de $`\overline{AC}`$.* Se $`A`$ está entre $`X`$ e $`C`$, então $`\overrightarrow{BA}`$ divide $`C\hat BG`$ e $`\overrightarrow{GA}`$ divide $`C\hat GB`$. Subtraindo os ângulos congruentes $`A\hat BG`$ e $`A\hat GB`$ dos ângulos congruentes $`C\hat BG`$ e $`C\hat GB`$, obtemos $`A\hat BC\equiv A\hat GC`$. Se $`C`$ está entre $`A`$ e $`X`$, trocam-se os papéis de $`A`$ e $`C`$.

Em todos os casos, LAL dá $`ABC\equiv AGC`$. Como $`AGC\equiv DEF`$, segue que $`ABC\equiv DEF`$. $`\blacksquare`$

![Demonstração do caso LLL e contraexemplo para LLA](figura-2.png)

### 2.4 O que não garante congruência

**LLA** (dois lados e um ângulo que não está entre eles) **não é caso de congruência.** Tome um triângulo isósceles $`BCC'`$ de base $`\overline{CC'}`$ e um ponto $`A`$ na reta da base, com $`C`$ entre $`A`$ e $`C'`$. Os triângulos $`ABC`$ e $`ABC'`$ têm o lado $`\overline{AB}`$ comum, $`\overline{BC}\equiv\overline{BC'}`$ e o ângulo $`\hat A`$ comum. Mas não são congruentes nessa correspondência, pois $`AC<AC'`$.

**AAA** (três ângulos) **também não é.** Dois triângulos equiláteros de lados diferentes têm os mesmos ângulos. O caso leva à **semelhança**, tema da Aula 10.

Há ainda dois casos válidos que serão demonstrados mais adiante: **LAA** (um lado, um ângulo adjacente e o ângulo oposto) e o caso especial dos **triângulos retângulos** (hipotenusa e um cateto). Nesta aula eles não serão usados.

## 3. O triângulo isósceles

### Proposição 3

*Sejam $`ABC`$ um triângulo com $`\overline{AB}\equiv\overline{AC}`$ e $`D`$ o ponto médio da base $`\overline{BC}`$. Então $`B\hat AD\equiv C\hat AD`$, e os ângulos $`A\hat DB`$ e $`A\hat DC`$ são retos.*

**Demonstração.** Nos triângulos $`ABD`$ e $`ACD`$, temos $`\overline{AB}\equiv\overline{AC}`$, $`\overline{BD}\equiv\overline{CD}`$ e o lado $`\overline{AD}`$ comum. Por LLL, $`ABD\equiv ACD`$. Logo $`B\hat AD\equiv C\hat AD`$ e $`A\hat DB\equiv A\hat DC`$. Esses dois últimos ângulos são suplementares adjacentes e congruentes, então são retos, pela Proposição 4 da Aula 2. $`\blacksquare`$

## 4. Aplicações

**Rigidez.** Prenda quatro varetas pelas pontas: o quadrilátero se deforma. Com três varetas, o triângulo não se deforma, porque os lados determinam os ângulos (caso LLL). Por isso telhados, torres e pontes usam triângulos, e porteiras levam uma barra na diagonal.

**Transporte de ângulos.** Na Aula 2, copiamos um ângulo com régua e compasso. Agora podemos justificar: veja o Exemplo 8.

**Distâncias inacessíveis.** O caso ALA permite medir a largura de um rio sem atravessá-lo: veja o Exemplo 6.

## 5. Exemplos resolvidos

**Exemplo 1 (ordem dos vértices).** Se $`ABC\equiv PRQ`$, quais lados e ângulos são congruentes?

A correspondência é $`A\leftrightarrow P`$, $`B\leftrightarrow R`$, $`C\leftrightarrow Q`$. Logo $`\overline{AB}\equiv\overline{PR}`$, $`\overline{BC}\equiv\overline{RQ}`$, $`\overline{AC}\equiv\overline{PQ}`$, $`\hat A\equiv\hat P`$, $`\hat B\equiv\hat R`$ e $`\hat C\equiv\hat Q`$.

**Exemplo 2 (identificar o caso).** Que caso garante a congruência de $`ABC`$ e $`DEF`$?

- $`\overline{AC}\equiv\overline{DF}`$, $`\hat C\equiv\hat F`$, $`\overline{BC}\equiv\overline{EF}`$: **LAL**, pois $`\hat C`$ está entre $`\overline{AC}`$ e $`\overline{BC}`$.
- $`\hat A\equiv\hat D`$, $`\overline{AB}\equiv\overline{DE}`$, $`\hat B\equiv\hat E`$: **ALA**, pois $`\overline{AB}`$ está entre $`\hat A`$ e $`\hat B`$.
- $`\overline{AB}\equiv\overline{DE}`$, $`\overline{BC}\equiv\overline{EF}`$, $`\hat A\equiv\hat D`$: **nenhum**. É LLA, pois $`\hat A`$ não está entre os lados dados.

**Exemplo 3 (cálculo).** Se $`ABC\equiv DEF`$, $`AB=2x+1`$, $`DE=11`$, $`BC=3y-2`$ e $`EF=y+8`$, calcule $`x`$, $`y`$ e $`BC`$.

De $`2x+1=11`$ vem $`x=5`$. De $`3y-2=y+8`$ vem $`y=5`$. Logo $`BC=13`$.

**Exemplo 4 (perímetro).** Em um triângulo isósceles, $`AB=AC=3x-2`$ e $`BC=x+4`$. O perímetro é 28. Calcule os lados.

$`2(3x-2)+(x+4)=7x=28`$ dá $`x=4`$. Os lados medem 10, 10 e 8.

**Exemplo 5 (segmentos que se cortam ao meio).** Os segmentos $`\overline{AC}`$ e $`\overline{BD}`$, contidos em retas distintas, cortam-se em $`O`$, ponto médio de ambos. Prove que $`\overline{AB}\equiv\overline{CD}`$.

Os ângulos $`A\hat OB`$ e $`C\hat OD`$ são congruentes, pois ambos são suplementares adjacentes de $`B\hat OC`$. Além disso, $`OA=OC`$ e $`OB=OD`$. Por LAL, $`AOB\equiv COD`$. Logo $`\overline{AB}\equiv\overline{CD}`$.

**Exemplo 6 (largura de um rio).** Uma pessoa está no ponto $`B`$ de uma margem, em frente a uma árvore $`A`$ na outra margem. Ela caminha 20 m pela margem, em ângulo reto com $`\overline{AB}`$, e crava uma estaca em $`C`$. Caminha mais 20 m na mesma direção, até $`D`$. Então se afasta do rio em ângulo reto, até o ponto $`E`$, de onde vê $`C`$ e $`A`$ alinhados. Se $`DE=36`$ m, qual é a distância $`AB`$?

![Medida da largura de um rio](figura-3.png)

Nos triângulos $`ABC`$ e $`EDC`$:

- $`\hat B`$ e $`\hat D`$ são retos;
- $`BC=DC=20`$ m;
- $`A\hat CB\equiv E\hat CD`$, pois ambos são suplementares adjacentes de $`A\hat CD`$.

Por ALA, $`ABC\equiv EDC`$, e $`AB=ED=36`$ m.

**Exemplo 7 (pontos na base).** $`ABC`$ é isósceles de base $`\overline{BC}`$. Os pontos $`D`$ e $`E`$ estão entre $`B`$ e $`C`$, com $`\overline{BD}\equiv\overline{CE}`$. Prove que $`\overline{AD}\equiv\overline{AE}`$.

Nos triângulos $`ABD`$ e $`ACE`$: $`\overline{AB}\equiv\overline{AC}`$, $`\hat B\equiv\hat C`$ (Proposição 1) e $`\overline{BD}\equiv\overline{CE}`$. Por LAL, $`ABD\equiv ACE`$, então $`\overline{AD}\equiv\overline{AE}`$.

**Exemplo 8 (por que o transporte de ângulos funciona).** Na construção da Aula 2, $`E`$ e $`F`$ estão nos lados do ângulo $`\hat A`$, $`G`$ e $`H`$ são os pontos marcados na cópia de vértice $`P`$, com $`AE=AF=PG=PH`$ e $`EF=GH`$.

Por LLL, $`AEF\equiv PGH`$. Logo $`E\hat AF\equiv G\hat PH`$: o ângulo copiado é congruente ao original.

## 6. Erros comuns

- **Escrever os vértices em qualquer ordem.** A ordem indica a correspondência.
- **Usar LLA como se fosse LAL.** Verifique se o ângulo está entre os dois lados.
- **Usar AAA.** Ângulos iguais garantem a forma, não o tamanho.
- **Chamar de base sempre o lado de baixo.** No isósceles, a base é o lado oposto ao ângulo formado pelos lados congruentes, em qualquer posição do desenho.
- **Tirar congruências da figura.** Use só o que foi dado ou já foi provado.
- **Esquecer o lado comum.** Muitas demonstrações dependem dele.

## 7. Resumo

- Triângulos congruentes têm lados e ângulos correspondentes congruentes.
- LAL é axioma. ALA e LLL são teoremas.
- LLA e AAA não garantem congruência.
- Um triângulo tem dois lados congruentes se, e somente se, tem dois ângulos congruentes.
- No isósceles, o segmento que liga o vértice ao ponto médio da base divide o ângulo do vértice em dois congruentes e forma ângulos retos com a base.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) todo triângulo equilátero é isósceles;  
   (b) existe triângulo retângulo isósceles;  
   (c) $`ABC\equiv DEF`$ e $`ABC\equiv EDF`$ têm o mesmo significado;  
   (d) dois triângulos com os três ângulos respectivamente congruentes são congruentes;  
   (e) dois triângulos de mesmo perímetro são congruentes;  
   (f) se $`\overline{AB}\equiv\overline{DE}`$, $`\overline{BC}\equiv\overline{EF}`$ e $`\hat C\equiv\hat F`$, então $`ABC\equiv DEF`$ por LAL.
2. Sabendo que $`MNP\equiv XZY`$, escreva as seis congruências entre lados e ângulos.
3. $`ABC\equiv DEF`$, com $`AB=2x+3`$, $`DE=x+10`$, $`m(\hat C)=(5y)^\circ`$ e $`m(\hat F)=(3y+28)^\circ`$. Calcule $`AB`$ e $`m(\hat C)`$.
4. $`ABC`$ é isósceles de base $`\overline{BC}`$, com $`m(\hat B)=(4x-10)^\circ`$ e $`m(\hat C)=(2x+30)^\circ`$. Calcule os ângulos da base.

**Nível 2: aplicação**

5. Os pontos $`B`$ e $`D`$ estão em lados opostos de $`\overleftrightarrow{AC}`$, com $`\overline{AB}\equiv\overline{AD}`$ e $`\overline{CB}\equiv\overline{CD}`$. Prove que $`A\hat BC\equiv A\hat DC`$ e que $`B\hat AC\equiv D\hat AC`$.
6. Um triângulo isósceles tem perímetro 40, e a base mede a metade de cada um dos outros lados. Calcule os lados.
7. No método do Exemplo 6, a pessoa não consegue andar distâncias iguais e faz $`BC=20`$ m e $`CD=10`$ m. Ela ainda pode concluir que $`AB=DE`$? Justifique.
8. Uma porteira retangular de madeira cede com o tempo e fica torta. Explique, com um caso de congruência, por que uma barra na diagonal resolve o problema.

**Nível 3: demonstração**

9. Os pontos $`A`$, $`B`$, $`C`$ e $`D`$ estão nessa ordem em uma reta, com $`\overline{AB}\equiv\overline{CD}`$. O ponto $`E`$ está fora da reta, com $`\overline{EB}\equiv\overline{EC}`$. Prove que $`\overline{EA}\equiv\overline{ED}`$.
10. $`ABC`$ é equilátero. Os pontos $`D`$, $`E`$ e $`F`$ estão, respectivamente, entre $`A`$ e $`B`$, entre $`B`$ e $`C`$ e entre $`C`$ e $`A`$, com $`\overline{AD}\equiv\overline{BE}\equiv\overline{CF}`$. Prove que $`DEF`$ é equilátero.
11. Os pontos $`A`$ e $`D`$ estão do mesmo lado de $`\overleftrightarrow{BC}`$, com $`\overline{AB}\equiv\overline{DC}`$ e $`\overline{AC}\equiv\overline{DB}`$. Os segmentos $`\overline{AC}`$ e $`\overline{BD}`$ cortam-se em $`O`$, diferente de $`B`$ e $`C`$. Prove que $`OBC`$ é isósceles.
12. $`D`$ é o ponto médio do lado $`\overline{BC}`$ do triângulo $`ABC`$, e $`A\hat DB`$ é reto. Prove que $`ABC`$ é isósceles.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Verdadeira: três lados congruentes incluem dois congruentes. (b) Verdadeira: em um ângulo reto de vértice $`A`$, marque $`AB=AC`$. (c) Falsa: as correspondências são diferentes. (d) Falsa: dois equiláteros de lados diferentes são contraexemplo. (e) Falsa: lados 3, 4, 5 e lados 4, 4, 4 têm perímetro 12. (f) Falsa: $`\hat C`$ não está entre $`\overline{AB}`$ e $`\overline{BC}`$; é LLA.
2. $`\overline{MN}\equiv\overline{XZ}`$, $`\overline{NP}\equiv\overline{ZY}`$, $`\overline{MP}\equiv\overline{XY}`$, $`\hat M\equiv\hat X`$, $`\hat N\equiv\hat Z`$ e $`\hat P\equiv\hat Y`$.
3. $`2x+3=x+10`$ dá $`x=7`$ e $`AB=17`$. $`5y=3y+28`$ dá $`y=14`$ e $`m(\hat C)=70^\circ`$.
4. Pela Proposição 1, $`4x-10=2x+30`$, então $`x=20`$. Cada ângulo mede $`70^\circ`$.
5. Nos triângulos $`ABC`$ e $`ADC`$: $`\overline{AB}\equiv\overline{AD}`$, $`\overline{CB}\equiv\overline{CD}`$ e $`\overline{AC}`$ é comum. Por LLL, $`ABC\equiv ADC`$. Logo $`A\hat BC\equiv A\hat DC`$ e $`B\hat AC\equiv D\hat AC`$.
6. Com base $`b`$, os outros lados medem $`2b`$. $`5b=40`$ dá $`b=8`$. Os lados medem 16, 16 e 8.
7. Não. Os ângulos continuam congruentes, mas os lados entre eles, $`\overline{BC}`$ e $`\overline{DC}`$, não são. ALA não se aplica. (Os triângulos são semelhantes, e na Aula 10 veremos que $`AB=2\,DE`$.)
8. Com quatro lados fixos, os ângulos do quadrilátero podem mudar. A barra na diagonal forma dois triângulos de lados fixos. Por LLL, os três lados determinam os ângulos de cada um, e a porteira não se deforma.
9. O triângulo $`EBC`$ é isósceles, então $`E\hat BC\equiv E\hat CB`$. Os ângulos $`E\hat BA`$ e $`E\hat CD`$ são suplementares adjacentes desses, logo são congruentes. Com $`\overline{AB}\equiv\overline{DC}`$ e $`\overline{EB}\equiv\overline{EC}`$, LAL dá $`EBA\equiv ECD`$. Portanto $`\overline{EA}\equiv\overline{ED}`$.
10. Os três ângulos de $`ABC`$ são congruentes. Como $`AB=BC=CA`$ e $`AD=BE=CF`$, por subtração $`DB=EC=FA`$. Os triângulos $`ADF`$, $`BED`$ e $`CFE`$ têm, dois a dois, dois lados e o ângulo entre eles congruentes: $`AD=BE=CF`$, $`\hat A\equiv\hat B\equiv\hat C`$ e $`AF=BD=CE`$. Por LAL, são congruentes, e $`\overline{DF}\equiv\overline{ED}\equiv\overline{FE}`$.
11. Nos triângulos $`ABC`$ e $`DCB`$: $`\overline{AB}\equiv\overline{DC}`$, $`\overline{AC}\equiv\overline{DB}`$ e $`\overline{BC}`$ é comum. Por LLL, $`ABC\equiv DCB`$, então $`A\hat CB\equiv D\hat BC`$. Esses são os ângulos $`O\hat CB`$ e $`O\hat BC`$ do triângulo $`OBC`$. Pela Proposição 2, $`\overline{OB}\equiv\overline{OC}`$.
12. $`A\hat DC`$ é suplementar adjacente de $`A\hat DB`$, logo também é reto. Nos triângulos $`ABD`$ e $`ACD`$: $`\overline{BD}\equiv\overline{CD}`$, $`A\hat DB\equiv A\hat DC`$ e $`\overline{AD}`$ é comum. Por LAL, $`ABD\equiv ACD`$, e $`\overline{AB}\equiv\overline{AC}`$.

</details>

## No computador

[`aula03.py`](aula03.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 2](../aula-02-congruencia-segmentos-angulos) | [Início](../README.md) | [Aula 4](../aula-04-angulos-externos)
