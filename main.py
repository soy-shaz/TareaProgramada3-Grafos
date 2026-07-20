from grafo import cargar_grafo
from dijkstra import dijkstra, mostrar_resultados_dijkstra


vertices, grafo = cargar_grafo("grafo.json")

if grafo is not None:
    inicio = "Japón"

    distancias, anteriores = dijkstra(grafo, inicio)

    mostrar_resultados_dijkstra(
        vertices,
        distancias,
        anteriores,
        inicio
    )