# Arquivos do NetLogo

- `original_2017/` — o programa publicado pelos autores, **sem nenhuma alteração**. É a versão pública do modelo SHELscape que acompanha o artigo: Naqvi, A. (2017). "Deep Impact: Geo-simulations as a policy toolkit for natural disasters". *World Development*. doi:10.1016/j.worlddev.2017.05.015. O `README.txt` daquela pasta é o dos autores e pede a citação desse artigo a quem usar o modelo.
- `config_2014/` — o mesmo programa com o mundo do artigo de 2014 (nove vilas, três cidades, enchente) e interruptores para as regras testadas. **É gerado**, não se edita à mão: `python -m shelscape.gerador_netlogo` aplica as alterações de `src/shelscape/gerador_netlogo.py` sobre o original. No arquivo gerado, as linhas alteradas levam a marca `[2014]`.

Roda no NetLogo 6.4.0. As tentativas 03 e 04 usam este modelo. O instalador dessa versão está em https://www.netlogo.org/downloads/archive/6.4.0/; `src/shelscape/netlogo.py` diz onde o programa é procurado.
