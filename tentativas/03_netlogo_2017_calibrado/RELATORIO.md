<!-- Gerado por `python -m shelscape.comparar` a partir de descricao.md e series.npz. Não edite este arquivo. -->
# Tentativa 3 — o código dos autores de 2017 com o mundo de 2014

## 1. O que é

O código de 2014 nunca foi publicado. O único código dos autores acompanha um artigo de 2017 sobre um terremoto no Paquistão ([netlogo/original_2017](../../netlogo/original_2017)). É outro modelo: usa um mapa real, inclui mortes e tem outras constantes. Esta tentativa mantém **as regras** desse código e troca **o mundo** pelo do artigo de 2014.

Antes, conferimos se o código de 2017 refaz o próprio artigo de 2017. O arquivo traz duas fórmulas para o choque. A do experimento embutido chega perto do publicado; a outra está invertida. O código é uma base utilizável, com a ressalva de que a versão divulgada não é idêntica à que gerou aquele artigo.

![O modelo de 2017 com as duas fórmulas de choque e o valor publicado](anexo/controle_2017.png)

| Um ano após o choque | Artigo de 2017 | Rotina pública | Fórmula do experimento embutido |
|---|---:|---:|---:|
| Índice de produto | 45,3 | 53,6 | 46,2 |
| Trabalhadores com fome, % | 46,9 | 18,7 | 40,3 |
| Índice de preço do alimento | 111,0 | 106,2 | 110,3 |

## 2. O que muda em relação à tentativa de origem

Muda o programa inteiro: sai o Python escrito a partir do texto, entra o NetLogo dos autores. Sobre o código de 2017, as mudanças são só de mundo e de números:

| Ponto | No código de 2017 | Nesta tentativa | Por quê |
|---|---|---|---|
| Mapa | Região real do Paquistão | Nove vilas e três cidades, com as distâncias da Tabela 7 do artigo | É o mundo do artigo de 2014 |
| População | Variável, com mortes | 1.000 trabalhadores e 60 proprietários, sem mortes | Idem |
| Choque | Terremoto | Enchente: 70% a menos de capacidade nas vilas por um ano, depois recuperação em dois anos | Idem |
| Produção por proprietário | — | 58 kg por dia | Os 8 kg do artigo não sustentam a economia (tabela abaixo) |

Todas as alterações estão em [gerador_netlogo.py](../../src/shelscape/gerador_netlogo.py) e os parâmetros da rodada, em [experimento.xml](experimento.xml).

**A procura pela produção que sustenta a economia antes da enchente:**

![Erro de calibração por configuração e crescimento da poupança antes da enchente](anexo/calibracao.png)

| Produção por proprietário | População rural, % | Consumo, kg por dia | Poupança, em dias de renda | Com fome, % |
|---|---:|---:|---:|---:|
| 8 kg, como no artigo | 1,9 | 0,00 | 0 | 100,0 |
| 45 kg, como na tentativa 2 | 74,6 | 1,20 | 131 | 23,9 |
| **58 kg** | 74,4 | 1,61 | 161 | 0,8 |
| *Tabela 4 do artigo* | 74,8 | 1,51 | 167 | |

O valor sugere de onde vêm os "8 kg" do artigo: o código tem um fator 7 marcado como conversão "para o artigo", e 58 dividido por 7 dá 8,3. A poupança só chega aos 167 dias de renda do artigo porque a enchente foi posta no sexto ano.

## 3. O que esperávamos

Que as regras dos autores, e não os parâmetros, produzissem o calendário do artigo: meses de consumo no mínimo, pagos com poupança, e a fome só depois.

## 4. Resultado

**Nota: 11,1.** Zero seria igual ao artigo; 22,3 é a nota de quem finge que a enchente não aconteceu. A tentativa de origem (2 · Python, novos parâmetros) teve 15,9.

Nos gráficos, a linha laranja é o artigo e a azul é a média das rodadas desta tentativa. A faixa azul clara vai da menor à maior rodada.

### Figura 11 do artigo: médias de todos os trabalhadores

![Figura 11 do artigo: médias de todos os trabalhadores](figuras/fig11.png)

### Figura 11 do artigo: vilas e cidades em separado

![Figura 11 do artigo: vilas e cidades em separado](figuras/fig11_vilas_cidades.png)

### Figura 12 do artigo: renda e consumo em cinco faixas de renda

![Figura 12 do artigo: renda e consumo em cinco faixas de renda](figuras/fig12.png)

### Figura 13 do artigo: pessoas migrando, por direção

![Figura 13 do artigo: pessoas migrando, por direção](figuras/fig13.png)

### Distância a cada gráfico do artigo

Em % da altura do eixo do gráfico. Quanto menor, mais perto do artigo.

| Gráfico do artigo | Sem enchente (régua) | Origem: 2 · Python, novos parâmetros | Esta tentativa |
|---|---:|---:|---:|
| Fig. 11a · Renda | 38,7 | 16,6 | 15,4 |
| Fig. 11b · Consumo de alimento | 49,7 | 33,1 | 17,8 |
| Fig. 11c · Preço do alimento | 25,7 | 15,9 | 18,9 |
| Fig. 11d · População rural | 37,5 | 13,6 | 20,2 |
| Fig. 11e · Consumo pago com poupança | 22,2 | 14,9 | 11,0 |
| Fig. 11f · Trabalhadores com fome | 27,6 | 38,7 | 14,3 |
| Fig. 11g · Renda poupada | 44,0 | 25,6 | 14,9 |
| Fig. 11h · Poupança acumulada | 52,9 | 17,1 | 6,5 |
| Fig. 12a · Renda por faixa | 21,6 | — | 12,2 |
| Fig. 12b · Consumo por faixa | 21,7 | 17,4 | 10,8 |
| Fig. 13 · Migração | 7,9 | 8,2 | 6,9 |
| **Nota (média das três figuras)** | 22,3 | 15,9 | 11,1 |

## 5. Marcos da crise

| Indicador | Artigo de 2014 | Origem: 2 · Python, novos parâmetros | Esta tentativa |
|---|---:|---:|---:|
| Consumo antes, kcal por dia | 2.603 | 2.541 | 2.783 |
| Pessoas com fome antes, % | 4,1 | 0,0 | 1,7 |
| População rural antes, % | 75,1 | 72,9 | 75,4 |
| Poupança antes, em dias de renda | 166,5 | 36,0 | 159,6 |
| Renda poupada antes, % | 7,4 | 5,0 | 7,4 |
| Dias até o consumo médio ficar abaixo de 1.730 kcal | 139 | 5 | 52 |
| Dias até a poupança cair a um décimo | 383 | — | 324 |
| Consumo mínimo, kcal por dia | 919 | 828 | 749 |
| Dia do consumo mínimo | 420 | 93 | 380 |
| Pico de pessoas com fome, % | 86,1 | 100,0 | 93,9 |
| Dia do pico de fome | 480 | 10 | 486 |
| Fome média em 3,08 anos, % | 32,0 | 49,8 | 44,7 |
| Queda máxima da renda, % | 58,8 | 52,5 | 65,8 |
| Alta máxima do preço, % | 60,1 | 108,1 | 96,8 |
| População rural mínima, % | 43,9 | 48,5 | 37,0 |
| Pico de migração, % | 4,0 | 0,8 | 5,6 |
| Migração média em 3,08 anos, % | 0,9 | 0,1 | 0,5 |


## 6. O que melhorou e o que continuou errado

**Primeiro acerto de forma.** Pela primeira vez aparece a sequência do artigo.

- **O consumo para no mínimo antes de cair.** Ele desce para 1.730 kcal, fica ali enquanto a poupança paga a conta e só então afunda. O fundo acontece no dia 380 (artigo: 420).
- **A fome vem depois.** O pico é de 94% no dia 486 (artigo: 86% no dia 480).
- **A poupança se esgota em um ano.** Ela cai a um décimo em 324 dias (artigo: 383).
- **A crise fica funda demais.** O consumo mínimo é de 749 kcal (artigo: 919), a renda cai 66% (artigo: 59%) e a população rural desce a 37% (artigo: 44%).
- **Preço e migração seguem ruins.** O preço cai nos primeiros dias antes de subir. A volta dos migrantes para as vilas vem na data certa, com um terço do tamanho.

**O que aprendemos.** As regras importam mais que os parâmetros.

**Próxima pergunta.** Que regras do código de 2017 precisam mudar para a crise ter o tamanho publicado? É a [tentativa 4](../04_m1_quatro_regras/RELATORIO.md).

## 7. Como reproduzir

```
python tentativas/03_netlogo_2017_calibrado/rodar.py
python -m shelscape.comparar tentativas/03_netlogo_2017_calibrado
```

`rodar.py` precisa do NetLogo 6.4.0 e faz dez rodadas (sementes 100 a 109) de 3.600 dias, bem mais demoradas que as das tentativas em Python. O `series.npz` desta pasta vem dessas dez rodadas, feitas em 13 de dezembro de 2026 com o mesmo modelo e o mesmo `experimento.xml`. **Não conferido:** o `rodar.py` em si ainda não foi executado de ponta a ponta, porque a máquina em que o repositório foi montado não tem o NetLogo. A partir desta tentativa, as faixas da Figura 12 são os percentis 20, 40, 60, 80 e o máximo de cada dia, como nos gráficos do próprio código de 2017, e a Figura 13 mostra quem está em viagem, como no artigo.
