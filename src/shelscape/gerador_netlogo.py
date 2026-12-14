"""Gera `netlogo/config_2014/` (o modelo NetLogo com o mundo de 2014) a partir do código original de 2017."""

from __future__ import annotations

import shutil
from pathlib import Path

from shelscape.rede_2014 import MAX_PX, MAX_PY, arestas_2014, conferir_rede_2014, posicoes_2014

RAIZ_REPRODUCAO = Path(__file__).resolve().parents[2]
DIR_ORIGEM_2017 = RAIZ_REPRODUCAO / "netlogo" / "original_2017"
DIR_DESTINO_2014 = RAIZ_REPRODUCAO / "netlogo" / "config_2014"
ARQUIVO_MODELO_2017 = "ABM_geosimulations_publicrelease_NL601_170604.nlogo"
ARQUIVO_MODELO_2014 = "shelscape_2014.nlogo"


def substituir(texto: str, antigo: str, novo: str) -> str:
    """Substitui um trecho exigindo ocorrência única exata para evitar edições ambíguas."""
    ocorrencias = texto.count(antigo)
    assert ocorrencias == 1, f"trecho encontrado {ocorrencias} vezes (esperado 1): {antigo[:80]!r}"
    return texto.replace(antigo, novo)


def _widgets_config_2014() -> str:
    """Widgets de interface que sobrevivem a `ca` e permitem controle via BehaviorSpace."""
    sliders = [
        ("seed-run", -1, 1000, -1, 1),
        ("net-scale", 50, 200, 100, 0.01),
        ("unit-scale", 1, 10, 7, 1),
        ("init-urban-share", 0, 1, 0.25, 0.05),
        ("init-worker-savings", 0, 1000, 0, 1),
        ("shock-tick", -1, 5000, -1, 1),
        ("shock-size", 0, 1, 0.7, 0.05),
        ("recovery-ticks", 1, 2000, 360, 1),
        ("mig-per-tick", 1, 100, 8, 1),
        ("release-frac", 0, 1, 0.8, 0.1),
        ("price-updates-per-tick", 1, 2, 2, 1),
        ("demand-incl-selfcons", 0, 1, 1, 1),
        ("fix-buy-debit", 0, 1, 0, 1),
        ("fix-sell-cap", 0, 1, 0, 1),
        ("fix-buy-ration", 0, 1, 0, 1),
        ("enable-trace", 0, 1, 0, 1),
        ("trace-id", 0, 999999, 0, 1),
    ]
    choosers = [
        ("selfprod-mode", '"fixed" "proportional"', 0),
        ("wage-mode", '"physical" "revenue"', 0),
        ("demand-floor-mode", '"1day" "10days_literal" "target_replenish"', 0),
        ("consume-divisor-mode", '"delta" "delta_plus_1"', 0),
        ("savings-draw-mode", '"unlimited" "cap_360"', 0),
        ("sell-mode", '"step_2_1" "margin_priority"', 0),
        ("export-price-mode", '"reserve" "unit_cost"', 0),
        ("mig-norm-mode", '"inherited" "prob_norm"', 0),
    ]
    blocos: list[str] = []
    y = 480
    for nome, vmin, vmax, vdef, vinc in sliders:
        blocos.append(
            "\n".join(
                [
                    "SLIDER",
                    "15",
                    str(y),
                    "175",
                    str(y + 33),
                    nome,
                    nome,
                    str(vmin),
                    str(vmax),
                    str(vdef),
                    str(vinc),
                    "1",
                    "NIL",
                    "HORIZONTAL",
                ]
            )
        )
        y += 38
    y = 480
    for nome, opcoes, idx_def in choosers:
        blocos.append(
            "\n".join(
                [
                    "CHOOSER",
                    "190",
                    str(y),
                    "370",
                    str(y + 45),
                    nome,
                    nome,
                    opcoes,
                    str(idx_def),
                ]
            )
        )
        y += 50
    return "\n\n".join(blocos)


def transformar_nlogo_2014(texto: str) -> str:
    """Aplica todas as transformações verificáveis de C3 ao texto do .nlogo de 2017."""
    # 1. Cabeçalho
    texto = substituir(
        texto,
        ";;;;;;;;;;;;;;;;;;;;;;;;; EXTENSIONS",
        ";; CONFIGURAÇÃO DE NAQVI E REHM (2014), GERADA POR shelscape/gerador_netlogo.py (Card C3).\n"
        ";; Mudanças marcadas com ';; [2014]'.\n\n;;;;;;;;;;;;;;;;;;;;;;;;; EXTENSIONS",
    )

    # 2. Novas variáveis globais de instrumentação e cache de distâncias
    texto = substituir(
        texto,
        "    beta2\n\n]",
        "    beta2\n\n"
        ";; [2014] instrumentacao sem interferencia no RNG\n"
        "    trace-series-file\n"
        "    trace-spatial-file\n"
        "    diag-w-init diag-g-init diag-w-end diag-g-end\n"
        "    diag-w-prod diag-g-prod diag-w-trans diag-g-trans\n"
        "    diag-w-released diag-g-released diag-w-sold-mkt diag-g-sold-mkt\n"
        "    diag-w-exp diag-g-exp diag-w-cons diag-g-cons\n"
        "    diag-w-buy-inc diag-w-buy-sav diag-g-buy\n"
        "    diag-w-mkt-shortfall diag-g-mkt-shortfall\n"
        "    diag-w-sell-excess diag-g-sell-excess\n"
        "    diag-w-residuo diag-g-residuo\n"
        "    diag-wages-paid diag-sales-rev diag-export-rev\n"
        "    diag-sav-drawn diag-sav-added diag-money-workers-init diag-money-owners-init\n"
        "    diag-mig-out-vc diag-mig-out-vv diag-mig-out-cv diag-mig-out-cc diag-mig-arr\n"
        "    diag-esp-mig diag-esp-alim\n"
        "]",
    )

    # 3. Atributo de coorte fixa da véspera e origem do trabalhador em trânsito
    texto = substituir(
        texto,
        "  savings                ; savings\n  money                  ; total wealth\n\n]",
        "  savings                ; savings\n  money                  ; total wealth\n"
        "  vespera-quintil        ; [2014] coorte de renda fixada na vespera\n"
        "  mig-origin-node        ; [2014] origem da viagem em curso\n"
        "  mig-dest-node          ; [2014] destino da viagem em curso\n"
        "]",
    )

    # 4. Controle explícito da semente dentro do setup (se seed-run >= 0) e setup de trace
    texto = substituir(
        texto,
        "to setup\n\n  ca\n  no-display",
        "to setup\n\n  ca\n  if seed-run >= 0 [ random-seed seed-run ]   ;; [2014] semente controlada\n  no-display",
    )
    texto = substituir(
        texto,
        "  update-agents\n\n  display\n  reset-ticks",
        "  update-agents\n  setup-diagnosticos   ;; [2014]\n\n  display\n  reset-ticks",
    )

    # 5. Arquivos de rede conforme net-scale (100 ou 144.49) e uso da variável waypoints
    texto = substituir(
        texto,
        '      set vill-file "location_villages_GIS.txt"\n'
        '      set city-file "location_cities_GIS.txt"\n'
        '      set waypoints "location_waypoints_GIS.txt"\n'
        '      set road-file "location_roads_GIS.txt"',
        '      ifelse abs (net-scale - 144.49) < 0.01 [\n'
        '        set vill-file "location_villages_2014_s144.txt"\n'
        '        set city-file "location_cities_2014_s144.txt"\n'
        '        set waypoints "location_waypoints_2014_s144.txt"\n'
        '        set road-file "location_roads_2014_s144.txt"\n'
        '      ] [\n'
        '        set vill-file "location_villages_2014_s100.txt"\n'
        '        set city-file "location_cities_2014_s100.txt"\n'
        '        set waypoints "location_waypoints_2014_s100.txt"\n'
        '        set road-file "location_roads_2014_s100.txt"\n'
        '      ]',
    )
    texto = substituir(
        texto,
        '    file-open "location_waypoints_GIS.txt"',
        "    file-open waypoints   ;; [2014]",
    )

    # 6. Ponto reservado para conferencia da rede (mantendo report-distance original sem cache no RNG)
    texto = substituir(
        texto,
        "  set maxnetworkdist (report-max-netdist sentence villagelist citylist) * 1",
        "  set maxnetworkdist (report-max-netdist sentence villagelist citylist) * 1",
    )

    # 7. Inicialização de estoque do mercado e 5 proprietários por local com capacidades iguais e escala unit-scale
    texto = substituir(
        texto,
        "    set wheat-supply 1000\n    set goods-supply 1000",
        "    set wheat-supply (1000 * unit-scale / 7)   ;; [2014] coerente com unit-scale\n"
        "    set goods-supply (1000 * unit-scale / 7)",
    )
    texto = substituir(
        texto,
        "  foreach villagelist [ ?1 ->\n    create-owners 1\n",
        "  foreach villagelist [ ?1 ->\n    create-owners 5   ;; [2014] 60 proprietarios, 5 por local\n",
    )
    texto = substituir(
        texto,
        "  foreach citylist [ ?1 ->\n    create-owners 1\n",
        "  foreach citylist [ ?1 ->\n    create-owners 5   ;; [2014]\n",
    )
    texto = substituir(
        texto,
        "    set max-output average-output * 7 ;;; 7 = conversion rate for paper.\n"
        "    set cur-output max-output\n"
        "    set hiring? true\n"
        "    set productivity production-capacity * 7",
        "    set max-output average-output * unit-scale   ;; [2014]\n"
        "    set cur-output max-output\n"
        "    set hiring? true\n"
        "    set productivity production-capacity * unit-scale",
    )
    texto = substituir(
        texto,
        "      let outputlist [4 5 8]\n"
        "      (foreach citylist outputlist [ [?1 ?2] ->\n"
        "        ask owners with [loc = ?1]\n"
        "        [\n"
        "          set max-output average-output * 7 * ?2\n"
        "          set cur-output max-output\n"
        "          ]\n"
        "      ]\n"
        "        )",
        "      let outputlist [1 1 1]   ;; [2014] cidades com a mesma capacidade das vilas\n"
        "      (foreach citylist outputlist [ [?1 ?2] ->\n"
        "        ask owners with [loc = ?1]\n"
        "        [\n"
        "          set max-output average-output * unit-scale * ?2\n"
        "          set cur-output max-output\n"
        "        ]\n"
        "      ])",
    )
    texto = substituir(
        texto,
        '    set producegood? "wheat"\n\n    set sellmkts report-distance-markets 65',
        '    set producegood? "wheat"\n\n    set sellmkts report-distance-markets 100000   ;; [2014] todos os 12 mercados',
    )
    texto = substituir(
        texto,
        '    set producegood? "goods"\n\n\n    set sellmkts report-distance-markets 65',
        '    set producegood? "goods"\n\n\n    set sellmkts report-distance-markets 100000   ;; [2014] todos os 12 mercados',
    )

    # 8. Trabalhadores: exatamente total-workers, fração urbana configurável, poupança inicial e estoque escalado
    texto = substituir(
        texto,
        "  let prop-urban round (0.2 * total-workers)\n"
        "  let workers-per-owner round (total-workers / count owners with [current-location = \"village\"])\n\n"
        "  ask owners with [current-location = \"village\" ]\n"
        "  [ hatch-workers workers-per-owner\n    [\n"
        "    set size 1                                                                      ;; default size\n"
        "    set locator loc\n"
        "    set color blue                                                                 ;; initial color\n"
        "    set money 0                                                                    ;; set initial money equal to 0\n"
        "    set migloc nobody\n"
        "    set tag 1\n"
        "    set status? \"working\"\n"
        "    set max-productivity production-capacity * 7\n"
        "    set wheat-own-stock 100\n"
        "    set goods-own-stock 100",
        "  let prop-urban round (init-urban-share * total-workers)   ;; [2014]\n\n"
        "  repeat total-workers [ ask one-of owners with [current-location = \"village\" ]   ;; [2014] exatamente total-workers\n"
        "  [ hatch-workers 1\n    [\n"
        "    set size 1\n"
        "    set locator loc\n"
        "    set color blue\n"
        "    set savings init-worker-savings\n"
        "    set money init-worker-savings\n"
        "    set vespera-quintil 0\n"
        "    set mig-origin-node localmkt\n"
        "    set mig-dest-node nobody\n"
        "    set migloc nobody\n"
        "    set tag 1\n"
        "    set status? \"working\"\n"
        "    set max-productivity production-capacity * unit-scale\n"
        "    set wheat-own-stock (100 * unit-scale / 7)\n"
        "    set goods-own-stock (100 * unit-scale / 7)",
    )
    texto = substituir(
        texto,
        "    set mighistory lput localmkt mighistory\n\n    ]\n  ]\n",
        "    set mighistory lput localmkt mighistory\n\n    ]\n  ] ]\n",
    )
    texto = substituir(
        texto,
        "  setup-basepop\n",
        "  ;; setup-basepop   ;; [2014] sem trabalhadores fixos\n",
    )

    # 9. Go: inicio de diagnostico + flood-update, ordem preservada, price-updates-per-tick e gravacao de diagnosticos
    texto = substituir(
        texto,
        "to go\n\n;;;; visuals",
        "to go\n\n  diag-begin-tick   ;; [2014]\n  flood-update      ;; [2014]\n\n;;;; visuals",
    )
    texto = substituir(
        texto,
        ";;;; markets update price\n"
        "                    markets-update-price \"village\" \"wheat\"\n"
        "                    markets-update-price \"city\"    \"goods\"\n"
        "                    markets-update-price \"village\" \"goods\"\n"
        "                    markets-update-price \"city\"    \"wheat\"",
        ";;;; markets update price\n"
        "                    ifelse price-updates-per-tick = 1 [\n"
        "                      markets-update-price-filtered \"village\" \"wheat\"\n"
        "                      markets-update-price-filtered \"city\"    \"goods\"\n"
        "                      markets-update-price-filtered \"village\" \"goods\"\n"
        "                      markets-update-price-filtered \"city\"    \"wheat\"\n"
        "                    ] [\n"
        "                      markets-update-price \"village\" \"wheat\"\n"
        "                      markets-update-price \"city\"    \"goods\"\n"
        "                      markets-update-price \"village\" \"goods\"\n"
        "                      markets-update-price \"city\"    \"wheat\"\n"
        "                    ]",
    )
    texto = substituir(
        texto,
        ";;;; global udpate procedures\n    update-agents\n    update-markets\n    update-nodes\n\n  tick",
        ";;;; global udpate procedures\n    update-agents\n    update-markets\n    update-nodes\n    diag-end-tick   ;; [2014]\n\n  tick",
    )

    # 10. update-markets: indice de preco local com pesos 0.5/0.5 (eq. 20) e foodshortfall escalado
    texto = substituir(
        texto,
        "  / (( wheat-price))\n      set exp-real-income avg-real-income",
        "  / (0.5 * wheat-price + 0.5 * goods-price)   ;; [2014] eq. 20\n      set exp-real-income avg-real-income",
    )
    texto = substituir(
        texto,
        "of owners with [localmkt = where]) /  ((wheat-price))",
        "of owners with [localmkt = where]) /  (0.5 * wheat-price + 0.5 * goods-price)   ;; [2014]",
    )
    texto = substituir(
        texto,
        "  set foodshortfall count workers with [starving? = true] * min-consumption * 7",
        "  set foodshortfall count workers with [starving? = true] * min-consumption * unit-scale   ;; [2014]",
    )

    # 11. markets-release: release-frac configuravel e registro de liberacao
    texto = substituir(
        texto,
        "            let release-stock  (wheat-stock * 0.8)      ;;; allowing markets to release 80% of stock to avoid unusual spikes\n"
        "            set wheat-supply    wheat-supply    + release-stock\n"
        "            set wheat-stock wheat-stock - release-stock",
        "            let release-stock  (wheat-stock * release-frac)   ;; [2014]\n"
        "            set wheat-supply    wheat-supply    + release-stock\n"
        "            set wheat-stock wheat-stock - release-stock\n"
        "            set diag-w-released diag-w-released + release-stock",
    )
    texto = substituir(
        texto,
        "              let release-stock  (goods-stock * 0.8)\n"
        "              set goods-supply    goods-supply    + release-stock\n"
        "              set goods-stock goods-stock - release-stock",
        "              let release-stock  (goods-stock * release-frac)   ;; [2014]\n"
        "              set goods-supply    goods-supply    + release-stock\n"
        "              set goods-stock goods-stock - release-stock\n"
        "              set diag-g-released diag-g-released + release-stock",
    )

    # 12. markets-update-price-filtered (versao com filtro correto por where)
    texto = substituir(
        texto,
        "to markets-export [where x a]",
        "to markets-update-price-filtered [where x]   ;; [2014] atualiza 1 vez por mercado e bem\n"
        "  ask nodes with [market? = true and current-location = where] [\n"
        "    let nodeloc who\n"
        "    if x = \"wheat\" [\n"
        "      set wheat-demand sum [wheat-demand] of turtles with [tag = 1 and loc = nodeloc]\n"
        "      ifelse wheat-supply > 0\n"
        "        [ set wheat-price wheat-price + (price-smoothing * ((wheat-demand / wheat-supply) - wheat-price)) ]\n"
        "        [ set wheat-price wheat-price + 0.01 ]\n"
        "    ]\n"
        "    if x = \"goods\" [\n"
        "      set goods-demand sum [goods-demand] of turtles with [tag = 1 and loc = nodeloc]\n"
        "      ifelse goods-supply > 0\n"
        "        [ set goods-price goods-price + (price-smoothing * ((goods-demand / goods-supply) - goods-price)) ]\n"
        "        [ set goods-price goods-price + 0.01 ]\n"
        "    ]\n"
        "    if wheat-price < 0.0001 [ set wheat-price 0.0001 ] if wheat-price > 200 [ set wheat-price 200 ]\n"
        "    if goods-price < 0.0001 [ set goods-price 0.0001 ] if goods-price > 200 [ set goods-price 200 ]\n"
        "  ]\n"
        "end\n\n\nto markets-export [where x a]",
    )

    # 13. update-agents: selfprod-mode, unit-scale, demand-floor-mode, demand-incl-selfcons, starving?
    texto = substituir(
        texto,
        "to update-agents     ;;;; shift hire-fire procedures here\n\n  ask owners\n  [\n\n    set selfproduction min list productivity cur-output",
        "to update-agents     ;;;; shift hire-fire procedures here\n\n  ask owners\n  [\n\n"
        "    ifelse selfprod-mode = \"proportional\" and max-output > 0\n"
        "      [ set selfproduction (productivity / max-output) * cur-output ]\n"
        "      [ set selfproduction min list productivity cur-output ]   ;; [2014]",
    )
    texto = substituir(
        texto,
        "      ifelse producegood? = \"wheat\"\n"
        "      [ set d-stock-wheat min-consumption * 7 * buffer-stock ]   ;; conversion rate for paper\n"
        "      [ set d-stock-wheat max list (min-consumption * 7) (MPC-Food * (income - incpcost) / [wheat-price] of node localmkt)  ]\n\n\n"
        "      ifelse producegood? = \"goods\"\n"
        "      [ set d-stock-goods  min-consumption * buffer-stock * 7 ]\n"
        "      [ set d-stock-goods (MPC-Good * 5 * (income - incpcost - incfood) / [goods-price] of node localmkt) ] ;; conversion rate for paper",
        "      ifelse producegood? = \"wheat\"\n"
        "      [ set d-stock-wheat min-consumption * unit-scale * buffer-stock ]\n"
        "      [ set d-stock-wheat desired-wheat-demand (income - incpcost) ([wheat-price] of node localmkt) wheat-own-stock ]\n"
        "      ifelse producegood? = \"goods\"\n"
        "      [ set d-stock-goods min-consumption * buffer-stock * unit-scale ]\n"
        "      [ set d-stock-goods (MPC-Good * 5 * (income - incpcost - incfood) / [goods-price] of node localmkt) ]",
    )
    texto = substituir(
        texto,
        "    set wheat-demand r-stock-wheat-trans + r-stock-wheat-inc + r-stock-wheat-sav\n"
        "    set goods-demand r-stock-goods-trans + r-stock-goods-inc + r-stock-goods-sav\n\n  ]",
        "    ifelse demand-incl-selfcons = 1\n"
        "      [ set wheat-demand r-stock-wheat-trans + r-stock-wheat-inc + r-stock-wheat-sav\n"
        "        set goods-demand r-stock-goods-trans + r-stock-goods-inc + r-stock-goods-sav ]\n"
        "      [ set wheat-demand r-stock-wheat-inc + r-stock-wheat-sav\n"
        "        set goods-demand r-stock-goods-inc + r-stock-goods-sav ]\n\n  ]",
    )
    texto = substituir(
        texto,
        "    if status? = \"working\"  or status? = \"fixed\"\n"
        "    [\n"
        "      set d-stock-wheat max list (min-consumption * 7) (MPC-Food * (income - incpcost) / [wheat-price] of node localmkt)  ;; conversion rate for paper\n"
        "      set d-stock-goods (MPC-Good * 5 * (income - incpcost - incfood) / [goods-price] of node localmkt)  ;;\n"
        "    ]",
        "    if status? = \"working\"  or status? = \"fixed\"\n"
        "    [\n"
        "      set d-stock-wheat desired-wheat-demand (income - incpcost) ([wheat-price] of node localmkt) wheat-own-stock   ;; [2014]\n"
        "      set d-stock-goods (MPC-Good * 5 * (income - incpcost - incfood) / [goods-price] of node localmkt)\n"
        "    ]",
    )
    texto = substituir(
        texto,
        "    set savings savings + incsave",
        "    set diag-sav-added diag-sav-added + max list 0 incsave\n    set savings savings + incsave",
    )
    texto = substituir(
        texto,
        "    ifelse wheat-consumption < min-consumption * 7 [set starving? true][set starving? false]   ;; conversion rate for paper",
        "    ifelse wheat-consumption < min-consumption * unit-scale [set starving? true][set starving? false]   ;; [2014]",
    )

    # 14. agents-produce: contabiliza producao fisica
    texto = substituir(
        texto,
        '  if x = "wheat" [ ask owners with [producegood? = "wheat"]\n    [ set wheat-stock wheat-stock + selfproduction + workproduction ]]',
        '  if x = "wheat" [ ask owners with [producegood? = "wheat"]\n'
        '    [ set wheat-stock wheat-stock + selfproduction + workproduction\n'
        '      set diag-w-prod diag-w-prod + selfproduction + workproduction ]]',
    )
    texto = substituir(
        texto,
        '  if x = "goods" [ ask owners with [producegood? = "goods"]\n    [ set goods-stock goods-stock + selfproduction + workproduction ]]',
        '  if x = "goods" [ ask owners with [producegood? = "goods"]\n'
        '    [ set goods-stock goods-stock + selfproduction + workproduction\n'
        '      set diag-g-prod diag-g-prod + selfproduction + workproduction ]]',
    )

    # 15. agents-transfer: contabiliza transferencias para consumo proprio
    texto = substituir(
        texto,
        "      set wheat-stock     wheat-stock     - r-stock-wheat-trans\n"
        "      set wheat-own-stock wheat-own-stock + r-stock-wheat-trans",
        "      set wheat-stock     wheat-stock     - r-stock-wheat-trans\n"
        "      set wheat-own-stock wheat-own-stock + r-stock-wheat-trans\n"
        "      set diag-w-trans diag-w-trans + r-stock-wheat-trans",
    )
    texto = substituir(
        texto,
        "      set goods-stock     goods-stock     - r-stock-goods-trans\n"
        "      set goods-own-stock goods-own-stock + r-stock-goods-trans",
        "      set goods-stock     goods-stock     - r-stock-goods-trans\n"
        "      set goods-own-stock goods-own-stock + r-stock-goods-trans\n"
        "      set diag-g-trans diag-g-trans + r-stock-goods-trans",
    )

    # 16. agents-consume: consume-divisor-mode, unit-scale e contabilizacao fisica
    texto = substituir(
        texto,
        "        if status? = \"working\" or status? = \"fixed\"    [ set w-cons wheat-own-stock / buffer-stock ]\n"
        "        if status? = \"unemployed\" [ set w-cons min-consumption * 7 ]\n\n"
        "        set wheat-consumption   max list 0 (wheat-consumption + (1 * (w-cons - wheat-consumption)))\n"
        "        set wheat-own-stock wheat-own-stock - wheat-consumption",
        "        let div-cons ifelse-value (consume-divisor-mode = \"delta_plus_1\") [buffer-stock + 1] [buffer-stock]   ;; [2014]\n"
        "        if status? = \"working\" or status? = \"fixed\"    [ set w-cons wheat-own-stock / div-cons ]\n"
        "        if status? = \"unemployed\" [ set w-cons min-consumption * unit-scale ]\n\n"
        "        set wheat-consumption   max list 0 (wheat-consumption + (1 * (w-cons - wheat-consumption)))\n"
        "        set wheat-own-stock wheat-own-stock - wheat-consumption\n"
        "        set diag-w-cons diag-w-cons + wheat-consumption",
    )
    texto = substituir(
        texto,
        "        if status? = \"working\" or status? = \"fixed\"    [ set g-cons goods-own-stock / buffer-stock ]\n"
        "        if status? = \"unemployed\" [ set g-cons min-consumption * 7 ]\n\n"
        "        set goods-consumption max list 0 (goods-consumption + (1 * (g-cons - goods-consumption)))\n"
        "        set goods-own-stock goods-own-stock - goods-consumption",
        "        let div-cons ifelse-value (consume-divisor-mode = \"delta_plus_1\") [buffer-stock + 1] [buffer-stock]   ;; [2014]\n"
        "        if status? = \"working\" or status? = \"fixed\"    [ set g-cons goods-own-stock / div-cons ]\n"
        "        if status? = \"unemployed\" [ set g-cons min-consumption * unit-scale ]\n\n"
        "        set goods-consumption max list 0 (goods-consumption + (1 * (g-cons - goods-consumption)))\n"
        "        set goods-own-stock goods-own-stock - goods-consumption\n"
        "        set diag-g-cons diag-g-cons + goods-consumption",
    )

    # 17. agents-sell & report-quant-vector: sell-mode, fix-sell-cap, export-price-mode e matriz espacial de alimentos
    texto = substituir(
        texto,
        "      (foreach sellmkts sellmktquant sellmktprice\n"
        "        [ [?1 ?2 ?3] -> ask node ?1 [set wheat-stock wheat-stock + ?2]\n\n"
        "          set sellmktrev lput (?2 * ?3) sellmktrev\n"
        "        ])\n\n\n"
        "    let totalrev sum(sellmktrev)\n\n\n"
        "      ifelse (localamount < wheat-sell-stock)   ;and (sellprice <= world-wheat-price)\n"
        "        [ set propexport 1 - (localamount / wheat-sell-stock) ]\n"
        "        [ set propexport 0 ]\n\n\n"
        "     let exportamount propexport   * wheat-sell-stock\n"
        "     let exportrev    exportamount * sellprice\n\n"
        "         set wheat-sell-stock max list 0 (wheat-sell-stock - localamount - exportamount)\n\n"
        "             set income totalrev + exportrev",
        "      if localamount > wheat-sell-stock [\n"
        "        set diag-w-sell-excess diag-w-sell-excess + (localamount - wheat-sell-stock)\n"
        "      ]\n"
        "      let orig-idx (localmkt - 1)\n"
        "      (foreach sellmkts sellmktquant sellmktprice\n"
        "        [ [?1 ?2 ?3] -> ask node ?1 [set wheat-stock wheat-stock + ?2]\n"
        "          set diag-w-sold-mkt diag-w-sold-mkt + ?2\n"
        "          if ?2 > 0 [ diag-add-alim orig-idx (?1 - 1) ?2 ]\n"
        "          set sellmktrev lput (?2 * ?3) sellmktrev\n"
        "        ])\n\n"
        "      let totalrev sum(sellmktrev)\n\n"
        "      ifelse (localamount < wheat-sell-stock)\n"
        "        [ set propexport 1 - (localamount / wheat-sell-stock) ]\n"
        "        [ set propexport 0 ]\n\n"
        "      let exportamount propexport * wheat-sell-stock\n"
        "      let exp-unit-p ifelse-value (export-price-mode = \"unit_cost\") [wage-per-unit * 4] [sellprice]   ;; [2014]\n"
        "      let exportrev exportamount * exp-unit-p\n"
        "      set diag-w-exp diag-w-exp + exportamount\n"
        "      set diag-sales-rev diag-sales-rev + totalrev\n"
        "      set diag-export-rev diag-export-rev + exportrev\n\n"
        "      set wheat-sell-stock max list 0 (wheat-sell-stock - localamount - exportamount)\n"
        "      set income totalrev + exportrev",
    )
    texto = substituir(
        texto,
        "      (foreach sellmkts sellmktquant sellmktprice\n"
        "        [ [?1 ?2 ?3] -> ask node ?1 [set goods-stock goods-stock + ?2]\n\n"
        "          set sellmktrev lput (?2 * ?3) sellmktrev\n"
        "        ])\n\n"
        "    let totalrev sum(sellmktrev)\n\n"
        "      ifelse totalamount < goods-sell-stock\n"
        "        [ set propexport 1 - (totalamount / goods-sell-stock) ]\n"
        "        [ set propexport 0 ]\n\n\n"
        "     let exportamount propexport * goods-sell-stock\n"
        "     let exportrev    exportamount * sellprice\n\n"
        "         set goods-sell-stock max list 0.0001 (goods-sell-stock - totalamount - exportamount)\n\n"
        "             set income totalrev + exportrev",
        "      if totalamount > goods-sell-stock [\n"
        "        set diag-g-sell-excess diag-g-sell-excess + (totalamount - goods-sell-stock)\n"
        "      ]\n"
        "      (foreach sellmkts sellmktquant sellmktprice\n"
        "        [ [?1 ?2 ?3] -> ask node ?1 [set goods-stock goods-stock + ?2]\n"
        "          set diag-g-sold-mkt diag-g-sold-mkt + ?2\n"
        "          set sellmktrev lput (?2 * ?3) sellmktrev\n"
        "        ])\n\n"
        "      let totalrev sum(sellmktrev)\n\n"
        "      ifelse totalamount < goods-sell-stock\n"
        "        [ set propexport 1 - (totalamount / goods-sell-stock) ]\n"
        "        [ set propexport 0 ]\n\n"
        "      let exportamount propexport * goods-sell-stock\n"
        "      let exp-unit-p ifelse-value (export-price-mode = \"unit_cost\") [wage-per-unit * 4] [sellprice]   ;; [2014]\n"
        "      let exportrev exportamount * exp-unit-p\n"
        "      set diag-g-exp diag-g-exp + exportamount\n"
        "      set diag-sales-rev diag-sales-rev + totalrev\n"
        "      set diag-export-rev diag-export-rev + exportrev\n\n"
        "      set goods-sell-stock max list 0.0001 (goods-sell-stock - totalamount - exportamount)\n"
        "      set income totalrev + exportrev",
    )

    texto = substituir(
        texto,
        "to-report report-quant-vector [good?]   ;; good? = wheat or goods, prop = proportion sold\n"
        "    let x \"\"\n\n"
        "    if good? = \"wheat\" [set x wheat-sell-stock]\n"
        "    if good? = \"goods\" [set x goods-sell-stock]\n\n"
        "    set sellmktquant (map [ [?1 ?2] -> ifelse-value (?1 > sellprice) [min list (?2 + 2) (x)][max list (?2 - 1) 0] ] sellmktprice sellmktquant)\n\n"
        "    report sellmktquant\n"
        "end",
        "to-report report-quant-vector [good?]   ;; [2014] suporta step_2_1, margin_priority e fix-sell-cap\n"
        "    let x 0\n"
        "    if good? = \"wheat\" [ set x wheat-sell-stock ]\n"
        "    if good? = \"goods\" [ set x goods-sell-stock ]\n"
        "    let up-step (2 * unit-scale / 7)\n"
        "    let dn-step (1 * unit-scale / 7)\n"
        "    ifelse sell-mode = \"margin_priority\" [\n"
        "      let rem x\n"
        "      let n length sellmkts\n"
        "      let idxs n-values n [ ? -> ? ]\n"
        "      let sorted-idxs sort-by [ [?a ?b] -> (item ?a sellmktprice) > (item ?b sellmktprice) ] idxs\n"
        "      let out n-values n [ 0 ]\n"
        "      foreach sorted-idxs [ ?idx ->\n"
        "        let pnet item ?idx sellmktprice\n"
        "        if pnet > sellprice and rem > 0 [\n"
        "          let mk item ?idx sellmkts\n"
        "          let dem ifelse-value (good? = \"wheat\") [[wheat-demand] of node mk] [[goods-demand] of node mk]\n"
        "          let alloc min list rem (max list 0 dem)\n"
        "          if alloc > 0 [\n"
        "            set out replace-item ?idx out alloc\n"
        "            set rem rem - alloc\n"
        "          ]\n"
        "        ]\n"
        "      ]\n"
        "      set sellmktquant out\n"
        "    ] [\n"
        "      set sellmktquant (map [ [?1 ?2] -> ifelse-value (?1 > sellprice) [min list (?2 + up-step) (x)] [max list (?2 - dn-step) 0] ] sellmktprice sellmktquant)\n"
        "      if fix-sell-cap = 1 [\n"
        "        let tot sum sellmktquant\n"
        "        if tot > x and tot > 0 [\n"
        "          let fator (x / tot)\n"
        "          set sellmktquant map [ ?q -> ?q * fator ] sellmktquant\n"
        "        ]\n"
        "      ]\n"
        "    ]\n"
        "    report sellmktquant\n"
        "end",
    )

    # 18. agents-pay: wage-mode (physical vs revenue) e registro de salarios pagos
    texto = substituir(
        texto,
        "          ifelse income > 0\n"
        "          [ set wagebill (workproduction * wage-per-unit * 4) ]\n"
        "          [ set wagebill 0 ]\n\n"
        "          set incpcost wagebill",
        "          ifelse income > 0 [\n"
        "            ifelse wage-mode = \"revenue\" and max-output > 0\n"
        "              [ set wagebill (income * (1 - (productivity / max-output))) ]\n"
        "              [ set wagebill (workproduction * wage-per-unit * 4) ]\n"
        "          ] [ set wagebill 0 ]\n\n"
        "          set incpcost wagebill\n"
        "          set diag-wages-paid diag-wages-paid + wagebill",
    )

    # 19. agents-buy: savings-draw-mode, fix-buy-debit, fix-buy-ration e contabilizacao
    texto = substituir(
        texto,
        "to agents-buy\n\n\n\n"
        "    ask turtles with [tag = 1 and (status? = \"working\" or status? = \"fixed\")]\n"
        "    [\n\n\n"
        "    ;;;; buy food from income\n\n"
        "      let w-demand-inc max list 0 (d-stock-wheat - r-stock-wheat-trans - r-stock-wheat-sub)         ;; wheat demand from income is desired stock less transfer stock less any direct subsidy transfers\n\n"
        "      let foodcost-inc   w-demand-inc * [wheat-price] of node localmkt                              ;; cost of desired consumption from income\n"
        "      let dispinc        income - incpcost                                                        ;; disposible income after investment in production costs. for workers this is zero.\n\n"
        "      ifelse dispinc > foodcost-inc     ;; in this block everything is bought from income\n"
        "      [ set incfood    foodcost-inc\n"
        "        set incsave    dispinc - foodcost-inc\n"
        "        set r-stock-wheat-inc w-demand-inc\n"
        "      ]\n"
        "      [ set incfood    dispinc\n"
        "        set incsave    0\n"
        "        set r-stock-wheat-inc incfood / [wheat-price] of node localmkt\n"
        "      ]\n\n"
        "        set wheat-own-stock wheat-own-stock + r-stock-wheat-inc\n"
        "        let temp r-stock-wheat-inc\n"
        "        ask node localmkt [ set wheat-supply max list 0 (wheat-supply - temp)]\n\n\n"
        "     ;;;; buy food from savings\n\n"
        "        let w-demand-sav max list 0 (d-stock-wheat - r-stock-wheat-trans - r-stock-wheat-sub - r-stock-wheat-inc)\n"
        "        let foodcost-sav w-demand-sav * [wheat-price] of node localmkt\n\n\n"
        "      ifelse savings > foodcost-sav     ;; in this block everything is bought from income\n"
        "      [ set savetransfer      foodcost-sav\n"
        "        set r-stock-wheat-sav w-demand-sav\n"
        "      ]\n"
        "      [ set savetransfer      savings\n"
        "        set r-stock-wheat-sav savings / [wheat-price] of node localmkt\n"
        "      ]\n\n"
        "        set savings savings - savetransfer\n"
        "        set wheat-own-stock wheat-own-stock + r-stock-wheat-sav\n"
        "        set temp r-stock-wheat-inc\n"
        "        ask node localmkt [ set wheat-supply max list 0 (wheat-supply - temp)]\n\n\n"
        "      ;;;; buy goods from income\n\n"
        "      let g-demand-inc max list 0 (d-stock-goods - r-stock-goods-trans)\n\n"
        "      let goodscost-inc   g-demand-inc * [goods-price] of node localmkt\n"
        "      let dispincg        income - incpcost - incfood\n\n"
        "      ifelse dispincg > goodscost-inc     ;; in this block everything is bought from income\n"
        "      [ set incgoods    goodscost-inc\n"
        "        set incsave    incsave - incgoods\n"
        "        set r-stock-goods-inc g-demand-inc\n"
        "      ]\n"
        "      [ set incgoods    dispincg\n"
        "        set incsave    0\n"
        "        set r-stock-goods-inc incgoods / [goods-price] of node localmkt\n"
        "      ]\n\n"
        "        set goods-own-stock goods-own-stock + r-stock-goods-inc\n"
        "        let tempg r-stock-goods-inc\n"
        "        ask node localmkt [ set goods-supply max list 0 (goods-supply - temp)]\n"
        "      ]\n\n"
        "end",
        "to agents-buy   ;; [2014] com interruptores de saque, debito e racionamento fisico\n"
        "  ifelse fix-buy-ration = 1 [\n"
        "    agents-buy-rationed\n"
        "  ] [\n"
        "    ask turtles with [tag = 1 and (status? = \"working\" or status? = \"fixed\")] [\n"
        "      let p-w [wheat-price] of node localmkt\n"
        "      let p-g [goods-price] of node localmkt\n"
        "      let w-demand-inc max list 0 (d-stock-wheat - r-stock-wheat-trans - r-stock-wheat-sub)\n"
        "      let foodcost-inc w-demand-inc * p-w\n"
        "      let dispinc max list 0 (income - incpcost)\n"
        "      ifelse dispinc > foodcost-inc [\n"
        "        set incfood foodcost-inc\n"
        "        set incsave dispinc - foodcost-inc\n"
        "        set r-stock-wheat-inc w-demand-inc\n"
        "      ] [\n"
        "        set incfood dispinc\n"
        "        set incsave 0\n"
        "        set r-stock-wheat-inc incfood / p-w\n"
        "      ]\n"
        "      set wheat-own-stock wheat-own-stock + r-stock-wheat-inc\n"
        "      set diag-w-buy-inc diag-w-buy-inc + r-stock-wheat-inc\n"
        "      let temp r-stock-wheat-inc\n"
        "      ask node localmkt [\n"
        "        if temp > wheat-supply [ set diag-w-mkt-shortfall diag-w-mkt-shortfall + (temp - wheat-supply) ]\n"
        "        set wheat-supply max list 0 (wheat-supply - temp)\n"
        "      ]\n\n"
        "      let w-demand-sav max list 0 (d-stock-wheat - r-stock-wheat-trans - r-stock-wheat-sub - r-stock-wheat-inc)\n"
        "      let foodcost-sav w-demand-sav * p-w\n"
        "      let sav-cap ifelse-value (savings-draw-mode = \"cap_360\") [savings / 360.0] [savings]\n"
        "      ifelse sav-cap > foodcost-sav [\n"
        "        set savetransfer foodcost-sav\n"
        "        set r-stock-wheat-sav w-demand-sav\n"
        "      ] [\n"
        "        set savetransfer sav-cap\n"
        "        set r-stock-wheat-sav sav-cap / p-w\n"
        "      ]\n"
        "      set savings savings - savetransfer\n"
        "      set diag-sav-drawn diag-sav-drawn + savetransfer\n"
        "      set wheat-own-stock wheat-own-stock + r-stock-wheat-sav\n"
        "      set diag-w-buy-sav diag-w-buy-sav + r-stock-wheat-sav\n"
        "      let debit-sav ifelse-value (fix-buy-debit = 1) [r-stock-wheat-sav] [r-stock-wheat-inc]\n"
        "      ask node localmkt [\n"
        "        if debit-sav > wheat-supply [ set diag-w-mkt-shortfall diag-w-mkt-shortfall + (debit-sav - wheat-supply) ]\n"
        "        set wheat-supply max list 0 (wheat-supply - debit-sav)\n"
        "      ]\n\n"
        "      let g-demand-inc max list 0 (d-stock-goods - r-stock-goods-trans)\n"
        "      let goodscost-inc g-demand-inc * p-g\n"
        "      let dispincg max list 0 (income - incpcost - incfood)\n"
        "      ifelse dispincg > goodscost-inc [\n"
        "        set incgoods goodscost-inc\n"
        "        set incsave incsave - incgoods\n"
        "        set r-stock-goods-inc g-demand-inc\n"
        "      ] [\n"
        "        set incgoods dispincg\n"
        "        set incsave 0\n"
        "        set r-stock-goods-inc incgoods / p-g\n"
        "      ]\n"
        "      set goods-own-stock goods-own-stock + r-stock-goods-inc\n"
        "      set diag-g-buy diag-g-buy + r-stock-goods-inc\n"
        "      let tempg r-stock-goods-inc\n"
        "      let debit-g ifelse-value (fix-buy-debit = 1) [tempg] [temp]\n"
        "      ask node localmkt [\n"
        "        if debit-g > goods-supply [ set diag-g-mkt-shortfall diag-g-mkt-shortfall + (debit-g - goods-supply) ]\n"
        "        set goods-supply max list 0 (goods-supply - debit-g)\n"
        "      ]\n"
        "    ]\n"
        "  ]\n"
        "end",
    )

    # 20. agents-migrate & agents-travel: mig-per-tick configuravel e rastreio de partidas, chegadas e matriz 12x12
    texto = substituir(
        texto,
        "      ask n-of 8 agents with [(status? = \"working\"  or status? = \"unemployed\")]",
        "      ask n-of (min list mig-per-tick count agents with [(status? = \"working\" or status? = \"unemployed\")]) agents with [(status? = \"working\" or status? = \"unemployed\")]   ;; [2014]",
    )
    texto = substituir(
        texto,
        "                set direction? report-mig-direction\n\n"
        "                set status? \"migrating\"\n\n"
        "                set income 0\n"
        "                set color green",
        "                set direction? report-mig-direction\n"
        "                set mig-origin-node localmkt\n"
        "                set mig-dest-node migloc\n"
        "                diag-add-mig (localmkt - 1) (migloc - 1) 1\n"
        "                if direction? = \"vc\" [ set diag-mig-out-vc diag-mig-out-vc + 1 ]\n"
        "                if direction? = \"vv\" [ set diag-mig-out-vv diag-mig-out-vv + 1 ]\n"
        "                if direction? = \"cv\" [ set diag-mig-out-cv diag-mig-out-cv + 1 ]\n"
        "                if direction? = \"cc\" [ set diag-mig-out-cc diag-mig-out-cc + 1 ]\n\n"
        "                set status? \"migrating\"\n\n"
        "                set income 0\n"
        "                set color green",
    )
    texto = substituir(
        texto,
        "      [ update-location\n\n"
        "        set localmkt [who] of last-waypoint\n"
        "        agents-find-work localmkt\n"
        "        stop\n"
        "      ]",
        "      [ update-location\n\n"
        "        set localmkt [who] of last-waypoint\n"
        "        set diag-mig-arr diag-mig-arr + 1\n"
        "        set mig-origin-node localmkt\n"
        "        set mig-dest-node nobody\n"
        "        agents-find-work localmkt\n"
        "        stop\n"
        "      ]",
    )

    # 21. Migracao: constantes 2014 (eqs. 21 e 23) e interruptor mig-norm-mode
    texto = substituir(
        texto,
        "    [ set problist lput (1 - report-logistic 1 100 -12 (item x templist)) problist",
        "    [ set problist lput (1 - report-logistic 1.05 30 -8.5 (item x templist)) problist   ;; [2014] eq. 23",
    )
    texto = substituir(
        texto,
        "    set probincomelist lput report-logistic 1 1000 -3.5 (x / y)  probincomelist",
        "    set probincomelist lput report-logistic 1 1500 -3.6 (x / y)  probincomelist   ;; [2014] eq. 21",
    )
    texto = substituir(
        texto,
        "  set tempproblist (map [ [?1 ?2] -> ?1 * ?2 ] xlist ylist )   ;; templist = probability for selecting each location\n\n\n"
        ";; generate cumulative probability\n\n"
        "  let zz []\n"
        "  let x 0\n\n"
        "  let totitems length tempproblist\n\n"
        "  while [x <= (totitems - 1)]\n"
        "  [\n"
        "    ifelse x = 0\n"
        "     [ set zz lput ((item x tempproblist)) zz]\n"
        "     [ set zz lput (((item (x - 1) zz) + (item x tempproblist))) zz]    ;;; cumulative probability\n\n"
        "    set x x + 1\n"
        "  ]\n\n\n\n"
        " report report-norm-list zz   ;; report normalized [scaled between 0 and 1] cumulative probability list is the probability sum exceeds 1",
        "  set tempproblist (map [ [?1 ?2] -> ?1 * ?2 ] xlist ylist )\n"
        "  if mig-norm-mode = \"prob_norm\" [\n"
        "    let soma sum tempproblist\n"
        "    if soma > 1 [ set tempproblist map [ ?p -> ?p / soma ] tempproblist ]\n"
        "  ]\n"
        "  let zz []\n"
        "  let x 0\n"
        "  let totitems length tempproblist\n"
        "  while [x <= (totitems - 1)] [\n"
        "    ifelse x = 0\n"
        "      [ set zz lput ((item x tempproblist)) zz ]\n"
        "      [ set zz lput (((item (x - 1) zz) + (item x tempproblist))) zz ]\n"
        "    set x x + 1\n"
        "  ]\n"
        "  ifelse mig-norm-mode = \"prob_norm\" [ report zz ] [ report report-norm-list zz ]",
    )

    # 22. Preservar report-distance original de 2017 (sem cache que altere RNG)

    # 23. Inserir novos procedimentos auxiliares (flood-update, desired-wheat-demand, agents-buy-rationed, build-dist-matrix e diagnosticos)
    texto = substituir(
        texto,
        "to earthquake-shock\n",
        _novos_procedimentos_2014() + "\n\nto earthquake-shock\n",
    )

    # 24. Inserir novos widgets na interface grafica antes da secao ## MODEL DESCRIPTION
    texto = substituir(
        texto,
        "@#$#@#$#@\n## MODEL DESCRIPTION",
        _widgets_config_2014() + "\n\n@#$#@#$#@\n## MODEL DESCRIPTION",
    )

    return texto


def _novos_procedimentos_2014() -> str:
    return """
to flood-update   ;; [2014] queda de shock-size nas vilas; recuperacao linear apos 360 ticks
  if shock-tick >= 0 and ticks >= shock-tick [
    let dt ticks - shock-tick
    let f 1 - shock-size
    if dt >= 360 [ set f (1 - shock-size) + shock-size * (min list 1 ((dt - 360) / recovery-ticks)) ]
    ask owners with [producegood? = "wheat"] [
      set cur-output max-output * f
      ifelse selfprod-mode = "proportional" and max-output > 0
        [ set selfproduction (productivity / max-output) * cur-output ]
        [ set selfproduction min list productivity cur-output ]
    ]
  ]
end


to-report desired-wheat-demand [disp-inc p-w own-stock]
  let piso (min-consumption * unit-scale)
  if demand-floor-mode = "10days_literal" [ set piso (buffer-stock * min-consumption * unit-scale) ]
  if demand-floor-mode = "target_replenish" [ set piso max list 0 ((buffer-stock * min-consumption * unit-scale) - own-stock) ]
  report max list piso (MPC-Food * disp-inc / p-w)
end


to agents-buy-rationed   ;; [2014] rateio proporcional por mercado e bem quando fix-buy-ration = 1
  let compradores sort turtles with [tag = 1 and (status? = "working" or status? = "fixed")]
  foreach sort nodes with [market? = true] [ m ->
    let mid [who] of m
    let p-w [wheat-price] of m
    let p-g [goods-price] of m
    let loc-comp filter [ ag -> [localmkt] of ag = mid ] compradores
    let sup-w [wheat-supply] of m
    let req-list []
    let tot-req 0
    foreach loc-comp [ ag ->
      let rq 0
      ask ag [
        let dispinc max list 0 (income - incpcost)
        let sav-cap ifelse-value (savings-draw-mode = "cap_360") [savings / 360.0] [savings]
        let w-need max list 0 (d-stock-wheat - r-stock-wheat-trans - r-stock-wheat-sub)
        let w-max-budget (dispinc + sav-cap) / p-w
        set rq min list w-need w-max-budget
      ]
      set req-list lput rq req-list
      set tot-req tot-req + rq
    ]
    let fator-w ifelse-value (tot-req > sup-w and tot-req > 0) [sup-w / tot-req] [1.0]
    (foreach loc-comp req-list [ [ag rq] ->
      let ent (rq * fator-w)
      ask ag [
        let dispinc max list 0 (income - incpcost)
        let gasto-tot ent * p-w
        ifelse dispinc >= gasto-tot [
          set incfood gasto-tot
          set savetransfer 0
          set r-stock-wheat-inc ent
          set r-stock-wheat-sav 0
          set incsave dispinc - gasto-tot
        ] [
          set incfood dispinc
          let rem-gasto gasto-tot - dispinc
          set savetransfer min list savings rem-gasto
          set savings savings - savetransfer
          set diag-sav-drawn diag-sav-drawn + savetransfer
          set r-stock-wheat-inc dispinc / p-w
          set r-stock-wheat-sav savetransfer / p-w
          set incsave 0
        ]
        set wheat-own-stock wheat-own-stock + ent
        set diag-w-buy-inc diag-w-buy-inc + r-stock-wheat-inc
        set diag-w-buy-sav diag-w-buy-sav + r-stock-wheat-sav
      ]
    ])
    ask m [ set wheat-supply max list 0 (wheat-supply - min list sup-w tot-req) ]

    let sup-g [goods-supply] of m
    let req-g-list []
    let tot-req-g 0
    foreach loc-comp [ ag ->
      let rqg 0
      ask ag [
        let dispincg max list 0 (income - incpcost - incfood)
        let g-need max list 0 (d-stock-goods - r-stock-goods-trans)
        set rqg min list g-need (dispincg / p-g)
      ]
      set req-g-list lput rqg req-g-list
      set tot-req-g tot-req-g + rqg
    ]
    let fator-g ifelse-value (tot-req-g > sup-g and tot-req-g > 0) [sup-g / tot-req-g] [1.0]
    (foreach loc-comp req-g-list [ [ag rqg] ->
      let entg (rqg * fator-g)
      ask ag [
        let dispincg max list 0 (income - incpcost - incfood)
        let gasto-g min list dispincg (entg * p-g)
        set incgoods gasto-g
        set r-stock-goods-inc entg
        set incsave max list 0 (dispincg - gasto-g)
        set goods-own-stock goods-own-stock + entg
        set diag-g-buy diag-g-buy + entg
      ]
    ])
    ask m [ set goods-supply max list 0 (goods-supply - min list sup-g tot-req-g) ]
  ]
end


to setup-diagnosticos
  set diag-esp-mig n-values 12 [ n-values 12 [ 0 ] ]
  set diag-esp-alim n-values 12 [ n-values 12 [ 0 ] ]
  if enable-trace = 1 [
    let tag-seed ifelse-value (seed-run >= 0) [seed-run] [behaviorspace-run-number - 1]
    set trace-series-file (word "trace_series_" trace-id "_s" tag-seed ".csv")
    set trace-spatial-file (word "trace_espacial_" trace-id "_s" tag-seed ".csv")
    if file-exists? trace-series-file [ file-delete trace-series-file ]
    if file-exists? trace-spatial-file [ file-delete trace-spatial-file ]
    file-open trace-series-file
    file-print (word
      "step,w_init,g_init,w_end,g_end,w_prod,g_prod,w_trans,g_trans,"
      "w_released,g_released,w_sold_mkt,g_sold_mkt,w_exp,g_exp,w_cons,g_cons,"
      "w_buy_inc,w_buy_sav,g_buy,w_mkt_shortfall,g_mkt_shortfall,"
      "w_sell_excess,g_sell_excess,w_residuo,g_residuo,"
      "wages_paid,sales_rev,export_rev,sav_drawn,sav_added,"
      "mig_out_vc,mig_out_vv,mig_out_cv,mig_out_cc,mig_arr,"
      "pctile_inc_20,pctile_inc_40,pctile_inc_60,pctile_inc_80,pctile_inc_100,"
      "pctile_cons_20,pctile_cons_40,pctile_cons_60,pctile_cons_80,pctile_cons_100,"
      "qcur_inc_1,qcur_inc_2,qcur_inc_3,qcur_inc_4,qcur_inc_5,"
      "qcur_cons_1,qcur_cons_2,qcur_cons_3,qcur_cons_4,qcur_cons_5,"
      "qvesp_inc_1,qvesp_inc_2,qvesp_inc_3,qvesp_inc_4,qvesp_inc_5,"
      "qvesp_cons_1,qvesp_cons_2,qvesp_cons_3,qvesp_cons_4,qvesp_cons_5"
    )
    file-close
    file-open trace-spatial-file
    file-print "step,dia_rel,tipo,orig,dest,valor"
    file-close
  ]
end


to diag-add-mig [o d val]
  if o >= 0 and o < 12 and d >= 0 and d < 12 [
    let row item o diag-esp-mig
    set row replace-item d row ((item d row) + val)
    set diag-esp-mig replace-item o diag-esp-mig row
  ]
end


to diag-add-alim [o d val]
  if o >= 0 and o < 12 and d >= 0 and d < 12 [
    let row item o diag-esp-alim
    set row replace-item d row ((item d row) + val)
    set diag-esp-alim replace-item o diag-esp-alim row
  ]
end


to diag-begin-tick
  set diag-w-init (sum map [ o -> [wheat-stock + wheat-sell-stock + wheat-own-stock] of o ] (sort owners)) + (sum map [ w -> [wheat-own-stock] of w ] (sort workers)) + (sum map [ m -> [wheat-stock + wheat-supply] of m ] (sort (nodes with [market? = true])))
  set diag-g-init (sum map [ o -> [goods-stock + goods-sell-stock + goods-own-stock] of o ] (sort owners)) + (sum map [ w -> [goods-own-stock] of w ] (sort workers)) + (sum map [ m -> [goods-stock + goods-supply] of m ] (sort (nodes with [market? = true])))
  set diag-w-prod 0 set diag-g-prod 0
  set diag-w-trans 0 set diag-g-trans 0
  set diag-w-released 0 set diag-g-released 0
  set diag-w-sold-mkt 0 set diag-g-sold-mkt 0
  set diag-w-exp 0 set diag-g-exp 0
  set diag-w-cons 0 set diag-g-cons 0
  set diag-w-buy-inc 0 set diag-w-buy-sav 0 set diag-g-buy 0
  set diag-w-mkt-shortfall 0 set diag-g-mkt-shortfall 0
  set diag-w-sell-excess 0 set diag-g-sell-excess 0
  set diag-wages-paid 0 set diag-sales-rev 0 set diag-export-rev 0
  set diag-sav-drawn 0 set diag-sav-added 0
  set diag-mig-out-vc 0 set diag-mig-out-vv 0 set diag-mig-out-cv 0 set diag-mig-out-cc 0 set diag-mig-arr 0
  set diag-esp-mig n-values 12 [ n-values 12 [ 0 ] ]
  set diag-esp-alim n-values 12 [ n-values 12 [ 0 ] ]
end


to-report diag-quintil-means [var-flag use-vespera?]
  if use-vespera? [
    let out []
    let q 1
    while [q <= 5] [
      let grp sort (workers with [vespera-quintil = q])
      ifelse length grp > 0 [
        ifelse var-flag = "inc"
          [ set out lput (mean map [ w -> [income] of w ] grp) out ]
          [ set out lput (mean map [ w -> [wheat-consumption] of w ] grp) out ]
      ] [
        set out lput 0 out
      ]
      set q q + 1
    ]
    report out
  ]
  let ord sort-by [ [?a ?b] -> ([income] of ?a < [income] of ?b) or (([income] of ?a = [income] of ?b) and ([who] of ?a < [who] of ?b)) ] (sort workers)
  let n length ord
  let out []
  let q 0
  while [q < 5] [
    let i0 floor (q * n / 5)
    let i1 floor ((q + 1) * n / 5)
    let sub sublist ord i0 i1
    ifelse length sub > 0 [
      ifelse var-flag = "inc"
        [ set out lput (mean map [ w -> [income] of w ] sub) out ]
        [ set out lput (mean map [ w -> [wheat-consumption] of w ] sub) out ]
    ] [
      set out lput 0 out
    ]
    set q q + 1
  ]
  report out
end


to diag-end-tick
  set diag-w-end (sum map [ o -> [wheat-stock + wheat-sell-stock + wheat-own-stock] of o ] (sort owners)) + (sum map [ w -> [wheat-own-stock] of w ] (sort workers)) + (sum map [ m -> [wheat-stock + wheat-supply] of m ] (sort (nodes with [market? = true])))
  set diag-g-end (sum map [ o -> [goods-stock + goods-sell-stock + goods-own-stock] of o ] (sort owners)) + (sum map [ w -> [goods-own-stock] of w ] (sort workers)) + (sum map [ m -> [goods-stock + goods-supply] of m ] (sort (nodes with [market? = true])))
  set diag-w-residuo (diag-w-end - diag-w-init - diag-w-prod + diag-w-cons + diag-w-exp)
  set diag-g-residuo (diag-g-end - diag-g-init - diag-g-prod + diag-g-cons + diag-g-exp)

  if shock-tick >= 1 and ticks = (shock-tick - 1) [
    let ord sort-by [ [?a ?b] -> ([income] of ?a < [income] of ?b) or (([income] of ?a = [income] of ?b) and ([who] of ?a < [who] of ?b)) ] (sort workers)
    let n length ord
    let idx 0
    foreach ord [ w ->
      let q (floor (idx * 5 / n)) + 1
      if q > 5 [ set q 5 ]
      ask w [ set vespera-quintil q ]
      set idx idx + 1
    ]
  ]

  if enable-trace = 1 [
    let emp sort (workers with [status? = "working" or status? = "fixed"])
    let emp-inc map [ w -> [income] of w ] emp
    let emp-cons map [ w -> [wheat-consumption] of w ] emp
    let p-inc ifelse-value (length emp-inc > 0) [map [ p -> report-pctile p emp-inc ] [20 40 60 80 100]] [[0 0 0 0 0]]
    let p-cons ifelse-value (length emp-cons > 0) [map [ p -> report-pctile p emp-cons ] [20 40 60 80 100]] [[0 0 0 0 0]]
    let qc-inc diag-quintil-means "inc" false
    let qc-cons diag-quintil-means "cons" false
    let qv-inc diag-quintil-means "inc" true
    let qv-cons diag-quintil-means "cons" true

    let vals (sentence
      (list ticks diag-w-init diag-g-init diag-w-end diag-g-end diag-w-prod diag-g-prod diag-w-trans diag-g-trans
            diag-w-released diag-g-released diag-w-sold-mkt diag-g-sold-mkt diag-w-exp diag-g-exp diag-w-cons diag-g-cons
            diag-w-buy-inc diag-w-buy-sav diag-g-buy diag-w-mkt-shortfall diag-g-mkt-shortfall
            diag-w-sell-excess diag-g-sell-excess diag-w-residuo diag-g-residuo
            diag-wages-paid diag-sales-rev diag-export-rev diag-sav-drawn diag-sav-added
            diag-mig-out-vc diag-mig-out-vv diag-mig-out-cv diag-mig-out-cc diag-mig-arr)
      p-inc p-cons qc-inc qc-cons qv-inc qv-cons
    )
    let linha ""
    let primeiro true
    foreach vals [ v ->
      ifelse primeiro
        [ set linha (word v) set primeiro false ]
        [ set linha (word linha "," v) ]
    ]
    file-open trace-series-file
    file-print linha
    file-close

    if shock-tick >= 0 [
      let drel ticks - shock-tick
      if (drel >= -30 and drel <= -1) or (drel >= 330 and drel <= 359) [
        file-open trace-spatial-file
        let i 0
        while [i < 12] [
          let j 0
          let row-m item i diag-esp-mig
          let row-a item i diag-esp-alim
          while [j < 12] [
            let vm item j row-m
            if vm > 0 [ file-print (word ticks "," drel ",mig," (i + 1) "," (j + 1) "," vm) ]
            let va item j row-a
            if va > 0 [ file-print (word ticks "," drel ",alim," (i + 1) "," (j + 1) "," va) ]
            set j j + 1
          ]
          set i i + 1
        ]
        file-close
      ]
    ]
  ]
end
"""


def gerar_config_2014(
    origem: Path = DIR_ORIGEM_2017,
    destino: Path = DIR_DESTINO_2014,
) -> Path:
    """Gera arquivos de rede (escalas 100 e 144,49) e o modelo NetLogo `shelscape_2014.nlogo`."""
    destino.mkdir(parents=True, exist_ok=True)
    for nome in ("GIS_faultline_network.txt", "GIS_faultnodes.txt"):
        shutil.copy(origem / nome, destino / nome)

    for sufixo, escala in (("2014_s100", 100.0), ("2014_s144", 144.49)):
        pos = posicoes_2014(escala=escala)
        conferir_rede_2014(pos, escala=escala)
        vilas = [k for k in sorted(pos) if k <= 9]
        cidades = [k for k in sorted(pos) if k >= 10]
        linha = lambda k: f"{k}\t{pos[k][0] / MAX_PX:.7f}\t{pos[k][1] / MAX_PY:.7f}\n"
        (destino / f"location_villages_{sufixo}.txt").write_text("".join(linha(k) for k in vilas), encoding="utf-8")
        (destino / f"location_cities_{sufixo}.txt").write_text("".join(linha(k) for k in cidades), encoding="utf-8")
        (destino / f"location_waypoints_{sufixo}.txt").write_text("", encoding="utf-8")
        (destino / f"location_roads_{sufixo}.txt").write_text(
            "".join(f"{a}\t{b}\t0\n" for a, b, _ in arestas_2014()),
            encoding="utf-8",
        )

    texto_orig = (origem / ARQUIVO_MODELO_2017).read_text(encoding="utf-8")
    texto_2014 = transformar_nlogo_2014(texto_orig)
    modelo_saida = destino / ARQUIVO_MODELO_2014
    modelo_saida.write_text(texto_2014, encoding="utf-8")
    return modelo_saida


if __name__ == "__main__":
    saida = gerar_config_2014()
    print("Modelo 2014 gerado em:", saida)
