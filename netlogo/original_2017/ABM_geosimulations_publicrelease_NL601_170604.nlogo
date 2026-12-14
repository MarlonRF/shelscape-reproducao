;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;                                                       ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;                       SHELscape                       ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;                                                       ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;        DEEP IMPACT: GEO-SIMULATIONS AS A POLICY       ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;               TOOLKIT FOR NATURAL DISASTERS           ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;                                                       ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;                      ASJAD NAQVI                      ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;                                                       ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;                WORLD DEVELOPMENT (2017)               ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;            DOI: 10.1016/j.worlddev.2017.05.015        ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;                                                       ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;          PUBLIC RELEASE VERSION: JUN 04, 2017         ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;                                                       ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;                  NETLOGO VER: 6.0.1                   ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;                                                       ;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;


;;;;;;;;;;;;;;;;;;;;;;;;; EXTENSIONS ;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;

extensions [ nw ]    ;; calls in the network extension for file exports

;;;;;;;;;;;;;;;;;;;;;;;;; PARAMETERS ;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;


breed [ owners owner ]                             ; landowning/business owning class
breed [ workers worker ]                           ; workers
breed [ nodes node ]                               ; generating markers as nodes and markets



breed [ circles circle ]

breed [ faultnodes faultnode ]                       ; temp breed for faultline nodes and epicenters


undirected-link-breed [ edges edge ]                 ; spawning links for road networks
undirected-link-breed [ faultlines faultline ]       ; spawning links for faultlines and epicenters

directed-link-breed [ home-links home-link ]
directed-link-breed [ sell-links sell-link ]
directed-link-breed [ mig-links  mig-link  ]
directed-link-breed [ mkt-links  mkt-link  ]
directed-link-breed [ flow-links flow-link ]


globals
[

;;; input files

   vill-file
   city-file
   road-file
   waypoints

;;; world globals
  village-size
  city-size
  villagelist                          ; list of village patches
  citylist                             ; list of city patches
  maxnetworkdist                       ; maximum distance in a network
  maxlinkdist                          ; maximum distance to the faultline (only for GIS experiments)
  stable-wheat-price                   ; store the pre-shock wheat price level
  GDP
  labutil
  caputil


;;; path-finding globals               ; all variables borrowed from ShortestPathv4 [Bennet 2007]
  routing-distance-history
  routing-hops-history
  edge-to-delete
  history-length
  inf-distance
  inf-hops

;;; layout globals
  path-color
  node-color
  link-color
  pruning-bias


;;; starvation globals
   foodshortfall
   foodhorde

;;; flow globals
    flow-mean
    modelspec


;;; earthquake shock globals: output loss
    alpha11
    alpha12
    beta1

;;; earthquake shock globals: life loss
    alpha21
    alpha22
    beta2

]

links-own
[
  total-length           ; length of road
  value
  flow
]

patches-own
[
  loctype?               ; village patches (changed to true / false) "village" or "city"
  loc                    ; location sequence
  cluster                ; shock cluster
  on-color               ; store the color number if environ is on
  off-color              ; store the color number if environ is off
 ]


turtles-own
[
  tag                    ; =1 if a primary agent
  locator                ; identifies origin of each agent
  current-location       ; identifies the current location of each turtle
  wheat-stock            ; wheat-stock owned
  goods-stock            ; goods-stock owned
  localmkt               ; market at current location
]

nodes-own
[
  market?               ; true if a market node
  localjobs             ; local jobs
  wheat-supply          ; supply of wheat in each market
  goods-supply          ; supply of goods in each market
  wheat-price           ; weighted price for wheat
  goods-price           ; weighted price for goods
  wheat-demand          ; average demand of wheat...smoothed out series added in 5.59
  goods-demand          ; average demand of goods...smoothed out series added in 5.59
  exp-real-income       ; expected real income
  avg-real-income       ; average income weighted by prices (right now just the price of goods)
  wheat-transport       ; how much wheat is required in cities
  goods-transport       ; how much good is required in villages
  connected?            ; binary for connected
  adjacency-set         ; neighbors
  best-distance         ; shortest distance
  best-predecessor      ; previous node in best path
  dist0                 ; distance to faultline
  labor                 ; total workforce here
]

owners-own
[
  income                 ; income
  incsave                ; income saved
  incfood                ; income food
  incgoods               ; income goods
  incpcost               ; production costs
  starving?              ; true = starving
  savetransfer           ; amount of money tranferred from savings for consumption
  producegood?           ; type of goods produced: wheat or tradeable good in this model. this can be a string as well. for example [g1 g2 g3 g4] can take values [1 0 0 0] where g1 can be wheat
  hiring?                ; 1 if there are job openings: condition unless full production is reached.
  status?                ; "working" "unemployed" "migrating" "permanent" "temporary"
  max-output             ; max output a capitalist can produce
  cur-output             ; current output produced
  selfproduction         ; amount of land self-cultivated
  workproduction         ; total workers production
  workforce              ; actual workforce employed
  productivity           ; own productivity
  wagerate               ; wage bill / workforce
  wagebill               ; cost of output produced
  sellprice              ; price at which owner is selling: costs + markup
  propexport             ; export to foreign market
  d-stock-wheat          ; desired wheat stock
  r-stock-wheat-trans    ; realized wheat stock from own transfers
  r-stock-wheat-inc      ; realized wheat stock from inc
  r-stock-wheat-sav      ; realized wheat stock from savings
  r-stock-wheat-sub      ; realized wheat stock from direct subsidies
  d-stock-goods          ; desired goods stock
  r-stock-goods-trans    ; realized goods stock
  r-stock-goods-inc      ; realized goods stock
  r-stock-goods-sav      ; realized goods stock
  wheat-sell-stock       ; amount available for selling wheat
  goods-sell-stock       ; amount available for selling goods
  wheat-own-stock        ; the total wheat stock for consumption only
  goods-own-stock        ; the total goods stock for consumption only
  wheat-consumption      ; current consumption wheat
  goods-consumption      ; current consumption food
  wheat-demand           ; demand of wheat
  goods-demand           ; demand of good
  savings                ; money savings
  money                  ; total wealth in money terms
  sellmkts               ; list of markets to sell in [local regional1 regional2....]
  sellmktprice           ; market price list of markets
  sellmktquant           ; amount sold in local markets
  sellmktrev             ; revenue from markets
]

workers-own
[

  miglist                ; pontential locations for migration
  migproblist            ; probability list
  migloc                 ; where to migration to
  mighistory             ; history of locations worked
  pointlist              ; list of coordinates
  status?                ; current status;  "working" "unemployed" "migrating"
  direction?             ; vv: village to village , vc: village to city etc.
  distdest               ; distance to final destination
  income                 ; income
  incsave
  incfood
  incgoods
  incpassets
  incpcost
  starving?
  savetransfer
  max-productivity       ; max productivity
  cur-productivity       ; current productivity
  d-stock-wheat          ; desired wheat stock
  r-stock-wheat-trans    ; realized wheat stock from own transfers
  r-stock-wheat-inc      ; realized wheat stock from inc
  r-stock-wheat-sav      ; realized wheat stock from savings
  r-stock-wheat-sub      ; realized wheat stock from subsidies
  d-stock-goods          ; desired goods stock
  r-stock-goods-trans    ; realized goods stock from own transfers
  r-stock-goods-inc      ; realized goods stock from inc
  r-stock-goods-sav      ; realized goods stock from savings
  wheat-demand           ; demand of wheat per turtle
  goods-demand           ; demand of good  per turtle
  wheat-own-stock        ; the total wheat stock for consumption only.
  goods-own-stock        ; the total goods stock for consumption only.
  wheat-consumption
  goods-consumption
  prev-waypoint          ; last way point
  next-waypoint          ; next waypoint
  last-waypoint          ; last waypoint in list
  distance-gone          ; distance traveled till next node
  distance-to-go         ; distance left to travel
  distance-market        ; euclidean distance to market
  savings                ; savings
  money                  ; total wealth

]




faultnodes-own
[ serial ]


;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;  SETUP  ;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;

to setup

  ca
  no-display


  setup-global          ;; update global variables
  setup-environment     ;; patches and all
  setup-links           ;; road networks
  setup-owners
  setup-workers
  setup-basepop



  setup-faultline


  update-agents

  display
  reset-ticks
end


to setup-global


  set villagelist  []
  set citylist     []



  ask patches [set loctype? ""]



      set village-size 3
      set city-size    3

      set vill-file "location_villages_GIS.txt"
      set city-file "location_cities_GIS.txt"
      set waypoints "location_waypoints_GIS.txt"
      set road-file "location_roads_GIS.txt"


      set alpha11 1
      set alpha12 8
      set beta1   5

      set alpha21 1
      set alpha22 0.4
      set beta2   4


end

to setup-environment

  set-default-shape nodes "building store"
  create-nodes 200 [ set size 1 ]
  ask node 0 [die]


;;;  villages


  file-open vill-file
  while [not file-at-end?]
    [
      let xydata read-from-string (word "[" file-read-line "]")
      ask patches [if distancexy (item 1 xydata * max-pxcor) (item 2 xydata * max-pycor) < village-size [ set pcolor yellow set loc item 0 xydata set loctype? "village" ;set cluster item 3 xydata
          ]]

      set villagelist lput item 0 xydata villagelist
      ask node (item 0 xydata)
        [
          setxy (item 1 xydata * max-pxcor) (item 2 xydata * max-pycor)
          set color orange
          set size 2
          set market? true
 ;         set shockvill? false
          set current-location "village"
          set locator who

        ]
    ]
  file-close

  ask patches [if loctype? = "village" [ set pcolor scale-color yellow (90 + random 10) 40 150 set off-color black ]]



;;;    cities



  file-open city-file
  while [not file-at-end?]
  [
    let xydata read-from-string (word "[" file-read-line "]")
    ask patches [if distancexy (item 1 xydata * max-pxcor) (item 2 xydata * max-pycor) < city-size [set pcolor gray set loc item 0 xydata set loctype? "city"  ;set cluster item 3 xydata
        ]]

    set citylist lput item 0 xydata citylist
    ask node (item 0 xydata)
      [
        setxy (item 1 xydata * max-pxcor) (item 2 xydata * max-pycor)
        set market? true
        set color lime
        set size 2
        set current-location "city"
        set locator who
      ]
  ]
  file-close
  ask patches [if loctype? = "city" [ set pcolor scale-color grey (120 + random 20) 50 150 set off-color black ]]




;;;    additional waypoints for roads




    file-open "location_waypoints_GIS.txt"
    while [not file-at-end?]
    [
      let xydata read-from-string (word "[" file-read-line "]")

      ask node (first xydata)
      [
        setxy (item 1 xydata * max-pxcor) (item 2 xydata * max-pycor)
        set current-location "waypoint"
        set color white
        set size 2
        set market? false
      ]
    ]
    file-close





  ask nodes with [xcor = 0 and ycor = 0] [die]



  ask nodes with [market? = true]
  [
    set wheat-price 10
    set goods-price 10
    set wheat-supply 1000
    set goods-supply 1000

    set shape "circle 2"
    set size 2

  ]


  ask patches [set on-color pcolor]




end


to setup-links
  clear-links
  file-open road-file
  while [not file-at-end?]
  [
    let network read-from-string (word "[" file-read-line "]")
    ask node (item 0 network)
    [
      create-edge-with node (item 1 network)
      [
        set color white
        set thickness 1
        set total-length precision (link-length) 4
      ]
    ]

  ]
  file-close

  set pruning-bias 10
  set inf-hops 5
  set inf-distance (world-height * world-width * inf-hops)

  let graph-connected? false
  let first-time? true

  ask nodes [
    set graph-connected? is-graph-connected?
    set adjacency-set edge-neighbors
  ]


  set maxnetworkdist (report-max-netdist sentence villagelist citylist) * 1

;  ask nodes with [market? = true]
;  [ create-mig-links-to other nodes with [market? = true] [set hidden? true set color green]
;    create-mkt-links-to other nodes with [market? = true] [set hidden? true set color blue ]
;    ]



end




to setup-faultline    ;;; correct this procedure. it needs to use max rel x derived from network above.

  set-default-shape faultnodes "square"

  create-faultnodes 10

  let minwho min[who] of faultnodes - 1
  ask faultnodes [set serial who - minwho]


  file-open "GIS_faultnodes.txt"
  while [not file-at-end?]
  [
    let xydata read-from-string (word "[" file-read-line "]")


    ask faultnodes with [serial = (item 0 xydata)]
      [
        setxy (item 1 xydata * max-pxcor) (item 2 xydata * max-pycor)
        set size 1
        set color black

      ]
  ]
  file-close

; ask nodes with [xcor = 0 and ycor = 0] [die]


   ;;; setup faultline here
    file-open "GIS_faultline_network.txt"
  while [not file-at-end?]
  [
    let network read-from-string (word "[" file-read-line "]")
    ask faultnodes with [serial = (item 0 network)]
    [
      create-faultline-with one-of faultnodes with [serial =  (item 1 network)]
      [
        set color red
        set thickness 1
  ;  set cost floor random-normal 10 3
      ]
    ]
  ]
  file-close

  ask faultnodes with [not any? link-neighbors] [die]

  let templink one-of faultlines
  set maxlinkdist report-max-linkdist

end





to setup-owners
  set-default-shape owners "person construction"


  foreach villagelist [ ?1 ->
    create-owners 1
    [ move-to one-of (patches with [loctype? = "village" and loc = ?1 and not any? other owners-here])] ]



  foreach citylist [ ?1 ->
    create-owners 1
    [ move-to one-of (patches with [loctype? = "city"    and loc = ?1 and not any? other owners-here])] ]





  ask owners  [
    set size 1
    set workforce count workers-here
    set tag 1
    set locator loc
    set status? "working"
    set money 100
    set savings 50
    set max-output average-output * 7 ;;; 7 = conversion rate for paper.
    set cur-output max-output
    set hiring? true
    set productivity production-capacity * 7
    set selfproduction min list productivity cur-output
    set incfood 1



;*** defining a custom output value


      let outputlist [4 5 8]
      (foreach citylist outputlist [ [?1 ?2] ->
        ask owners with [loc = ?1]
        [
          set max-output average-output * 7 * ?2
          set cur-output max-output
          ]
      ]
        )




    update-location

    set sellmkts     []
    set sellmktprice []
    set sellmktquant []
    set sellmktrev   []

  ]



  ask owners with [current-location = "village"]
  [
    set shape "triangle"
    set color orange
    set producegood? "wheat"

    set sellmkts report-distance-markets 65    ;; 65 is an aribitrary radius to prevent the model searching over all markets in the map. makes the code slightly faster

    foreach sellmkts
    [ ?1 ->
      set sellmktprice lput (([wheat-price] of node ?1) - ((report-distance loc ?1) / maxnetworkdist)) sellmktprice
      set sellmktquant lput 0 sellmktquant
      set sellmktrev   lput 0 sellmktrev

      ask node ?1 [
        create-sell-link-from myself
        [set hidden? true]
        ;[set color violet set thickness 0.05]
        ]

    ]
  ]

  ask owners with [current-location = "city"]
  [
    set shape "square"
    set color red
    set producegood? "goods"


    set sellmkts report-distance-markets 65

    foreach sellmkts
    [ ?1 ->
      set sellmktprice lput (([goods-price] of node ?1) - ((report-distance loc ?1) / maxnetworkdist)) sellmktprice
      set sellmktquant lput 0 sellmktquant
      set sellmktrev   lput 0 sellmktrev

      ask node ?1 [
        create-sell-link-from myself
        [set hidden? true]
        ;[set color blue set thickness 0.05]
        ]
    ]
  ]


end



to setup-workers
  set-default-shape workers "person"

  let prop-urban round (0.2 * total-workers)
  let workers-per-owner round (total-workers / count owners with [current-location = "village"])

  ask owners with [current-location = "village" ]
  [ hatch-workers workers-per-owner
    [
    set size 1                                                                      ;; default size
    set locator loc
    set color blue                                                                 ;; initial color
    set money 0                                                                    ;; set initial money equal to 0
    set migloc nobody
    set tag 1
    set status? "working"
    set max-productivity production-capacity * 7
    set wheat-own-stock 100
    set goods-own-stock 100
    set income 0.001
    set wheat-consumption 0.001

    face node localmkt                                                         ;; von-Neumann neighborhood (r=1)
    update-location
    set miglist report-miglist
    set mighistory []
    set mighistory lput localmkt mighistory

    ]
  ]

    ask n-of prop-urban workers
      [
        let targetnode report-nearest-market citylist
        move-to one-of owners with [current-location = "city" and locator = targetnode ]

        update-location
        face node localmkt
        set miglist report-miglist
      ]



end


to setup-basepop


  ask owners
  [
    let workers-per-owner 5

    hatch-workers workers-per-owner
    [
      set status? "fixed"
      set size 1                                                                      ;; default size
      set locator loc
      set color pink                                                                 ;; initial color
      set money 0                                                                    ;; set initial money equal to 0
      set migloc nobody
      set tag 1

      set max-productivity production-capacity * 7
      set wheat-own-stock 100
      set goods-own-stock 100
      set income 0.001
      set wheat-consumption 0.001

      face node localmkt                                                         ;; von-Neumann neighborhood (r=1)
      update-location
      set miglist report-miglist
      set mighistory []
    ]
  ]


end



to setup-circles
  set-default-shape circles "circle 2"
  let temp count nodes

  create-circles temp
  [
    move-to one-of nodes with [not any? circles-here]
    set size 10
    set color blue

    ]

end





;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;   GO   ;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;

to go

;;;; visuals


                  ask patches [set pcolor  off-color ]
                  ask edges   [set hidden? false     ]


;;;; markets release stock
                    markets-release "city"    "wheat"
                    markets-release "village" "wheat"
                    markets-release "city"    "goods"
                    markets-release "village" "goods"

;;;; markets update price
                    markets-update-price "village" "wheat"
                    markets-update-price "city"    "goods"
                    markets-update-price "village" "goods"
                    markets-update-price "city"    "wheat"


;;;; production
                    agents-produce  "wheat"
                    agents-produce  "goods"

;;;; transfer for own consumption
                    agents-transfer owners "wheat"
                    agents-transfer owners "goods"

;;;; sell goods
                    agents-sell owners "city"    "goods"
                    agents-sell owners "village" "wheat"

;;;; pay wages to workers
                    agents-pay "city"
                    agents-pay "village"

;;;; agents buy goods
                    agents-buy

;;;;  consume goods
                    agents-consume owners  "wheat"
                    agents-consume owners  "goods"
                    agents-consume workers "wheat"
                    agents-consume workers "goods"



;;;; migration decisions
                  if ticks > 50 [ agents-migrate workers ]   ;; some initial ticks to allow the model to settle down if starting from scratch
                  agents-travel  workers


;;;; global udpate procedures
    update-agents
    update-markets
    update-nodes

  tick
end





;;;;;;;;;;;;;;;
;;; markets ;;;
;;;;;;;;;;;;;;;




to update-markets


  ask nodes with [market? = true]
  [
    let where locator
    ifelse any? workers with [localmkt = where and (status? = "working" or status? = "fixed")]
    [
      set avg-real-income max list 0.0001 (mean[income] of workers with [localmkt = where and (status? = "working"  or status? = "fixed")])  / (( wheat-price))
      set exp-real-income avg-real-income
      ]
    [ set avg-real-income 0.0001
      set exp-real-income (mean[cur-output - selfproduction] of owners with [localmkt = where]) /  ((wheat-price))
      ]



    set localjobs count owners with [hiring? = true and locator = [who] of myself]

    if wheat-stock  < 0 [ set wheat-stock  0 ]
    if goods-stock  < 0 [ set goods-stock  0 ]
    if goods-supply < 0 [ set goods-supply 0 ]
    if wheat-supply < 0 [ set wheat-supply 0 ]
    if avg-real-income > 200 [set avg-real-income 200]
    if exp-real-income > 200 [set exp-real-income 200]
  ]


  set foodshortfall count workers with [starving? = true] * min-consumption * 7
  set foodhorde sum[cur-output] of owners with [current-location = "village"] * (1 - 0.8)



end


to markets-release [where x]              ;;; a = prop to release b = prop-local c = prop-export

  ask nodes with [market? = true and current-location = where]
    [
      if x = "wheat"
        [
          if wheat-stock > 0
          [
            let release-stock  (wheat-stock * 0.8)      ;;; allowing markets to release 80% of stock to avoid unusual spikes
            set wheat-supply    wheat-supply    + release-stock
            set wheat-stock wheat-stock - release-stock
          ]
        ]


          if x = "goods"
          [
            if goods-stock > 0
            [
              let release-stock  (goods-stock * 0.8)
              set goods-supply    goods-supply    + release-stock
              set goods-stock goods-stock - release-stock
            ]
          ]
    ]


end

to markets-update-price [where x]    ;; where = location goods = wheat or goods, varorfix = variable or fixed. 0=var, 1=fixed, fixprice = some constant c > 0, 0 otherwise


    ask nodes with [market? = true]
    [
      let nodeloc who

      if x = "wheat"
      [ set wheat-demand sum[wheat-demand] of turtles with [tag = 1 and loc = nodeloc]

        ifelse wheat-supply > 0
        [ set wheat-price wheat-price + (price-smoothing * ((wheat-demand / wheat-supply) - wheat-price)) ]    ;; if markets are stable, smooth out price over time
        [ set wheat-price wheat-price + 0.01 ]                                                               ;; otherwise start increasing market prices
      ]

      if x = "goods"
      [ set goods-demand sum[goods-demand] of turtles with [tag = 1 and loc = nodeloc]

        ifelse goods-supply > 0
        [ set goods-price goods-price + (price-smoothing * ((goods-demand / goods-supply) - goods-price)) ]
        [ set goods-price goods-price + 0.01 ]
      ]
    ]



  ask nodes with [market? = true]
  [
    let max-price 0
    set max-price 200

    if wheat-price < 0.0001 [set wheat-price 0.0001] if wheat-price > max-price [set wheat-price max-price]
    if goods-price < 0.0001 [set goods-price 0.0001] if goods-price > max-price [set goods-price max-price]
  ]

end



to markets-export [where x a]

  ask nodes with [market? = true and current-location = where]
  [
   if x = "goods"
   [ set goods-stock goods-stock * (1 - a) ]

   if x = "wheat"
   [ set wheat-stock wheat-stock * (1 - a) ]
  ]

end







;;;;;;;;;;;;;;
;;; agents ;;;
;;;;;;;;;;;;;;



to update-agents     ;;;; shift hire-fire procedures here

  ask owners
  [

    set selfproduction min list productivity cur-output



    if propexport > 1 [set propexport 1]

    if status? = "working" or status? = "fixed"
    [
      ifelse producegood? = "wheat"
      [ set d-stock-wheat min-consumption * 7 * buffer-stock ]   ;; conversion rate for paper
      [ set d-stock-wheat max list (min-consumption * 7) (MPC-Food * (income - incpcost) / [wheat-price] of node localmkt)  ]


      ifelse producegood? = "goods"
      [ set d-stock-goods  min-consumption * buffer-stock * 7 ]
      [ set d-stock-goods (MPC-Good * 5 * (income - incpcost - incfood) / [goods-price] of node localmkt) ] ;; conversion rate for paper
    ]

    set wheat-demand r-stock-wheat-trans + r-stock-wheat-inc + r-stock-wheat-sav
    set goods-demand r-stock-goods-trans + r-stock-goods-inc + r-stock-goods-sav

  ]




ask workers[
    if status? = "working"  or status? = "fixed"
    [
      set d-stock-wheat max list (min-consumption * 7) (MPC-Food * (income - incpcost) / [wheat-price] of node localmkt)  ;; conversion rate for paper
      set d-stock-goods (MPC-Good * 5 * (income - incpcost - incfood) / [goods-price] of node localmkt)  ;;
    ]


    set wheat-demand r-stock-wheat-trans + r-stock-wheat-inc + r-stock-wheat-sav
    set goods-demand r-stock-goods-trans + r-stock-goods-inc + r-stock-goods-sav
]


    ask turtles with [tag = 1]
  [


    set savings savings + incsave
    set money savings

    ifelse wheat-consumption < min-consumption * 7 [set starving? true][set starving? false]   ;; conversion rate for paper

    if wheat-demand < 0 [set wheat-demand 0]
    if goods-demand < 0 [set goods-demand 0]

    if wheat-own-stock < 0 [set wheat-own-stock 0]
    if goods-own-stock < 0 [set goods-own-stock 0]

    if incfood  < 0 [set incfood  0] if incfood > income [set incfood income]
    if incgoods < 0 [set incgoods 0]
    if incsave  < 0 [set incsave  0]


    if savings  < 0 [ set savings  0 ]
    if money    < 0 [ set money    0 ]
    if income   < 0 [ set income   0 ]
  ]


end



to agents-produce [x]   ;;; x = "wheat" or "good"

  if x = "wheat" [ ask owners with [producegood? = "wheat"]
    [ set wheat-stock wheat-stock + selfproduction + workproduction ]]


  if x = "goods" [ ask owners with [producegood? = "goods"]
    [ set goods-stock goods-stock + selfproduction + workproduction ]]


  ask owners [
    update-sell-price
    if sellprice > 50 [ update-sell-price]    ;; built-in model self check
  ]


end

to update-sell-price
  let totalprod selfproduction + workproduction

 let transfer-rate 0

 ifelse totalprod > 0
 [set transfer-rate r-stock-wheat-trans / totalprod]
 [set transfer-rate 0]

  if transfer-rate > 0.9999 [set transfer-rate 0.9999]

  let sellrate2 0



  set sellprice ((wage-per-unit * 4) / ((1 - (transfer-rate)) * (0.8 )))    ;;; 4 = conversion rate for paper
end



to agents-transfer [agents x]    ;;; x = type of good. c = min consumption d = stock turnover

  ask agents
  [
    if x = "wheat"
    [
      let expect-transfer-wheat 0
      set expect-transfer-wheat d-stock-wheat



      ifelse wheat-stock > expect-transfer-wheat [ set r-stock-wheat-trans expect-transfer-wheat ][ set r-stock-wheat-trans wheat-stock ]

      set wheat-stock     wheat-stock     - r-stock-wheat-trans
      set wheat-own-stock wheat-own-stock + r-stock-wheat-trans

          let sellamt           wheat-stock      * 0.8
          set wheat-sell-stock  wheat-sell-stock + sellamt
          set wheat-stock       wheat-stock      - sellamt
    ]

    if x = "goods"
    [
      let expect-transfer-goods 0
      set expect-transfer-goods d-stock-goods



     ifelse goods-stock > expect-transfer-goods [ set r-stock-goods-trans expect-transfer-goods ][ set r-stock-goods-trans goods-stock ]

      set goods-stock     goods-stock     - r-stock-goods-trans
      set goods-own-stock goods-own-stock + r-stock-goods-trans

          let sellamt           goods-stock      * 0.8
          set goods-sell-stock  goods-sell-stock + sellamt
          set goods-stock       goods-stock      - sellamt
    ]
  ]
end


to agents-consume [agent x]

  ask agent
  [
    if x = "wheat"
    [
      ifelse wheat-own-stock > 0
      [
        let w-cons 0

        if status? = "working" or status? = "fixed"    [ set w-cons wheat-own-stock / buffer-stock ]
        if status? = "unemployed" [ set w-cons min-consumption * 7 ]

        set wheat-consumption   max list 0 (wheat-consumption + (1 * (w-cons - wheat-consumption)))
        set wheat-own-stock wheat-own-stock - wheat-consumption
      ]
      [ set wheat-consumption 0 ]
   ]

    if x = "goods"
    [
      ifelse goods-own-stock > 0
      [

        let g-cons 0

        if status? = "working" or status? = "fixed"    [ set g-cons goods-own-stock / buffer-stock ]
        if status? = "unemployed" [ set g-cons min-consumption * 7 ]

        set goods-consumption max list 0 (goods-consumption + (1 * (g-cons - goods-consumption)))
        set goods-own-stock goods-own-stock - goods-consumption
      ]
      [ set goods-consumption 0]
    ]
  ]

end



to agents-sell [agents place x]


  ask agents with [current-location = place]
  [

    if x = "wheat"
    [
      set sellmktprice report-price-vector x
      set sellmktquant report-quant-vector x


      let localamount sum(sellmktquant)
      set sellmktrev []

      (foreach sellmkts sellmktquant sellmktprice
        [ [?1 ?2 ?3] -> ask node ?1 [set wheat-stock wheat-stock + ?2]

          set sellmktrev lput (?2 * ?3) sellmktrev
        ])


    let totalrev sum(sellmktrev)


      ifelse (localamount < wheat-sell-stock)   ;and (sellprice <= world-wheat-price)
        [ set propexport 1 - (localamount / wheat-sell-stock) ]
        [ set propexport 0 ]


     let exportamount propexport   * wheat-sell-stock
     let exportrev    exportamount * sellprice

         set wheat-sell-stock max list 0 (wheat-sell-stock - localamount - exportamount)

             set income totalrev + exportrev
  ;           set money  money    + income

    ]


    if x = "goods"
    [
      set sellmktprice report-price-vector x
      set sellmktquant report-quant-vector x


      let totalamount sum(sellmktquant)
      set sellmktrev []

      (foreach sellmkts sellmktquant sellmktprice
        [ [?1 ?2 ?3] -> ask node ?1 [set goods-stock goods-stock + ?2]

          set sellmktrev lput (?2 * ?3) sellmktrev
        ])

    let totalrev sum(sellmktrev)

      ifelse totalamount < goods-sell-stock
        [ set propexport 1 - (totalamount / goods-sell-stock) ]
        [ set propexport 0 ]


     let exportamount propexport * goods-sell-stock
     let exportrev    exportamount * sellprice

         set goods-sell-stock max list 0.0001 (goods-sell-stock - totalamount - exportamount)

             set income totalrev + exportrev
   ;          set money  money    + income
    ]
  ]
end



to agents-pay [where]
  ask owners
    [

      set workforce count workers-here with [status? = "working" or status? = "fixed"]

      ifelse workforce > 0
        [ let totalprod sum[max-productivity] of workers-here with [status? = "working" or status? = "fixed"]
          set workproduction max list 0 (min list (cur-output - selfproduction) totalprod)

          ifelse income > 0
          [ set wagebill (workproduction * wage-per-unit * 4) ]
          [ set wagebill 0 ]

          set incpcost wagebill

          ifelse workproduction > 0 [set wagerate wagebill / workproduction] [set wagerate 0.001]
          let avg-worker-productivity workproduction / workforce

          let temp wagerate
          ask workers-here with [status? = "working" or status? = "fixed"]

            [ set cur-productivity min list avg-worker-productivity max-productivity
              set income temp * cur-productivity
            ]
        ]
        [
          set wagebill 0
          set incpcost 0

          set wagerate wage-per-unit * 4
        ]

     ]
end





to agents-buy



    ask turtles with [tag = 1 and (status? = "working" or status? = "fixed")]
    [


    ;;;; buy food from income

      let w-demand-inc max list 0 (d-stock-wheat - r-stock-wheat-trans - r-stock-wheat-sub)         ;; wheat demand from income is desired stock less transfer stock less any direct subsidy transfers

      let foodcost-inc   w-demand-inc * [wheat-price] of node localmkt                              ;; cost of desired consumption from income
      let dispinc        income - incpcost                                                        ;; disposible income after investment in production costs. for workers this is zero.

      ifelse dispinc > foodcost-inc     ;; in this block everything is bought from income
      [ set incfood    foodcost-inc
        set incsave    dispinc - foodcost-inc
        set r-stock-wheat-inc w-demand-inc
      ]
      [ set incfood    dispinc
        set incsave    0
        set r-stock-wheat-inc incfood / [wheat-price] of node localmkt
      ]

        set wheat-own-stock wheat-own-stock + r-stock-wheat-inc
        let temp r-stock-wheat-inc
        ask node localmkt [ set wheat-supply max list 0 (wheat-supply - temp)]


     ;;;; buy food from savings

        let w-demand-sav max list 0 (d-stock-wheat - r-stock-wheat-trans - r-stock-wheat-sub - r-stock-wheat-inc)
        let foodcost-sav w-demand-sav * [wheat-price] of node localmkt


      ifelse savings > foodcost-sav     ;; in this block everything is bought from income
      [ set savetransfer      foodcost-sav
        set r-stock-wheat-sav w-demand-sav
      ]
      [ set savetransfer      savings
        set r-stock-wheat-sav savings / [wheat-price] of node localmkt
      ]

        set savings savings - savetransfer
        set wheat-own-stock wheat-own-stock + r-stock-wheat-sav
        set temp r-stock-wheat-inc
        ask node localmkt [ set wheat-supply max list 0 (wheat-supply - temp)]


      ;;;; buy goods from income

      let g-demand-inc max list 0 (d-stock-goods - r-stock-goods-trans)

      let goodscost-inc   g-demand-inc * [goods-price] of node localmkt
      let dispincg        income - incpcost - incfood

      ifelse dispincg > goodscost-inc     ;; in this block everything is bought from income
      [ set incgoods    goodscost-inc
        set incsave    incsave - incgoods
        set r-stock-goods-inc g-demand-inc
      ]
      [ set incgoods    dispincg
        set incsave    0
        set r-stock-goods-inc incgoods / [goods-price] of node localmkt
      ]

        set goods-own-stock goods-own-stock + r-stock-goods-inc
        let tempg r-stock-goods-inc
        ask node localmkt [ set goods-supply max list 0 (goods-supply - temp)]
      ]

end




to agents-migrate [agents]    ;;; agents = agentset

  if any? agents with [(status? = "working" or status? = "unemployed")]
    [
      ask n-of 8 agents with [(status? = "working"  or status? = "unemployed")]
        [
          set migloc report-loc-for-mig miglist

          if migloc != nobody
            [

              ifelse migloc = localmkt
              [
                ;     set migrating? false
                ;     set working? false
                set status? "finding work"
                agents-find-work localmkt ]

              [

                set direction? report-mig-direction

                set status? "migrating"

                set income 0
                set color green

                set pointlist        report-path     localmkt migloc
                set distance-market report-distance localmkt migloc

                set next-waypoint first pointlist
                set last-waypoint last pointlist
                set distdest report-distance localmkt [who] of last-waypoint
                ]
            ]
        ]
    ]

end



to agents-find-work [location]    ;;; find working in location


  ifelse any? owners with [locator = location and hiring? = true]
  [
  let targetwork max-one-of owners with [locator = location and hiring? = true][wagerate]
  face targetwork
  move-to targetwork


    set status? "working"
    set migloc nobody
    set miglist report-miglist
    set mighistory lput localmkt mighistory
    set color blue
  ]

  [
    set status? "unemployed"
    set color white
    set income 0
    set cur-productivity 0

 ;   move-to houseno
    update-location
    set miglist report-miglist
  ]

end




to agents-travel [agents]

  ask agents with [status? = "migrating"]
  [
     if distance-market < migration-speed
      [ update-location

        set localmkt [who] of last-waypoint
        agents-find-work localmkt
        stop
      ]



   if next-waypoint = nobody
    [
      set prev-waypoint first pointlist
      set pointlist but-first pointlist
      set next-waypoint first pointlist
      set last-waypoint last pointlist

      face next-waypoint
      set distance-to-go distance next-waypoint
    ]


    if next-waypoint != nobody
    [

      ifelse distance next-waypoint < migration-speed



      [ move-to next-waypoint ]
      [ fd migration-speed ]

      set distance-gone distance-gone + migration-speed
      set distance-market distance last pointlist

      if distance-gone >= distance-to-go

        [
          set distance-gone 0
          set distance-to-go 0
          set next-waypoint nobody
          stop
        ]
    ]
  ]

end



to update-nodes

  ask nodes
  [
     set labor count workers with [localmkt = [locator] of myself and (status? = "working" or status? = "fixed")]      ;; since now we have a base population we dont need ifelse conditions
  ]



    ask nodes with [market? = true] [

    if node-size-by? = "population"
    [
      let curpop count workers with [loc = [loc] of myself ]
      set size 0.1 + 5 * sqrt (curpop / (total-workers / count nodes with [market? = true]))
    ]

    if node-size-by? = "real income"
    [
      let meaninc mean [avg-real-income] of nodes with [market? = true]
      set size 0.1 + 10 * sqrt (avg-real-income / meaninc)
    ]

    ]



end


to earthquake-shock

ask owners
 [
 let templine one-of faultlines
 let shock-prob report-outputloss-prob templine
  set cur-output floor(cur-output * shock-prob) ]


ask workers
 [
  let templine one-of faultlines
  let shock-prob report-humanloss-prob templine
  if random-float 1 < shock-prob
  [ die]
]




end




;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;                           ;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;        REPORTERS          ;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;                           ;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;


to-report report-miglist   ;;; a = items to delete

  report sentence villagelist citylist



end


to-report report-price-vector [good?]   ;; where a is the list of markets, good? = wheat or goods

    let x ""

  let pricevector []
  if good? = "wheat" [foreach sellmkts [ ?1 -> set pricevector lput ([wheat-price] of node ?1 - ((report-distance localmkt ?1) / maxnetworkdist)) pricevector ]]
  if good? = "goods" [foreach sellmkts [ ?1 -> set pricevector lput ([goods-price] of node ?1 - ((report-distance localmkt ?1) / maxnetworkdist)) pricevector ]]

  report pricevector
end


to-report report-quant-vector [good?]   ;; good? = wheat or goods, prop = proportion sold
    let x ""

    if good? = "wheat" [set x wheat-sell-stock]
    if good? = "goods" [set x goods-sell-stock]

    set sellmktquant (map [ [?1 ?2] -> ifelse-value (?1 > sellprice) [min list (?2 + 2) (x)][max list (?2 - 1) 0] ] sellmktprice sellmktquant)

    report sellmktquant
end

to-report is-graph-connected?
    ask nodes [ set connected? false ]
    ask one-of nodes [ set-connected ]
    report (not any? (nodes with [not connected?]))
end

to set-connected
    set connected? true
    ask (edge-neighbors with [not connected?]) [
        set-connected
    ]
end


to update-location
  ifelse loctype? = "village" or loctype? = "city"
    [ set current-location loctype?
      set localmkt report-market loctype? loc
    ]
      [ set current-location ""
        set localmkt ""]
end


to-report report-market [location number]
  let temp ""
  if location = "village" [set temp [who] of nodes with [loctype? = "village" and loc = number and market? = true]]
  if location = "city"    [set temp [who] of nodes with [loctype? = "city"    and loc = number and market? = true]]
  report item 0 temp
end

to-report report-norm-dist-list [a]  ;;; calculates distances and normalizes them over maximum distance
  let distancelist []
  let tempnode localmkt


  foreach a [ ?1 ->

   set distancelist lput report-distance (tempnode) (?1) distancelist       ;; here we define a distance list for all the markets
  ]

  let totitems length distancelist
  let totsum   sum    distancelist
  let x 0
  let yy []
  let zz []


  set x 0
  while [x <= (totitems - 1)]
  [
    set zz lput (item x distancelist / maxnetworkdist) zz
    set x x + 1
  ]

  report zz
end

to-report report-distance [a b]    ;; report distance starting node and ending node

  ifelse a = b
   [ report 0 ]
   [
     let temppath report-path a b
     let items length temppath

     let totdis 0

     while [items >= 2]
     [
       let start  [who] of item 0 temppath
       let finish [who] of item 1 temppath

       set totdis totdis + [total-length] of edge start finish
       set temppath but-first temppath
       set items length temppath
     ]

     report totdis
   ]
end


to-report report-logistic [a b c x]    ;;; where the logistic is of the form p(x) = 1 + 1 / a + b e^(-cx). where a b c and calibration parameters and x is the input variable for which the probability is determined.
  report 1 / (a + (b * (e ^ (c * x))))    ;;; a is usually set to 1. 1 - p(x) reverses the logistic function.
end


to-report report-max-netdist [symlist]    ;;; symlist is a row or column of a symmetric matrix

  let alldistlist []

  foreach symlist
  [ ?1 -> let temp ?1
    foreach symlist [ ??1 -> set alldistlist lput (report-distance temp ??1) alldistlist ] ]

  report max alldistlist
end



to-report report-nearest-market [somelist]   ;;; for a given set of list, give the nearest market

  let templist report-norm-dist-list somelist
  let tempos position min templist templist

  report item tempos somelist
end


to-report report-avg-jobs
  let temp []
  set temp map [ ?1 -> length ?1 ] [mighistory] of workers
  report mean temp

end

to-report report-pctile [pctile varlist]       ;; note that this reporter uses the nearest rank method of calculating percentiles. [pctile] is given in the [0,100] range.
  let templist sort varlist
  let rank floor ((pctile / 100) * (length templist ) + 0.5)


  report item (rank - 1) templist
end


to-report report-pctile-count [pct varlist]

  let templist sort varlist
  let totlength length templist

  let rank   floor ((pct   / 100) * (totlength) + 0.5)
  let cutoff item (rank - 1) templist

  report count workers with [(income <= cutoff) and (status? = "working" or status? = "fixed")]
end


to-report report-pctile-per [startpct endpct varlist]    ;; gives percentage share of pctile in the range [start,end] of the total value.

  let templist sort varlist
  let totlength length templist
  let sumall sum templist

  let startrank floor ((startpct / 100) * (totlength) + 0.5)
  let endrank   floor ((endpct   / 100) * (totlength) + 0.5)

  let smalllist1 sum sublist templist 0 startrank
  let smalllist2 sum sublist templist 0 endrank

  report (smalllist2 - smalllist1) / sumall

end

to-report report-pctile-rank [pctile varlist]
    let templist sort varlist
  let rank floor ((pctile / 100) * (length templist ) + 0.5)

  report rank

end


to-report report-gini [varlist]    ;;; adapted from netlogo model "Wealth Distribution". A higher value indicates higher inequality.

  let sortedlist sort varlist
  let totallist  max list 0.0001 sum sortedlist
  let countlist  length varlist

  let x 0
  let index 0
  let gini 0


  repeat countlist [
    set x (x + item index sortedlist)
    set index (index + 1)
    set gini gini + (index / countlist) - (x / totallist)
  ]

  report (gini / countlist) / 0.5

end




to-report report-GDP   ;; GDP is the total worth of the local econonmy which is captured by the total money savings of the owners.

  report sum[income] of owners

end

to-report report-delta-list [listname var len]   ;; var = variable to be measured, len = length of list

  let temp1 listname
  set temp1 lput var temp1

  let maxlen length temp1
  let pos2 maxlen - 1
  let pos1 pos2 - len



  let temp2 sublist temp1 pos1 pos2

  report temp2



end

to-report report-dist0
  let temp []
 set temp map [ ?1 -> (report-distance locator ?1) / maxnetworkdist ] [who] of nodes with [cluster = 1]

  report min temp
end

to-report report-distance-markets [dist]
  let listall sort sentence villagelist citylist
  let templist []

  foreach listall
  [ ?1 ->
   if report-distance localmkt ?1 <= dist [set templist lput ?1 templist]

  ]



  report templist

end




to-report report-prob-dist-list [a]  ;;; calculates distances and then coverts them to probabilites of choosing a city for migration

;; a = "city" or "village"
;; loc = starting node


  let templist []
  let problist  []
  let tempnode nobody

  set templist report-norm-dist-list a
    set tempnode loc


    let totitems length templist
    let x 0
    let yy []
    let zz []

    while [x <= (totitems - 1)]
    [ set problist lput (1 - report-logistic 1 100 -12 (item x templist)) problist
      set x x + 1
    ]


    set x 0
    while [x <= (totitems - 1)]
    [
      ifelse x = 0
      [ set zz lput (item x problist) zz]
      [ set zz lput (item (x - 1) zz + (item x problist)) zz]    ;;; cumulative probability

      set x x + 1
    ]

  set x 0
  let maxprob max zz

  while [x <= (totitems - 1)]
  [
    set yy lput (item x zz / maxprob) yy
    set x x + 1
  ]


;  report yy


  report problist
end


to-report report-mig-prob-list [a]  ;;; joint probability distribution

;; a = "city" or "village"

  let xlist []
  let ylist []



  let tempproblist []


;;; calculate probability for each location

  set xlist report-prob-income-diff a
  set ylist report-prob-dist-list   a





  set tempproblist (map [ [?1 ?2] -> ?1 * ?2 ] xlist ylist )   ;; templist = probability for selecting each location


;; generate cumulative probability

  let zz []
  let x 0

  let totitems length tempproblist

  while [x <= (totitems - 1)]
  [
    ifelse x = 0
     [ set zz lput ((item x tempproblist)) zz]
     [ set zz lput (((item (x - 1) zz) + (item x tempproblist))) zz]    ;;; cumulative probability

    set x x + 1
  ]



 report report-norm-list zz   ;; report normalized [scaled between 0 and 1] cumulative probability list is the probability sum exceeds 1

end

to-report report-loc-for-mig [a]  ;;; return which city to migrate to


  set migproblist report-mig-prob-list a

  let trials trials?
  let trialcounter 1
  let triallist []

  while [trialcounter <= trials]
  [
    let x 0
    let items length migproblist
    let xitem item x migproblist
    let randomness random-float 1.0


    ifelse randomness <= max migproblist
    [
      while [randomness >= xitem]
      [
        set x x + 1
        set xitem item x migproblist
      ]
    ]
    [ set x nobody
    ]

    set triallist lput x triallist
    set trialcounter trialcounter + 1
  ]

  ;report triallist

  let tempitem (first modes triallist)

  ifelse tempitem != nobody
  [ report item tempitem a]
  [ report nobody]

end


to-report report-mig-direction

  let x 0
  let y 0

   if member? localmkt    citylist = true [set x "c"]
   if member? localmkt villagelist = true [set x "v"]

   if member? migloc      citylist = true [set y "c"]
   if member? migloc   villagelist = true [set y "v"]

   report word x y



end


to-report report-norm-list [a]    ;; report the original list unless there are more than 1 location that have a probability of 1. normalize in that case.

 ; let lastitem last a

  ifelse max a > 1          ;; if the max of the cumulative probability list is more than 1 then, report the normalized list otherwise report the list as it is.
  [
    let x 0
    let items length a
    let total sum a
    let zz []

      while [x <= (items - 1)]
      [
        ifelse x = 0
        [ set zz lput (item x a / total) zz ]
        [ set zz lput ((item x a / total) + (item (x - 1) zz)) zz  ]  ;;; cumulative list

        set x x + 1
      ]

    report zz

  ]

  [ report a ]


end

to-report report-mode-count [x a]   ;;; x = mode value ; a = the list
  report reduce
    [ [?1 ?2] -> ifelse-value (?2 = x) [?1 + 1] [?1] ] (fput 0 a)
end

to-report report-prob-income-diff [a]   ;; a = list; check income diff from own income
  let probincomelist []
  foreach a [ ?1 ->
    let x 0
    let y 0
    ifelse [localjobs] of node ?1 > 0
      [ set x [exp-real-income] of node ?1 ]
      [ set x 0 ]
    set y [exp-real-income] of node localmkt
    set probincomelist lput report-logistic 1 1000 -3.5 (x / y)  probincomelist
  ]
  report probincomelist
end

to-report report-outputloss-prob [ #link ]
  let temp-dist distance-to-link #link / maxlinkdist
  let shock-prob 1 - (report-logistic alpha11 alpha12 (-1 * beta1) temp-dist)
  report shock-prob
end


to-report report-humanloss-prob [ #link ]
  let temp-dist distance-to-link #link / maxlinkdist
  let shock-prob 1 - (report-logistic alpha21 alpha22 (-1 * beta2) temp-dist)
  report shock-prob
end




; shortest distance to a straight line reporter -- by Jim Lyons -- March 2011

to-report distance-to-link [ #link ]  ; by turtle -- closest distance to given link
  ; determine angles from end points to me
  let $me self  ; remember me
  let $angle1 abs [subtract-headings link-heading [towards $me] of end1] of #link
  let $angle2 abs [subtract-headings (180 + link-heading) [towards $me] of end2] of #link
  ; if both angles are less than 90 report perpendicular distance from link
  ; else report distance to nearest end
  report ifelse-value ($angle1 < 90 and $angle2 < 90)
    [(distance [end1] of #link) * sin $angle1]  ; could use either end
    [min [distance $me] of [both-ends] of #link]
end


to-report report-max-linkdist
let temp []
let templink one-of faultlines

ask nodes [set temp lput distance-to-link templink temp]
report max temp

end





;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;              path finding procedures                 ;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;    this part taken from Shortest path v4 model       ;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;   Thanks to Nick Bennett of Grass Roots Consulting   ;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;               for sharing this code                  ;;;;;;;;;;;;;;;;;;;;
;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;

to-report report-path [a b]
  report [pathlist a b] of node a
end

to-report pathlist [a b]
  let use-hops-criterion? false
  let startpoint node a
  let endpoint   node b
  let path ([shortest-path-to endpoint use-hops-criterion?] of startpoint)
  set path fput self path
  report path
end


to-report shortest-path-to [destination hops?]    ;;; this procedure generates the shortest path. distination is the note to reach and hops? is a true false statement.
  let shortest-found-list (list self)
  set best-distance 0
  set best-predecessor self
  ask other nodes [
    set best-distance inf-distance
    set best-predecessor nobody
  ]
  ask adjacency-set [
    set best-distance ifelse-value (hops?) [1] [distance myself]
    set best-predecessor myself
  ]
  loop [
    let node-to-add min-one-of (nodes with [not member? self shortest-found-list]) [best-distance]
    ifelse (node-to-add = destination) [
      report (reverse ([path-originating-from myself] of node-to-add))
    ] [
    let distance-to-node ([best-distance] of node-to-add)
    set shortest-found-list (fput node-to-add shortest-found-list)
    ask ([next-neighbors shortest-found-list] of node-to-add) [
      let test-distance (distance-to-node + ifelse-value (hops?) [1] [distance node-to-add])
      if (test-distance < best-distance) [
        set best-distance test-distance
        set best-predecessor node-to-add
      ]
    ]
    ]
  ]
end

to-report path-originating-from [origin]
  report ifelse-value (self = origin)
    [[]] [fput self [path-originating-from origin] of best-predecessor]
end

to-report next-neighbors [tabu]
  report (adjacency-set with [not member? self tabu])
end
@#$#@#$#@
GRAPHICS-WINDOW
15
10
566
382
-1
-1
3.0
1
10
1
1
1
0
0
0
1
-90
90
-60
60
0
0
1
ticks
30.0

BUTTON
165
410
280
465
Setup
setup\n
NIL
1
T
OBSERVER
NIL
S
NIL
NIL
1

BUTTON
285
410
400
465
Go
go\nif ticks = 400 [stop]\n\n\n\nif ticks = 1200 [stop]
T
1
T
OBSERVER
NIL
G
NIL
NIL
1

SLIDER
575
75
715
108
average-output
average-output
1
100
58.0
1
1
NIL
HORIZONTAL

BUTTON
405
410
520
465
Go once
go
NIL
1
T
OBSERVER
NIL
O
NIL
NIL
1

TEXTBOX
745
20
845
46
Key parameters
12
0.0
1

PLOT
865
215
1115
370
Real Incomes
Ticks
$$
0.0
10.0
0.0
1.0
true
true
"" ""
PENS
"vill" 1.0 0 -13840069 true "" "if enable-graphs-set1?\n[\nplot mean[avg-real-income] of nodes with [market? = true and current-location = \"village\"]\n]"
"city" 1.0 0 -2674135 true "" "if enable-graphs-set1?\n[\nplot mean[avg-real-income] of nodes with [market? = true and current-location = \"city\"]\n]"

PLOT
1120
55
1370
210
Food price
Ticks
$$
0.0
10.0
0.0
2.0
true
true
"" ""
PENS
"vill" 1.0 0 -2674135 true "" "if enable-graphs-set1?\n[plot mean [wheat-price] of nodes with [current-location = \"village\"]]"
"city" 1.0 0 -13840069 true "" "if enable-graphs-set1?\n[plot mean [wheat-price] of nodes with [current-location = \"city\"]]"

SLIDER
720
40
855
73
wage-per-unit
wage-per-unit
0
1
0.25
0.01
1
NIL
HORIZONTAL

BUTTON
735
355
860
410
CLEAR plots
clear-all-plots\n
NIL
1
T
OBSERVER
NIL
C
NIL
NIL
1

SLIDER
720
180
855
213
buffer-stock
buffer-stock
1
30
10.0
1
1
NIL
HORIZONTAL

SLIDER
575
110
715
143
production-capacity
production-capacity
0
10
7.0
1
1
NIL
HORIZONTAL

SLIDER
720
240
855
273
migration-speed
migration-speed
1
7
5.0
1
1
NIL
HORIZONTAL

PLOT
865
55
1115
210
Population
Ticks
Proportion
0.0
1.0
0.0
0.5
true
true
"" ""
PENS
"Vill" 1.0 0 -13840069 true "" "plot count workers with [current-location = \"village\"]"
"City" 1.0 0 -2674135 true "" "plot count workers with [current-location = \"city\"]"
"Mig" 1.0 0 -13791810 true "" "plot count workers with [status? = \"migrating\"]"

SLIDER
575
40
715
73
total-workers
total-workers
0
2000
1000.0
100
1
NIL
HORIZONTAL

SLIDER
720
145
855
178
min-consumption
min-consumption
0.4
1.6
1.0
0.1
1
NIL
HORIZONTAL

PLOT
1375
215
1625
370
Workers - Food financing
NIL
Proportion
0.0
10.0
0.0
1.0
true
true
"" "if enable-graphs-set2? and ticks > 10\n[\nset-plot-x-range (ticks - 1000) ticks\nlet total 0\nlet avg-cost mean[incfood + savetransfer + (r-stock-wheat-sub * stable-wheat-price)] of workers\n\nset-current-plot-pen \"income\"\nplot-pen-up plotxy ticks total\nset total total + (mean[incfood] of workers / avg-cost)\nplot-pen-down plotxy ticks total\n\nset-current-plot-pen \"savings\"\nplot-pen-up plotxy ticks total\nset total total + (mean[savetransfer] of workers / avg-cost)\nplot-pen-down plotxy ticks total\n\n]"
PENS
"income" 1.0 0 -13840069 true "" ""
"savings" 1.0 0 -1184463 true "" ""
"own stock" 1.0 0 -7500403 false "" ""

PLOT
1375
375
1625
530
Workers - Money savings
NIL
$$
0.0
10.0
0.0
500.0
true
true
"" "if enable-graphs-set2?\n[\nset-plot-x-range (ticks - 1000) ticks\nlet total 0\n;let wealth mean[savings + p-assets] of workers\n\nset-current-plot-pen \"savings\"\nplot-pen-up plotxy ticks total\nset total total + (mean[savings] of workers)\nplot-pen-down plotxy ticks total\n]"
PENS
"savings" 1.0 0 -13840069 true "" ""

BUTTON
575
390
710
470
Import
ca\n\nimport-world \"ABM_geosimultion_benchmark.csv\"\nrandom-seed new-seed
NIL
1
T
OBSERVER
NIL
NIL
NIL
NIL
1

TEXTBOX
600
20
700
38
Initial conditions
12
0.0
1

PLOT
1375
55
1625
210
Workers - Income allocation
NIL
Proportion
0.0
10.0
0.0
1.0
true
true
"" "if enable-graphs-set2? and ticks > 10\n[\n;plot-pen-reset\nset-plot-x-range (ticks - 1000) ticks\nlet total 0\nlet avg-income mean[income] of workers with [status? = \"working\"]\n\nset-current-plot-pen \"food\"\nplot-pen-up plotxy ticks total\nset total total + (mean[incfood] of workers with [status? = \"working\"] / avg-income)\nplot-pen-down plotxy ticks total\n\nset-current-plot-pen \"good\"\nplot-pen-up plotxy ticks total\nset total total + (mean[incgoods] of workers with [status? = \"working\"] / avg-income)\nplot-pen-down plotxy ticks total\n\nset-current-plot-pen \"savings\"\nplot-pen-up plotxy ticks total\nset total total + (mean[incsave] of workers with [status? = \"working\"] / avg-income)\nplot-pen-down plotxy ticks total\n]"
PENS
"food" 1.0 0 -13840069 true "" ""
"savings" 1.0 0 -955883 true "" ""
"good" 1.0 0 -7500403 true "" ""

SWITCH
1035
15
1205
48
enable-graphs-set1?
enable-graphs-set1?
0
1
-1000

SWITCH
1405
15
1575
48
enable-graphs-set2?
enable-graphs-set2?
0
1
-1000

SLIDER
720
110
855
143
MPC-Good
MPC-Good
0
1
0.05
0.05
1
NIL
HORIZONTAL

PLOT
1120
215
1370
370
Inequality Indices (Gini)
NIL
NIL
0.0
10.0
0.0
0.5
true
true
"" ""
PENS
"income" 1.0 0 -955883 true "" "if ticks > 10 [plot report-gini [income] of workers]"
"cons" 1.0 0 -10899396 true "" "if ticks > 10 [plot report-gini [wheat-consumption] of workers]"
"stocks" 1.0 0 -13345367 false "" ";plot report-gini [wheat-own-stock] of workers"
"wealth" 1.0 0 -8630108 false "" ";plot report-gini [money] of workers"

PLOT
865
375
1115
530
Income - Pctiles
NIL
$$
0.0
10.0
0.0
1.0
true
true
"" ""
PENS
"100" 1.0 0 -16777216 true "" "plot report-pctile 100 [income] of workers with [status? = \"working\"] / 4"
"80" 1.0 0 -7500403 true "" "plot report-pctile 80 [income] of workers with [status? = \"working\"] / 4"
"60" 1.0 0 -2674135 true "" "plot report-pctile 60 [income] of workers with [status? = \"working\"] / 4"
"40" 1.0 0 -955883 true "" "plot report-pctile 40 [income] of workers with [status? = \"working\"] / 4"
"20" 1.0 0 -6459832 true "" "plot report-pctile 20 [income] of workers with [status? = \"working\"] / 4"

PLOT
1120
375
1370
530
Consumption - Pctiles
NIL
kcal
0.0
10.0
0.0
2000.0
true
true
"" ""
PENS
"100" 1.0 0 -11221820 true "" "plot report-pctile 100 [wheat-consumption] of workers with [status? = \"working\"] * 1700 / 7"
"80" 1.0 0 -13791810 true "" "plot report-pctile 80 [wheat-consumption] of workers with [status? = \"working\"] * 1700  / 7"
"60" 1.0 0 -13345367 true "" "plot report-pctile 60 [wheat-consumption] of workers with [status? = \"working\"] * 1700 / 7"
"40" 1.0 0 -8630108 true "" "plot report-pctile 40 [wheat-consumption] of workers with [status? = \"working\"] * 1700 / 7"
"20" 1.0 0 -5825686 true "" "plot report-pctile 20 [wheat-consumption] of workers with [status? = \"working\"] * 1700 / 7"
"min" 1.0 0 -16777216 true "" "plot min-consumption * 1700"

SLIDER
720
75
855
108
MPC-Food
MPC-Food
0
1
0.9
0.05
1
NIL
HORIZONTAL

TEXTBOX
740
220
845
246
Other parameters
12
0.0
1

SLIDER
720
275
855
308
trials?
trials?
1
5
3.0
1
1
NIL
HORIZONTAL

CHOOSER
15
410
153
455
node-size-by?
node-size-by?
"real income" "population"
1

BUTTON
735
415
860
470
Earthquake shock
earthquake-shock
NIL
1
T
OBSERVER
NIL
NIL
NIL
NIL
1

SLIDER
720
310
855
343
price-smoothing
price-smoothing
0
1
0.25
0.05
1
NIL
HORIZONTAL

BUTTON
575
265
710
345
Benchmark param
set total-workers 1000\nset average-output 58\nset production-capacity 7\nset wage-per-unit 0.25\nset MPC-Food 0.9\nset MPC-Good 0.05\nset min-consumption 1\nset buffer-stock 10\nset migration-speed 5\nset trials? 3\nset price-smoothing 0.25
NIL
1
T
OBSERVER
NIL
NIL
NIL
NIL
1

TEXTBOX
580
220
715
260
Use this button to load the benchmark parameter values and then click Setup
11
0.0
1

TEXTBOX
575
360
720
390
Use this button to import an existing stable simulation run
11
0.0
1

@#$#@#$#@
## MODEL DESCRIPTION

Simulation Hub for Economic Landscapes (SHELscape)

Public release version for geo-simulation experiment: Dec 2016

## HOW IT WORKS

Six modules interact to make up a complete economy:

Production
Wages
Buy
Consume
Sell
Migrate

## HOW TO USE IT

To load the benchmark parameters used in the paper press the "benchmark param" button and then press "Setup".

If you want to try your own parameter combinations, then set the sliders before pressing setup. WARNING: For certain parameter combinations, the model might show high spikes or can crash. For example, if the number of workers is set too low relative to output levels.

One the model is setup with parameters, press the "Go" button. Some procedures initialize after afew ticks, e.g. Migration, to avoid high spikes due to initial conditions.

To test for the earthquake, press the "Earthquake shock" button. It is advised to let the model stabilize if starting from scratch before testing for an earthquake shock. The model takes about 400 ticks to stabilize one initialized.

Stable pre-shock simulation outputs can be loaded using the "Import button".

If the model slows down considerably, then clear plots using "CLEAR plots" button.

For faster runs, uncheck the "view updates" button in the interface controls and switch-off the "enable-graph-set1?" and "enable-graph-set2?" buttons.


## CREDITS AND REFERENCES

For a complete model description see:

Naqvi, A. and Rehm, M. (2014). A Multi-agent model of a low-income economy: Simulating the Distributional Impact of Natural Disasters. Journal of Economic Interaction and Coordination (JEIC), 9, 275-309. doi:10.1016/j.jdeveco.2008.02.005
@#$#@#$#@
default
true
0
Polygon -7500403 true true 150 5 40 250 150 205 260 250

airplane
true
0
Polygon -7500403 true true 150 0 135 15 120 60 120 105 15 165 15 195 120 180 135 240 105 270 120 285 150 270 180 285 210 270 165 240 180 180 285 195 285 165 180 105 180 60 165 15

arrow
true
0
Polygon -7500403 true true 150 0 0 150 105 150 105 293 195 293 195 150 300 150

box
false
0
Polygon -7500403 true true 150 285 285 225 285 75 150 135
Polygon -7500403 true true 150 135 15 75 150 15 285 75
Polygon -7500403 true true 15 75 15 225 150 285 150 135
Line -16777216 false 150 285 150 135
Line -16777216 false 150 135 15 75
Line -16777216 false 150 135 285 75

bug
true
0
Circle -7500403 true true 96 182 108
Circle -7500403 true true 110 127 80
Circle -7500403 true true 110 75 80
Line -7500403 true 150 100 80 30
Line -7500403 true 150 100 220 30

building store
false
0
Rectangle -7500403 true true 30 45 45 240
Rectangle -16777216 false false 30 45 45 165
Rectangle -7500403 true true 15 165 285 255
Rectangle -16777216 true false 120 195 180 255
Line -7500403 true 150 195 150 255
Rectangle -16777216 true false 30 180 105 240
Rectangle -16777216 true false 195 180 270 240
Line -16777216 false 0 165 300 165
Polygon -7500403 true true 0 165 45 135 60 90 240 90 255 135 300 165
Rectangle -7500403 true true 0 0 75 45
Rectangle -16777216 false false 0 0 75 45

butterfly
true
0
Polygon -7500403 true true 150 165 209 199 225 225 225 255 195 270 165 255 150 240
Polygon -7500403 true true 150 165 89 198 75 225 75 255 105 270 135 255 150 240
Polygon -7500403 true true 139 148 100 105 55 90 25 90 10 105 10 135 25 180 40 195 85 194 139 163
Polygon -7500403 true true 162 150 200 105 245 90 275 90 290 105 290 135 275 180 260 195 215 195 162 165
Polygon -16777216 true false 150 255 135 225 120 150 135 120 150 105 165 120 180 150 165 225
Circle -16777216 true false 135 90 30
Line -16777216 false 150 105 195 60
Line -16777216 false 150 105 105 60

car
false
0
Polygon -7500403 true true 300 180 279 164 261 144 240 135 226 132 213 106 203 84 185 63 159 50 135 50 75 60 0 150 0 165 0 225 300 225 300 180
Circle -16777216 true false 180 180 90
Circle -16777216 true false 30 180 90
Polygon -16777216 true false 162 80 132 78 134 135 209 135 194 105 189 96 180 89
Circle -7500403 true true 47 195 58
Circle -7500403 true true 195 195 58

circle
false
0
Circle -7500403 true true 0 0 300

circle 2
false
0
Circle -7500403 true true 0 0 300
Circle -16777216 true false 30 30 240

cow
false
0
Polygon -7500403 true true 200 193 197 249 179 249 177 196 166 187 140 189 93 191 78 179 72 211 49 209 48 181 37 149 25 120 25 89 45 72 103 84 179 75 198 76 252 64 272 81 293 103 285 121 255 121 242 118 224 167
Polygon -7500403 true true 73 210 86 251 62 249 48 208
Polygon -7500403 true true 25 114 16 195 9 204 23 213 25 200 39 123

cylinder
false
0
Circle -7500403 true true 0 0 300

dot
false
0
Circle -7500403 true true 90 90 120

face happy
false
0
Circle -7500403 true true 8 8 285
Circle -16777216 true false 60 75 60
Circle -16777216 true false 180 75 60
Polygon -16777216 true false 150 255 90 239 62 213 47 191 67 179 90 203 109 218 150 225 192 218 210 203 227 181 251 194 236 217 212 240

face neutral
false
0
Circle -7500403 true true 8 7 285
Circle -16777216 true false 60 75 60
Circle -16777216 true false 180 75 60
Rectangle -16777216 true false 60 195 240 225

face sad
false
0
Circle -7500403 true true 8 8 285
Circle -16777216 true false 60 75 60
Circle -16777216 true false 180 75 60
Polygon -16777216 true false 150 168 90 184 62 210 47 232 67 244 90 220 109 205 150 198 192 205 210 220 227 242 251 229 236 206 212 183

fish
false
0
Polygon -1 true false 44 131 21 87 15 86 0 120 15 150 0 180 13 214 20 212 45 166
Polygon -1 true false 135 195 119 235 95 218 76 210 46 204 60 165
Polygon -1 true false 75 45 83 77 71 103 86 114 166 78 135 60
Polygon -7500403 true true 30 136 151 77 226 81 280 119 292 146 292 160 287 170 270 195 195 210 151 212 30 166
Circle -16777216 true false 215 106 30

flag
false
0
Rectangle -7500403 true true 60 15 75 300
Polygon -7500403 true true 90 150 270 90 90 30
Line -7500403 true 75 135 90 135
Line -7500403 true 75 45 90 45

flower
false
0
Polygon -10899396 true false 135 120 165 165 180 210 180 240 150 300 165 300 195 240 195 195 165 135
Circle -7500403 true true 85 132 38
Circle -7500403 true true 130 147 38
Circle -7500403 true true 192 85 38
Circle -7500403 true true 85 40 38
Circle -7500403 true true 177 40 38
Circle -7500403 true true 177 132 38
Circle -7500403 true true 70 85 38
Circle -7500403 true true 130 25 38
Circle -7500403 true true 96 51 108
Circle -16777216 true false 113 68 74
Polygon -10899396 true false 189 233 219 188 249 173 279 188 234 218
Polygon -10899396 true false 180 255 150 210 105 210 75 240 135 240

hexagonal prism
false
0
Rectangle -7500403 true true 90 90 210 270
Polygon -1 true false 210 270 255 240 255 60 210 90
Polygon -13345367 true false 90 90 45 60 45 240 90 270
Polygon -11221820 true false 45 60 90 30 210 30 255 60 210 90 90 90

house
false
0
Rectangle -7500403 true true 45 120 255 285
Rectangle -16777216 true false 120 210 180 285
Polygon -7500403 true true 15 120 150 15 285 120
Line -16777216 false 30 120 270 120

leaf
false
0
Polygon -7500403 true true 150 210 135 195 120 210 60 210 30 195 60 180 60 165 15 135 30 120 15 105 40 104 45 90 60 90 90 105 105 120 120 120 105 60 120 60 135 30 150 15 165 30 180 60 195 60 180 120 195 120 210 105 240 90 255 90 263 104 285 105 270 120 285 135 240 165 240 180 270 195 240 210 180 210 165 195
Polygon -7500403 true true 135 195 135 240 120 255 105 255 105 285 135 285 165 240 165 195

line
true
0
Line -7500403 true 150 0 150 300

line half
true
0
Line -7500403 true 150 0 150 150

pentagon
false
0
Polygon -7500403 true true 150 15 15 120 60 285 240 285 285 120

person
false
0
Circle -7500403 true true 110 5 80
Polygon -7500403 true true 105 90 120 195 90 285 105 300 135 300 150 225 165 300 195 300 210 285 180 195 195 90
Rectangle -7500403 true true 127 79 172 94
Polygon -7500403 true true 195 90 240 150 225 180 165 105
Polygon -7500403 true true 105 90 60 150 75 180 135 105

person business
false
0
Rectangle -1 true false 120 90 180 180
Polygon -13345367 true false 135 90 150 105 135 180 150 195 165 180 150 105 165 90
Polygon -7500403 true true 120 90 105 90 60 195 90 210 116 154 120 195 90 285 105 300 135 300 150 225 165 300 195 300 210 285 180 195 183 153 210 210 240 195 195 90 180 90 150 165
Circle -7500403 true true 110 5 80
Rectangle -7500403 true true 127 76 172 91
Line -16777216 false 172 90 161 94
Line -16777216 false 128 90 139 94
Polygon -13345367 true false 195 225 195 300 270 270 270 195
Rectangle -13791810 true false 180 225 195 300
Polygon -14835848 true false 180 226 195 226 270 196 255 196
Polygon -13345367 true false 209 202 209 216 244 202 243 188
Line -16777216 false 180 90 150 165
Line -16777216 false 120 90 150 165

person construction
false
0
Rectangle -7500403 true true 123 76 176 95
Polygon -1 true false 105 90 60 195 90 210 115 162 184 163 210 210 240 195 195 90
Polygon -13345367 true false 180 195 120 195 90 285 105 300 135 300 150 225 165 300 195 300 210 285
Circle -7500403 true true 110 5 80
Line -16777216 false 148 143 150 196
Rectangle -16777216 true false 116 186 182 198
Circle -1 true false 152 143 9
Circle -1 true false 152 166 9
Rectangle -16777216 true false 179 164 183 186
Polygon -955883 true false 180 90 195 90 195 165 195 195 150 195 150 120 180 90
Polygon -955883 true false 120 90 105 90 105 165 105 195 150 195 150 120 120 90
Rectangle -16777216 true false 135 114 150 120
Rectangle -16777216 true false 135 144 150 150
Rectangle -16777216 true false 135 174 150 180
Polygon -955883 true false 105 42 111 16 128 2 149 0 178 6 190 18 192 28 220 29 216 34 201 39 167 35
Polygon -6459832 true false 54 253 54 238 219 73 227 78
Polygon -16777216 true false 15 285 15 255 30 225 45 225 75 255 75 270 45 285

person farmer
false
0
Polygon -7500403 true true 105 90 120 195 90 285 105 300 135 300 150 225 165 300 195 300 210 285 180 195 195 90
Polygon -1 true false 60 195 90 210 114 154 120 195 180 195 187 157 210 210 240 195 195 90 165 90 150 105 150 150 135 90 105 90
Circle -7500403 true true 110 5 80
Rectangle -7500403 true true 127 79 172 94
Polygon -13345367 true false 120 90 120 180 120 195 90 285 105 300 135 300 150 225 165 300 195 300 210 285 180 195 180 90 172 89 165 135 135 135 127 90
Polygon -6459832 true false 116 4 113 21 71 33 71 40 109 48 117 34 144 27 180 26 188 36 224 23 222 14 178 16 167 0
Line -16777216 false 225 90 270 90
Line -16777216 false 225 15 225 90
Line -16777216 false 270 15 270 90
Line -16777216 false 247 15 247 90
Rectangle -6459832 true false 240 90 255 300

person service
false
0
Polygon -7500403 true true 180 195 120 195 90 285 105 300 135 300 150 225 165 300 195 300 210 285
Polygon -1 true false 120 90 105 90 60 195 90 210 120 150 120 195 180 195 180 150 210 210 240 195 195 90 180 90 165 105 150 165 135 105 120 90
Polygon -1 true false 123 90 149 141 177 90
Rectangle -7500403 true true 123 76 176 92
Circle -7500403 true true 110 5 80
Line -13345367 false 121 90 194 90
Line -16777216 false 148 143 150 196
Rectangle -16777216 true false 116 186 182 198
Circle -1 true false 152 143 9
Circle -1 true false 152 166 9
Rectangle -16777216 true false 179 164 183 186
Polygon -2674135 true false 180 90 195 90 183 160 180 195 150 195 150 135 180 90
Polygon -2674135 true false 120 90 105 90 114 161 120 195 150 195 150 135 120 90
Polygon -2674135 true false 155 91 128 77 128 101
Rectangle -16777216 true false 118 129 141 140
Polygon -2674135 true false 145 91 172 77 172 101

plant
false
0
Rectangle -7500403 true true 135 90 165 300
Polygon -7500403 true true 135 255 90 210 45 195 75 255 135 285
Polygon -7500403 true true 165 255 210 210 255 195 225 255 165 285
Polygon -7500403 true true 135 180 90 135 45 120 75 180 135 210
Polygon -7500403 true true 165 180 165 210 225 180 255 120 210 135
Polygon -7500403 true true 135 105 90 60 45 45 75 105 135 135
Polygon -7500403 true true 165 105 165 135 225 105 255 45 210 60
Polygon -7500403 true true 135 90 120 45 150 15 180 45 165 90

sheep
false
0
Rectangle -7500403 true true 151 225 180 285
Rectangle -7500403 true true 47 225 75 285
Rectangle -7500403 true true 15 75 210 225
Circle -7500403 true true 135 75 150
Circle -16777216 true false 165 76 116

square
false
0
Rectangle -7500403 true true 30 30 270 270

square 2
false
0
Rectangle -7500403 true true 30 30 270 270
Rectangle -16777216 true false 60 60 240 240

star
false
0
Polygon -7500403 true true 151 1 185 108 298 108 207 175 242 282 151 216 59 282 94 175 3 108 116 108

target
false
0
Circle -7500403 true true 0 0 300
Circle -16777216 true false 30 30 240
Circle -7500403 true true 60 60 180
Circle -16777216 true false 90 90 120
Circle -7500403 true true 120 120 60

tree
false
0
Circle -7500403 true true 118 3 94
Rectangle -6459832 true false 120 195 180 300
Circle -7500403 true true 65 21 108
Circle -7500403 true true 116 41 127
Circle -7500403 true true 45 90 120
Circle -7500403 true true 104 74 152

triangle
false
0
Polygon -7500403 true true 150 30 15 255 285 255

triangle 2
false
0
Polygon -7500403 true true 150 30 15 255 285 255
Polygon -16777216 true false 151 99 225 223 75 224

truck
false
0
Rectangle -7500403 true true 4 45 195 187
Polygon -7500403 true true 296 193 296 150 259 134 244 104 208 104 207 194
Rectangle -1 true false 195 60 195 105
Polygon -16777216 true false 238 112 252 141 219 141 218 112
Circle -16777216 true false 234 174 42
Rectangle -7500403 true true 181 185 214 194
Circle -16777216 true false 144 174 42
Circle -16777216 true false 24 174 42
Circle -7500403 false true 24 174 42
Circle -7500403 false true 144 174 42
Circle -7500403 false true 234 174 42

turtle
true
0
Polygon -10899396 true false 215 204 240 233 246 254 228 266 215 252 193 210
Polygon -10899396 true false 195 90 225 75 245 75 260 89 269 108 261 124 240 105 225 105 210 105
Polygon -10899396 true false 105 90 75 75 55 75 40 89 31 108 39 124 60 105 75 105 90 105
Polygon -10899396 true false 132 85 134 64 107 51 108 17 150 2 192 18 192 52 169 65 172 87
Polygon -10899396 true false 85 204 60 233 54 254 72 266 85 252 107 210
Polygon -7500403 true true 119 75 179 75 209 101 224 135 220 225 175 261 128 261 81 224 74 135 88 99

wheel
false
0
Circle -7500403 true true 3 3 294
Circle -16777216 true false 30 30 240
Line -7500403 true 150 285 150 15
Line -7500403 true 15 150 285 150
Circle -7500403 true true 120 120 60
Line -7500403 true 216 40 79 269
Line -7500403 true 40 84 269 221
Line -7500403 true 40 216 269 79
Line -7500403 true 84 40 221 269

x
false
0
Polygon -7500403 true true 270 75 225 30 30 225 75 270
Polygon -7500403 true true 30 75 75 30 270 225 225 270
@#$#@#$#@
NetLogo 6.0.1
@#$#@#$#@
@#$#@#$#@
@#$#@#$#@
<experiments>
  <experiment name="ABM Earthquake GIS - experiments" repetitions="4" runMetricsEveryStep="true">
    <setup>let temp shock-level
import-world  "ABM_earthquake_v04.csv"
random-seed new-seed
set shock-level temp
set stable-wheat-price mean[sellprice] of owners with [current-location = "village"]

set food-transfer? false
set cash-transfer? false


reset-ticks

files-setup

ask nodes with [market? = true]
[
  let templine one-of faultlines
  set dist0 distance-to-link templine
  ]</setup>
    <go>go


if ticks = 200 [
ask owners
 [
 let templine one-of faultlines

 let shock-prob report-outputloss-prob templine
; if random-float 1 &lt; shock-prob
;  [
  set cur-output floor(cur-output * (1 - shock-prob)) ]
; ]


ask workers
 [
  let templine one-of faultlines

  let shock-prob report-humanloss-prob templine
  if random-float 1 &lt; shock-prob
  [ die]
]
]</go>
    <timeLimit steps="1000"/>
    <metric>count workers</metric>
    <metric>count workers with [current-location = "village"]</metric>
    <metric>count workers with [current-location = "village" and status? = "working"]</metric>
    <metric>count workers with [current-location = "city"]</metric>
    <metric>count workers with [current-location = "city"    and status? = "working"]</metric>
    <metric>count workers with [status? = "migrating"]</metric>
    <metric>count workers with [status? = "migrating" and direction? = "vc"]</metric>
    <metric>count workers with [status? = "migrating" and direction? = "vv"]</metric>
    <metric>count workers with [status? = "migrating" and direction? = "cv"]</metric>
    <metric>count workers with [status? = "migrating" and direction? = "cc"]</metric>
    <metric>count workers with [starving? = true]</metric>
    <metric>count workers with [starving? = true and current-location = "village"]</metric>
    <metric>count workers with [starving? = true and current-location = "city"]</metric>
    <metric>count workers with [starving? = true and gtransfer? = true]</metric>
    <metric>count workers with [starving? = true and gtransfer? = false]</metric>
    <metric>count workers with [money &lt; poverty-level]</metric>
    <metric>count workers with [money &lt; poverty-level and current-location = "village"]</metric>
    <metric>count workers with [money &lt; poverty-level and current-location = "city"]</metric>
    <metric>count workers with [money &lt; poverty-level and gtransfer? = true]</metric>
    <metric>count workers with [money &lt; poverty-level and gtransfer? = false]</metric>
    <metric>mean[avg-real-income] of nodes with [current-location = "village"]</metric>
    <metric>mean[avg-real-income] of nodes with [current-location = "city"]</metric>
    <metric>mean[incfood] of workers with [status? = "working"]</metric>
    <metric>mean[incfood] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incfood] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incfood] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[incfood] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[incgoods] of workers with [status? = "working"]</metric>
    <metric>mean[incgoods] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incgoods] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incgoods] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[incgoods] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[incsave] of workers with [status? = "working"]</metric>
    <metric>mean[incsave] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incsave] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incsave] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[incsave] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[incpassets] of workers with [status? = "working"]</metric>
    <metric>mean[incpassets] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incpassets] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incpassets] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[incpassets] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[incsubsidy] of workers with [status? = "working"]</metric>
    <metric>mean[incsubsidy] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incsubsidy] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incsubsidy] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[incsubsidy] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working"]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[wheat-price] of nodes with [market? = true and current-location = "village"]</metric>
    <metric>mean[wheat-price] of nodes with [market? = true and current-location = "city"]</metric>
    <metric>mean[goods-price] of nodes with [market? = true and current-location = "village"]</metric>
    <metric>mean[goods-price] of nodes with [market? = true and current-location = "city"]</metric>
    <metric>mean[money] of workers with [status? = "working"]</metric>
    <metric>mean[money] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[money] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[money] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[money] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working"]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" ]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" and current-location = "village" ]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" and current-location = "city" ]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" ]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" and current-location = "village" ]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" and current-location = "city" ]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>report-gini [income] of workers with [status? = "working"]</metric>
    <metric>report-gini [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-gini [wheat-own-stock] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per  0 20  [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 20 40  [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 40 60  [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 60 80  [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 80 100 [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per  0 20  [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 20 40  [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 40 60  [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 60 80  [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 80 100 [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per  0 20  [wheat-own-stock] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 20 40  [wheat-own-stock] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 40 60  [wheat-own-stock] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 60 80  [wheat-own-stock] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 80 100 [wheat-own-stock] of workers with [status? = "working"]</metric>
    <metric>food-trans-counter</metric>
    <metric>cash-trans-counter</metric>
    <metric>report-pctile 20   [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile 40   [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile 60   [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile 80   [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile 100  [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile 20   [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile 40   [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile 60   [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile 80   [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile 100  [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>mean[cur-productivity / max-productivity] of workers with [status? = "working"]</metric>
    <metric>mean[cur-productivity / max-productivity] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[cur-productivity / max-productivity] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[propexport] of owners with [producegood? = "wheat"]</metric>
    <metric>mean[propexport] of owners with [producegood? = "goods"]</metric>
    <metric>mean[d-stock-wheat] of workers with [status? = "working"]</metric>
    <metric>mean[d-stock-wheat] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[d-stock-wheat] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[d-stock-wheat] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[d-stock-wheat] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[r-stock-wheat-trans] of workers with [status? = "working"]</metric>
    <metric>mean[r-stock-wheat-trans] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[r-stock-wheat-trans] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[r-stock-wheat-trans] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[r-stock-wheat-trans] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[r-stock-wheat-inc] of workers with [status? = "working"]</metric>
    <metric>mean[r-stock-wheat-inc] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[r-stock-wheat-inc] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[r-stock-wheat-inc] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[r-stock-wheat-inc] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[r-stock-wheat-sav] of workers with [status? = "working"]</metric>
    <metric>mean[r-stock-wheat-sav] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[r-stock-wheat-sav] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[r-stock-wheat-sav] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[r-stock-wheat-sav] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>mean[r-stock-wheat-sub] of workers with [status? = "working"]</metric>
    <metric>mean[r-stock-wheat-sub] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[r-stock-wheat-sub] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[r-stock-wheat-sub] of workers with [status? = "working" and gtransfer? = true]</metric>
    <metric>mean[r-stock-wheat-sub] of workers with [status? = "working" and gtransfer? = false]</metric>
    <metric>foodshortfall</metric>
    <metric>foodhorde</metric>
    <metric>mean[wheatpropgovt] of owners with [current-location = "village"]</metric>
    <metric>mean[income - wagebill] of owners with [current-location = "village"]</metric>
    <metric>mean[income] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[income] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>labutil</metric>
    <metric>caputil</metric>
    <metric>sum[cur-output] of owners</metric>
    <metric>sum[cur-output] of owners with [current-location = "village"]</metric>
    <metric>sum[cur-output] of owners with [current-location = "city"]</metric>
    <enumeratedValueSet variable="shock-level">
      <value value="0.7"/>
    </enumeratedValueSet>
  </experiment>
  <experiment name="ABM Earthquake GIS - experiments (small)" repetitions="20" runMetricsEveryStep="true">
    <setup>let temp shock-level
import-world  "ABM_earthquake_v04.csv"
random-seed new-seed
set shock-level temp
set stable-wheat-price mean[sellprice] of owners with [current-location = "village"]


reset-ticks

files-setup

ask nodes with [market? = true]
[
  let templine one-of faultlines
  set dist0 distance-to-link templine
  ]</setup>
    <go>go


if ticks = 200 [
ask owners
 [
 let templine one-of faultlines

 let shock-prob report-outputloss-prob templine
; if random-float 1 &lt; shock-prob
;  [
  set cur-output floor(cur-output * (1 - shock-prob)) ]
; ]


ask workers
 [
  let templine one-of faultlines

  let shock-prob report-humanloss-prob templine
  if random-float 1 &lt; shock-prob
  [ die]
]
]</go>
    <timeLimit steps="1200"/>
    <metric>count workers</metric>
    <metric>count workers with [current-location = "village"]</metric>
    <metric>count workers with [current-location = "village" and status? = "working"]</metric>
    <metric>count workers with [current-location = "city"]</metric>
    <metric>count workers with [current-location = "city"    and status? = "working"]</metric>
    <metric>count workers with [status? = "migrating"]</metric>
    <metric>count workers with [status? = "migrating" and direction? = "vc"]</metric>
    <metric>count workers with [status? = "migrating" and direction? = "vv"]</metric>
    <metric>count workers with [status? = "migrating" and direction? = "cv"]</metric>
    <metric>count workers with [status? = "migrating" and direction? = "cc"]</metric>
    <metric>count workers with [starving? = true]</metric>
    <metric>count workers with [starving? = true and current-location = "village"]</metric>
    <metric>count workers with [starving? = true and current-location = "city"]</metric>
    <metric>count workers with [money &lt; poverty-level]</metric>
    <metric>count workers with [money &lt; poverty-level and current-location = "village"]</metric>
    <metric>count workers with [money &lt; poverty-level and current-location = "city"]</metric>
    <metric>mean[avg-real-income] of nodes with [current-location = "village"]</metric>
    <metric>mean[avg-real-income] of nodes with [current-location = "city"]</metric>
    <metric>mean[incfood] of workers with [status? = "working"]</metric>
    <metric>mean[incfood] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incfood] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incgoods] of workers with [status? = "working"]</metric>
    <metric>mean[incgoods] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incgoods] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incsave] of workers with [status? = "working"]</metric>
    <metric>mean[incsave] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incsave] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incpassets] of workers with [status? = "working"]</metric>
    <metric>mean[incpassets] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incpassets] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incsubsidy] of workers with [status? = "working"]</metric>
    <metric>mean[incsubsidy] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incsubsidy] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working"]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[wheat-price] of nodes with [market? = true and current-location = "village"]</metric>
    <metric>mean[wheat-price] of nodes with [market? = true and current-location = "city"]</metric>
    <metric>mean[goods-price] of nodes with [market? = true and current-location = "village"]</metric>
    <metric>mean[goods-price] of nodes with [market? = true and current-location = "city"]</metric>
    <metric>mean[money] of workers with [status? = "working"]</metric>
    <metric>mean[money] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[money] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working"]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" ]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" and current-location = "village" ]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" and current-location = "city" ]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" ]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" and current-location = "village" ]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" and current-location = "city" ]</metric>
    <metric>report-gini [income] of workers with [status? = "working"]</metric>
    <metric>report-gini [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-gini [wheat-own-stock] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per  0 20  [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 20 40  [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 40 60  [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 60 80  [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 80 100 [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per  0 20  [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 20 40  [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 40 60  [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 60 80  [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile-per 80 100 [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile 20   [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile 40   [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile 60   [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile 80   [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile 100  [income] of workers with [status? = "working"]</metric>
    <metric>report-pctile 20   [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile 40   [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile 60   [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile 80   [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-pctile 100  [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>mean[cur-productivity / max-productivity] of workers with [status? = "working"]</metric>
    <metric>mean[cur-productivity / max-productivity] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[cur-productivity / max-productivity] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[propexport] of owners with [producegood? = "wheat"]</metric>
    <metric>mean[propexport] of owners with [producegood? = "goods"]</metric>
    <metric>mean[d-stock-wheat] of workers with [status? = "working"]</metric>
    <metric>mean[d-stock-wheat] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[d-stock-wheat] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[r-stock-wheat-trans] of workers with [status? = "working"]</metric>
    <metric>mean[r-stock-wheat-trans] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[r-stock-wheat-trans] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[r-stock-wheat-inc] of workers with [status? = "working"]</metric>
    <metric>mean[r-stock-wheat-inc] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[r-stock-wheat-inc] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[r-stock-wheat-sav] of workers with [status? = "working"]</metric>
    <metric>mean[r-stock-wheat-sav] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[r-stock-wheat-sav] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[r-stock-wheat-sub] of workers with [status? = "working"]</metric>
    <metric>mean[r-stock-wheat-sub] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[r-stock-wheat-sub] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[wheatpropgovt] of owners with [current-location = "village"]</metric>
    <metric>mean[income - wagebill] of owners with [current-location = "village"]</metric>
    <metric>labutil</metric>
    <metric>caputil</metric>
    <metric>sum[max-output] of owners</metric>
    <metric>sum[max-output] of owners with [current-location = "village"]</metric>
    <metric>sum[max-output] of owners with [current-location = "city"]</metric>
    <metric>sum[cur-output] of owners</metric>
    <metric>sum[cur-output] of owners with [current-location = "village"]</metric>
    <metric>sum[cur-output] of owners with [current-location = "city"]</metric>
    <enumeratedValueSet variable="shock-level">
      <value value="0.7"/>
    </enumeratedValueSet>
  </experiment>
  <experiment name="ABM Earthquake GIS - sensitivity" repetitions="10" runMetricsEveryStep="false">
    <setup>setup
;random-seed new-seed
set shock-level 0.7

reset-ticks

;files-setup

ask nodes with [market? = true]
[
  let templine one-of faultlines
  set dist0 distance-to-link templine
  ]</setup>
    <go>go


;if ticks = 500 [
;ask owners
; [
; let templine one-of faultlines
; let shock-prob1 report-outputloss-prob templine
; set cur-output floor(cur-output * (1 - shock-prob1))
; ]


;ask workers
; [
;  let templine one-of faultlines;

;  let shock-prob2 report-humanloss-prob templine
;  if random-float 1 &lt; shock-prob2
;  [ die]
;]
;]</go>
    <timeLimit steps="350"/>
    <metric>count workers</metric>
    <metric>count workers with [current-location = "village"]</metric>
    <metric>count workers with [current-location = "village" and status? = "working"]</metric>
    <metric>count workers with [current-location = "city"]</metric>
    <metric>count workers with [current-location = "city"    and status? = "working"]</metric>
    <metric>count workers with [status? = "migrating"]</metric>
    <metric>count workers with [starving? = true]</metric>
    <metric>count workers with [starving? = true and current-location = "village"]</metric>
    <metric>count workers with [starving? = true and current-location = "city"]</metric>
    <metric>mean[avg-real-income] of nodes with [current-location = "village"]</metric>
    <metric>mean[avg-real-income] of nodes with [current-location = "city"]</metric>
    <metric>mean[incfood] of workers with [status? = "working"]</metric>
    <metric>mean[incfood] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incfood] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incgoods] of workers with [status? = "working"]</metric>
    <metric>mean[incgoods] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incgoods] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incsave] of workers with [status? = "working"]</metric>
    <metric>mean[incsave] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incsave] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working"]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[wheat-price] of nodes with [market? = true and current-location = "village"]</metric>
    <metric>mean[wheat-price] of nodes with [market? = true and current-location = "city"]</metric>
    <metric>mean[goods-price] of nodes with [market? = true and current-location = "village"]</metric>
    <metric>mean[goods-price] of nodes with [market? = true and current-location = "city"]</metric>
    <metric>mean[money] of workers with [status? = "working"]</metric>
    <metric>mean[money] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[money] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working"]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" ]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" and current-location = "village" ]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" and current-location = "city" ]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" ]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" and current-location = "village" ]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" and current-location = "city" ]</metric>
    <metric>report-gini [income] of workers with [status? = "working"]</metric>
    <metric>report-gini [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-gini [wheat-own-stock] of workers with [status? = "working"]</metric>
    <enumeratedValueSet variable="wage-per-unit">
      <value value="0.9"/>
      <value value="1"/>
      <value value="1.2"/>
    </enumeratedValueSet>
    <enumeratedValueSet variable="MPC">
      <value value="0.7"/>
      <value value="0.8"/>
      <value value="0.9"/>
    </enumeratedValueSet>
    <enumeratedValueSet variable="buffer-stock">
      <value value="10"/>
      <value value="12"/>
      <value value="14"/>
    </enumeratedValueSet>
    <enumeratedValueSet variable="production-capacity">
      <value value="40"/>
      <value value="50"/>
      <value value="60"/>
    </enumeratedValueSet>
  </experiment>
  <experiment name="ABM Earthquake GIS - shock sensitivity" repetitions="10" runMetricsEveryStep="true">
    <setup>let temp1 beta1
let temp2 beta2

import-world  "ABM_geosimultion_benchmark.csv"
random-seed new-seed

set beta1 temp1
set beta2 temp2

ask nodes with [market? = true]
[
  let templine one-of faultlines
  set dist0 distance-to-link templine
  ]

 reset-ticks</setup>
    <go>go

if ticks = 200 [earthquake-shock]</go>
    <timeLimit steps="1200"/>
    <metric>count workers</metric>
    <metric>count workers with [current-location = "village"]</metric>
    <metric>count workers with [current-location = "village" and status? = "working"]</metric>
    <metric>count workers with [current-location = "city"]</metric>
    <metric>count workers with [current-location = "city"    and status? = "working"]</metric>
    <metric>count workers with [status? = "migrating"]</metric>
    <metric>count workers with [starving? = true]</metric>
    <metric>count workers with [starving? = true and current-location = "village"]</metric>
    <metric>count workers with [starving? = true and current-location = "city"]</metric>
    <metric>mean[avg-real-income] of nodes with [current-location = "village"]</metric>
    <metric>mean[avg-real-income] of nodes with [current-location = "city"]</metric>
    <metric>mean[incfood] of workers with [status? = "working"]</metric>
    <metric>mean[incfood] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incfood] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incgoods] of workers with [status? = "working"]</metric>
    <metric>mean[incgoods] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incgoods] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[incsave] of workers with [status? = "working"]</metric>
    <metric>mean[incsave] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[incsave] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working"]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[savetransfer] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[wheat-price] of nodes with [market? = true and current-location = "village"]</metric>
    <metric>mean[wheat-price] of nodes with [market? = true and current-location = "city"]</metric>
    <metric>mean[goods-price] of nodes with [market? = true and current-location = "village"]</metric>
    <metric>mean[goods-price] of nodes with [market? = true and current-location = "city"]</metric>
    <metric>mean[money] of workers with [status? = "working"]</metric>
    <metric>mean[money] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[money] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[wheat-consumption] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working"]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working" and current-location = "village"]</metric>
    <metric>mean[goods-consumption] of workers with [status? = "working" and current-location = "city"]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" ]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" and current-location = "village" ]</metric>
    <metric>mean[wheat-own-stock] of workers with [status? = "working" and current-location = "city" ]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" ]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" and current-location = "village" ]</metric>
    <metric>mean[goods-own-stock] of workers with [status? = "working" and current-location = "city" ]</metric>
    <metric>report-gini [income] of workers with [status? = "working"]</metric>
    <metric>report-gini [wheat-consumption] of workers with [status? = "working"]</metric>
    <metric>report-gini [wheat-own-stock] of workers with [status? = "working"]</metric>
    <metric>sum[cur-output] of owners</metric>
    <enumeratedValueSet variable="beta1">
      <value value="4"/>
      <value value="4.5"/>
      <value value="5"/>
      <value value="5.5"/>
      <value value="6"/>
    </enumeratedValueSet>
    <enumeratedValueSet variable="beta2">
      <value value="3.2"/>
      <value value="3.6"/>
      <value value="4"/>
      <value value="4.4"/>
      <value value="4.8"/>
    </enumeratedValueSet>
  </experiment>
</experiments>
@#$#@#$#@
@#$#@#$#@
default
0.0
-0.2 0 0.0 1.0
0.0 1 1.0 0.0
0.2 0 0.0 1.0
link direction
true
0
Line -7500403 true 150 150 90 180
Line -7500403 true 150 150 210 180
@#$#@#$#@
1
@#$#@#$#@
