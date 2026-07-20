import heapq


def dijkstra(grafo, inicio):
    """
    Calcula las distancias mínimas desde el vértice inicial
    hacia todos los demás vértices usando Dijkstra.

    Retorna:
    - distancias: costo mínimo desde el inicio
    - anteriores: vértice anterior en el camino más corto
    """

    distancias = {}
    anteriores = {}

    for vertice in grafo:
        distancias[vertice] = float("inf")
        anteriores[vertice] = None

    distancias[inicio] = 0

    cola_prioridad = [(0, inicio)]

    while cola_prioridad:
        distancia_actual, vertice_actual = heapq.heappop(cola_prioridad)

        if distancia_actual > distancias[vertice_actual]:
            continue

        for vecino, peso in grafo[vertice_actual]:
            nueva_distancia = distancia_actual + peso

            if nueva_distancia < distancias[vecino]:
                distancias[vecino] = nueva_distancia
                anteriores[vecino] = vertice_actual

                heapq.heappush(
                    cola_prioridad,
                    (nueva_distancia, vecino)
                )

    return distancias, anteriores


def reconstruir_camino(anteriores, inicio, destino):
    """
    Reconstruye el camino desde el vértice inicial
    hasta el destino usando el diccionario de anteriores.
    """

    camino = []
    actual = destino

    while actual is not None:
        camino.append(actual)
        actual = anteriores[actual]

    camino.reverse()

    if len(camino) == 0 or camino[0] != inicio:
        return None

    return camino


def mostrar_resultados_dijkstra(
    vertices,
    distancias,
    anteriores,
    inicio
):
    """
    Muestra la distancia mínima y el camino
    desde el vértice inicial hacia cada destino.
    """

    print("\n===== CAMINOS MÁS CORTOS DESDE", inicio.upper(), "=====")

    for destino in vertices:

        if destino == inicio:
            print("\nDestino:", destino)
            print("Distancia mínima: 0")
            print("Camino:", inicio)
            continue

        if distancias[destino] == float("inf"):
            print("\nDestino:", destino)
            print("No es alcanzable desde", inicio)
            continue

        camino = reconstruir_camino(
            anteriores,
            inicio,
            destino
        )

        print("\nDestino:", destino)
        print("Distancia mínima:", distancias[destino])
        print("Camino:", " -> ".join(camino))