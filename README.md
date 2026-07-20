# Tarea Programada 3 - Grafos

Proyecto desarrollado en Python para resolver dos problemas utilizando un grafo dirigido y ponderado.

## Descripción

El grafo representa rutas entre países del mundo de Street Fighter.

Cada país es un vértice y cada ruta dirigida es una arista con un peso asociado.

El archivo `grafo.json` contiene la información del grafo.

## Problema 1: Dijkstra

Se utiliza el algoritmo de Dijkstra para calcular:

- La distancia mínima desde Japón hacia cada país.
- El camino más corto hacia cada destino.
- Los países que no sean alcanzables desde Japón.

## Problema 2: Problema del Viajero

Se utiliza backtracking con poda para encontrar una ruta que:

- Inicie en Japón.
- Visite todos los países exactamente una vez.
- Regrese nuevamente a Japón.
- Tenga el menor costo total posible.

La ruta óptima encontrada tiene un costo total de 66.

## Estructura del proyecto

```text
TareaProgramada3-Grafos
│
├── main.py
├── grafo.py
├── dijkstra.py
├── viajero.py
├── grafo.json
├── README.md
└── .gitignore