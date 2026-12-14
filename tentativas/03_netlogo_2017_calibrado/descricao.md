<!-- nome: 3 · NetLogo de 2017 calibrado -->
<!-- origem: 02_python_novos_parametros -->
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

<!-- resultados -->

## 6. O que melhorou e o que continuou errado

**Primeiro acerto de forma.** Pela primeira vez aparece a sequência do artigo.

- **O consumo para no mínimo antes de cair.** Ele desce para 1.730 kcal, fica ali enquanto a poupança paga a conta e só então afunda. O fundo acontece no dia 380 (artigo: 420).
- **A fome vem depois.** O pico é de 94% no dia 486 (artigo: 86% no dia 480).
- **A poupança se esgota em um ano.** Ela cai a um décimo em 324 dias (artigo: 383).
- **A crise fica funda demais.** O consumo mínimo é de 749 kcal (artigo: 919), a renda cai 66% (artigo: 59%) e a população rural desce a 37% (artigo: 44%).
- **Preço e migração seguem ruins.** O preço cai nos primeiros dias antes de subir. A volta dos migrantes para as vilas vem na data certa, com um terço do tamanho.

**Por quê.** A crise funda demais vem, em boa parte, de a produção própria do proprietário rural não cair com a enchente: isso foi medido na busca da tentativa 4, onde mudar essa regra foi a única mudança com efeito claro. Para o preço e a migração, as regras envolvidas foram conferidas no código, mas o efeito de cada uma é hipótese. A tabela está na [tentativa 4](../04_m1_quatro_regras/RELATORIO.md).

**O que aprendemos.** As regras importam mais que os parâmetros.

**Próxima pergunta.** Que regras do código de 2017 precisam mudar para a crise ter o tamanho publicado? É a [tentativa 4](../04_m1_quatro_regras/RELATORIO.md).

## 7. Como reproduzir

```
python tentativas/03_netlogo_2017_calibrado/rodar.py
python -m shelscape.comparar tentativas/03_netlogo_2017_calibrado
```

`rodar.py` precisa do NetLogo 6.4.0 e leva cerca de nove minutos: dez rodadas (sementes 100 a 109) de 3.600 dias. O `series.npz` desta pasta vem de rodadas feitas em 13 de dezembro de 2026. **Conferido** em 14 de dezembro de 2026: executado de novo, em outra máquina, o `rodar.py` reproduz as dez rodadas sem nenhuma diferença. A partir desta tentativa, as faixas da Figura 12 são os percentis 20, 40, 60, 80 e o máximo de cada dia, como nos gráficos do próprio código de 2017, e a Figura 13 mostra quem está em viagem, como no artigo.
