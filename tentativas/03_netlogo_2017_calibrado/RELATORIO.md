<!-- Gerado por `python -m shelscape.comparar` a partir de descricao.md e series.npz. Não edite este arquivo. -->
# Tentativa 3: o código dos autores de 2017 com o mundo de 2014

## 1. Descrição

O código de 2014 nunca foi publicado. O único código dos autores acompanha um artigo de 2017 sobre um terremoto no Paquistão ([netlogo/original_2017](../../netlogo/original_2017)). Trata-se de outro modelo, que usa um mapa real, inclui mortes e tem outras constantes. Esta tentativa mantém **as regras** desse código e substitui **o mundo** pelo do artigo de 2014.

Antes disso, verificou-se se o código de 2017 reproduz o próprio artigo de 2017. O arquivo traz duas fórmulas para o choque: a do experimento embutido aproxima-se do publicado, e a outra está invertida. A figura e a tabela a seguir comparam as duas com o artigo.

![O modelo de 2017 com as duas fórmulas de choque e o valor publicado](anexo/controle_2017.png)

| Um ano após o choque | Artigo de 2017 | Rotina pública | Fórmula do experimento embutido |
|---|---:|---:|---:|
| Índice de produto | 45,3 | 53,6 | 46,2 |
| Trabalhadores com fome, % | 46,9 | 18,7 | 40,3 |
| Índice de preço do alimento | 111,0 | 106,2 | 110,3 |

Observa-se que a fórmula do experimento embutido fica próxima dos valores publicados. Sendo assim, o código serve de base, com a ressalva de que a versão divulgada não é idêntica à que gerou o artigo de 2017.

## 2. Alterações em relação à tentativa de origem

Muda o programa inteiro: sai o Python escrito a partir do texto e entra o NetLogo dos autores. Em relação ao código de 2017, as alterações são apenas de mundo e de valores, como mostra a tabela a seguir.

| Aspecto | No código de 2017 | Nesta tentativa | Justificativa |
|---|---|---|---|
| Mapa | Região real do Paquistão | Nove vilas e três cidades, com as distâncias da Tabela 7 do artigo | É o mundo do artigo de 2014 |
| População | Variável, com mortes | 1.000 trabalhadores e 60 proprietários, sem mortes | Idem |
| Choque | Terremoto | Enchente: redução de 70% da capacidade das vilas por um ano, seguida de recuperação em dois anos | Idem |
| Produção por proprietário | — | 58 kg por dia | Os 8 kg do artigo não sustentam a economia (tabela abaixo) |

Todas as alterações estão em [gerador_netlogo.py](../../src/shelscape/gerador_netlogo.py), e os parâmetros da rodada, em [experimento.xml](experimento.xml).

A produção por proprietário foi calibrada para que a economia se sustentasse antes da enchente. A figura e a tabela a seguir apresentam essa calibração.

![Erro de calibração por configuração e crescimento da poupança antes da enchente](anexo/calibracao.png)

| Produção por proprietário | População rural, % | Consumo, kg por dia | Poupança, em dias de renda | Com fome, % |
|---|---:|---:|---:|---:|
| 8 kg, como no artigo | 1,9 | 0,00 | 0 | 100,0 |
| 45 kg, como na tentativa 2 | 74,6 | 1,20 | 131 | 23,9 |
| **58 kg** | 74,4 | 1,61 | 161 | 0,8 |
| *Tabela 4 do artigo* | 74,8 | 1,51 | 167 | |

Observa-se que, com 8 kg, a economia colapsa, e que 58 kg reproduzem a Tabela 4 do artigo. Esse valor sugere a origem dos 8 kg publicados: o código tem um fator 7 anotado como conversão "para o artigo", e 58 dividido por 7 resulta em 8,3. Além disso, a poupança só chega aos 167 dias de renda do artigo porque a enchente foi aplicada no sexto ano.

## 3. Resultado esperado

Esperava-se que as regras dos autores, e não os parâmetros, produzissem o calendário do artigo: meses de consumo no mínimo, pagos com a poupança, e a fome só depois.

## 4. Resultados

**Erro médio: 11,1% da altura dos gráficos.** O valor 0 corresponderia a uma cópia perfeita do artigo. A régua, uma linha reta no nível anterior à enchente, tem erro de 22,3%. A tentativa de origem (2 · Python, novos parâmetros) teve 15,9%.

Nos gráficos a seguir, a linha laranja representa o artigo, e a azul, a média das rodadas desta tentativa. A faixa azul clara vai da menor à maior rodada.

### Figura 11 do artigo: médias de todos os trabalhadores

![Figura 11 do artigo: médias de todos os trabalhadores](figuras/fig11.png)

### Figura 11 do artigo: vilas e cidades em separado

![Figura 11 do artigo: vilas e cidades em separado](figuras/fig11_vilas_cidades.png)

### Figura 12 do artigo: renda e consumo em cinco faixas de renda

![Figura 12 do artigo: renda e consumo em cinco faixas de renda](figuras/fig12.png)

### Figura 13 do artigo: pessoas migrando, por direção

![Figura 13 do artigo: pessoas migrando, por direção](figuras/fig13.png)

### Erro médio em cada gráfico do artigo

A tabela a seguir apresenta o erro em cada painel. A primeira coluna numérica traz o erro desta tentativa na unidade do próprio gráfico; as demais, em porcentagem da altura do eixo, o que permite comparar gráficos diferentes. Quanto menor o valor, mais próxima a curva do artigo.

O erro médio geral, na última linha, é a média das três linhas de figura acima dela. O cálculo, com um exemplo, está em [como comparamos](../../docs/como_comparamos.md).

| Gráfico do artigo | Esta tentativa, na unidade do gráfico | Sem enchente (régua) | Origem: 2 · Python, novos parâmetros | Esta tentativa |
|---|---:|---:|---:|---:|
| Fig. 11a · Renda | 0,031 dólar por dia | 38,7 | 16,6 | 15,4 |
| Fig. 11b · Consumo de alimento | 266 kcal por dia | 49,7 | 33,1 | 17,8 |
| Fig. 11c · Preço do alimento | 0,038 dólar por kg | 25,7 | 15,9 | 18,9 |
| Fig. 11d · População rural | 8,1 pontos | 37,5 | 13,6 | 20,2 |
| Fig. 11e · Consumo pago com poupança | 6,6 pontos | 22,2 | 14,9 | 11,0 |
| Fig. 11f · Trabalhadores com fome | 14,3 pontos | 27,6 | 38,7 | 14,3 |
| Fig. 11g · Renda poupada | 1,20 pontos | 44,0 | 25,6 | 14,9 |
| Fig. 11h · Poupança acumulada | 3,3 dólares | 52,9 | 17,1 | 6,5 |
| Fig. 12a · Renda por faixa | 0,049 dólar por dia | 21,6 | — | 12,2 |
| Fig. 12b · Consumo por faixa | 432 kcal por dia | 21,7 | 17,4 | 10,8 |
| Fig. 13 · Migração | 0,28 pontos | 7,9 | 8,2 | 6,9 |
| Figura 11 (média dos painéis medidos) | — | 37,3 | 21,9 | 14,9 |
| Figura 12 (média dos painéis medidos) | — | 21,7 | 17,4 | 11,5 |
| Figura 13 (1 painel) | — | 7,9 | 8,2 | 6,9 |
| **Erro médio geral (média das três figuras)** | — | 22,3 | 15,9 | 11,1 |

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


## 6. Análise dos resultados

Pela primeira vez, a simulação reproduz a sequência de eventos do artigo.

- **O consumo se mantém no mínimo antes de cair.** Ele desce para 1.730 kcal, permanece nesse nível enquanto a poupança paga as compras e só então cai. O menor valor ocorre no dia 380 (artigo: dia 420).
- **A fome vem depois.** O pico é de 94%, no dia 486 (artigo: 86%, no dia 480).
- **A poupança se esgota em cerca de um ano.** Ela cai a um décimo em 324 dias (artigo: 383 dias).
- **A crise é mais profunda que a publicada.** O consumo mínimo é de 749 kcal (artigo: 919), a renda cai 66% (artigo: 59%) e a população rural desce a 37% (artigo: 44%).
- **Preço e migração continuam distantes do artigo.** O preço cai nos primeiros dias antes de subir. O retorno dos migrantes às vilas ocorre na data correta, mas com um terço da magnitude.

A crise mais profunda decorre, em boa parte, de a autoprodução do proprietário rural não cair com a enchente. Esse efeito foi medido na busca da tentativa 4, em que essa foi a única alteração com efeito claro. Para o preço e a migração, as regras envolvidas foram conferidas no código, mas o efeito de cada uma é hipótese. A tabela com as causas está na [tentativa 4](../04_m1_quatro_regras/RELATORIO.md).

Conclui-se que as regras do modelo importam mais que os parâmetros. A próxima pergunta é quais regras do código de 2017 precisam mudar para que a crise tenha a magnitude publicada, o que é examinado na [tentativa 4](../04_m1_quatro_regras/RELATORIO.md).

## 7. Como reproduzir

```
python tentativas/03_netlogo_2017_calibrado/rodar.py
python -m shelscape.comparar tentativas/03_netlogo_2017_calibrado
```

O `rodar.py` exige o NetLogo 6.4.0 e leva cerca de nove minutos, com dez rodadas (sementes 100 a 109) de 3.600 dias. O `series.npz` desta pasta vem de rodadas feitas em 13 de dezembro de 2026. Em 14 de dezembro de 2026, o `rodar.py` foi executado de novo, em outro computador, e reproduziu as dez rodadas sem nenhuma diferença. A partir desta tentativa, as faixas da Figura 12 são os percentis 20, 40, 60, 80 e o máximo de cada dia, como nos gráficos do próprio código de 2017, e a Figura 13 mostra os trabalhadores em deslocamento, como no artigo.
