from grafo import cargar_grafo
from dijkstra import dijkstra, mostrar_resultados_dijkstra
from viajero import resolver_viajero, mostrar_resultado_viajero


def main():
    vertices, grafo = cargar_grafo("grafo.json")

    if grafo is None:
        print("No fue posible cargar el grafo.")
        return

    inicio = "Japón"

    print("\n===== PROBLEMA 1: DIJKSTRA =====")

    distancias, anteriores = dijkstra(grafo, inicio)

    mostrar_resultados_dijkstra(
        vertices,
        distancias,
        anteriores,
        inicio
    )

    print("\n===== PROBLEMA 2: VIAJERO =====")

    ruta, costo = resolver_viajero(grafo, inicio)

    mostrar_resultado_viajero(ruta, costo)


if __name__ == "__main__":
    main()