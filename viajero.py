def obtener_peso(grafo, origen, destino):
    """
    Busca el peso de una arista dirigida.

    Retorna:
    - El peso si existe una ruta directa.
    - None si no existe.
    """

    for vecino, peso in grafo[origen]:
        if vecino == destino:
            return peso

    return None


def viajero_backtracking(
    grafo,
    inicio,
    actual,
    visitados,
    ruta_actual,
    costo_actual,
    mejor_resultado
):
    """
    Busca mediante backtracking una ruta que:

    - Inicie en Japón.
    - Visite todos los países exactamente una vez.
    - Regrese al punto inicial.
    - Tenga el menor costo posible.
    """

    # Poda:
    # Si el costo actual ya supera al mejor encontrado,
    # no vale la pena continuar explorando esta ruta.
    if costo_actual >= mejor_resultado["costo"]:
        return

    # Caso base:
    # Ya se visitaron todos los países.
    if len(visitados) == len(grafo):

        peso_regreso = obtener_peso(grafo, actual, inicio)

        # La ruta solo es válida si existe una arista
        # para regresar al país inicial.
        if peso_regreso is None:
            return

        costo_total = costo_actual + peso_regreso

        if costo_total < mejor_resultado["costo"]:
            mejor_resultado["costo"] = costo_total
            mejor_resultado["ruta"] = ruta_actual + [inicio]

        return

    # Probar cada vecino del vértice actual.
    for vecino, peso in grafo[actual]:

        if vecino not in visitados:

            visitados.add(vecino)
            ruta_actual.append(vecino)

            viajero_backtracking(
                grafo,
                inicio,
                vecino,
                visitados,
                ruta_actual,
                costo_actual + peso,
                mejor_resultado
            )

            # Backtracking:
            # Deshacer la decisión para probar otro camino.
            ruta_actual.pop()
            visitados.remove(vecino)


def resolver_viajero(grafo, inicio):
    """
    Prepara las estructuras necesarias para ejecutar
    el algoritmo de backtracking.
    """

    if inicio not in grafo:
        return None, None

    mejor_resultado = {
        "ruta": None,
        "costo": float("inf")
    }

    visitados = {inicio}
    ruta_actual = [inicio]

    viajero_backtracking(
        grafo,
        inicio,
        inicio,
        visitados,
        ruta_actual,
        0,
        mejor_resultado
    )

    if mejor_resultado["ruta"] is None:
        return None, None

    return mejor_resultado["ruta"], mejor_resultado["costo"]


def mostrar_resultado_viajero(ruta, costo):
    """
    Muestra la ruta óptima y su costo total.
    """

    print("\n===== PROBLEMA DEL VIAJERO =====")

    if ruta is None:
        print("No existe una ruta que visite todos los países")
        print("exactamente una vez y regrese al punto inicial.")
        return

    print("Ruta óptima:")
    print(" -> ".join(ruta))
    print("Costo total:", costo)