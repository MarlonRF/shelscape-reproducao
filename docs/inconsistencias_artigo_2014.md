# As inconsistências do artigo de 2014

O artigo não pode ser refeito só com o que está escrito nele. Os problemas abaixo foram encontrados antes de qualquer simulação. Eles explicam por que cada tentativa teve de fazer escolhas, e por que as primeiras adivinharam tanto.

Artigo: Naqvi, A. A.; Rehm, M. (2014). "A multi-agent model of a low income economy: simulating the distributional effects of natural disasters". *Journal of Economic Interaction and Coordination*, 9(2), 275–309.

| # | O que o artigo diz | Por que não fecha | Consequência |
|---|---|---|---|
| 1 | O modelo foi programado em NetLogo | O código de 2014 nunca foi publicado. Só existe o de um artigo de 2017, que é outro modelo | Quem reproduz precisa escolher entre adivinhar ou adaptar o código de 2017 |
| 2 | Cada proprietário produz até 8 kg de alimento por dia (Tabela 3) | Os 45 produtores das vilas somariam 360 kg por dia. Os mil trabalhadores consomem 1.510 kg (Tabela 4). A produção cobre 19% do consumo | Com 8 kg, a economia colapsa antes da enchente. Foi preciso outro valor |
| 3 | Trabalhadores são 94,84% da população (Tabela 4) | Com 1.000 trabalhadores e 60 proprietários, a conta dá 94,34% | Sinal de que os números publicados passaram por conversões não descritas |
| 4 | Renda de 0,254 dólar e preço de 0,231 dólar por kg (Tabela 4) | Gastando 90% da renda, compra-se 0,99 kg por dia. A mesma tabela informa 1,51 kg | Não há uma conversão única para dólares que feche a tabela |
| 5 | Poupa-se 5,5% da renda (Tabela 4) | A Figura 11g mostra 7,3% a 7,5% antes da enchente | Tabela e figura não descrevem a mesma rodada |
| 6 | A Figura 12 mostra cinco faixas de renda | A legenda traz "50–60" onde deveria estar "40–60". A média das cinco curvas fica 14% acima da média da Figura 11 | As faixas não são médias de quintis. O artigo não diz como foram formadas |
| 7 | Equações 5, 10, 11 e 16 a 18 | Seguida ao pé da letra, a equação 5 faz cada pessoa comprar dez dias de comida todos os dias. A 11 compara uma quantidade com uma fração. A 16 e a 17 somam quilos com dinheiro | Cada equação admite mais de uma leitura |
| 8 | "A oferta aumenta aos poucos"; "cada trabalhador decide migrar" | Faltam o tamanho do passo, quantos decidem por dia, a poupança inicial e a duração do período antes da enchente | Esses valores mudam o resultado e tiveram de ser escolhidos |
| 9 | Depois da enchente, o consumo fica seis meses parado no mínimo (Fig. 11b) | Pelas contas da tentativa 1, a produção que sobra cobre 63% do mínimo, e os estoques duram pouco mais de um mês | O patamar só é possível se entrar alimento que o texto não explica |
| 10 | Distâncias entre as localidades (Tabela 7) | Duas células não batem com a soma das estradas | Erros de digitação, sem efeito relevante |

## Onde cada problema reaparece

- **Itens 1, 7 e 8 (sem código, equações ambíguas, parâmetros ausentes).** A [tentativa 1](../tentativas/01_python_texto_do_artigo/RELATORIO.md) precisou de 16 escolhas declaradas. A [tentativa 2](../tentativas/02_python_novos_parametros/RELATORIO.md) trocou algumas delas e o calendário da crise não mudou. A saída foi usar as regras do código de 2017 ([tentativa 3](../tentativas/03_netlogo_2017_calibrado/RELATORIO.md)).
- **Item 2 (os 8 kg).** A tentativa 1 reinterpretou a unidade; a 2 usou 45 kg; a 3 calibrou 58 kg. O código de 2017 tem um fator 7 marcado como conversão "para o artigo", e 58 dividido por 7 dá 8,3: é a provável origem do número publicado.
- **Itens 3 a 5 (Tabela 4).** Por não haver conversão única para dólares, a comparação iguala renda, preço e poupança ao nível do artigo antes da enchente ([como comparamos](como_comparamos.md)).
- **Item 6 (Figura 12).** As tentativas 3 a 5 leem as faixas como percentis de cada dia, que é como o código de 2017 as desenha. A escolha de uma das regras de M1 depende dessa leitura ([anexo da tentativa 4](../tentativas/04_m1_quatro_regras/busca_das_regras.md)).
- **Item 9 (o alimento que falta).** É o mais importante. As tentativas que conservam o alimento (1 e [5](../tentativas/05_m2_sem_alimento_criado/RELATORIO.md)) não reproduzem o patamar. As que o reproduzem (3 e [4](../tentativas/04_m1_quatro_regras/RELATORIO.md)) atendem compras com o mercado vazio.
