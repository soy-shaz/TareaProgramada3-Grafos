from grafo import cargar_grafo, mostrar_grafo


vertices, grafo = cargar_grafo("grafo.json")

if grafo is not None:
    print("Grafo cargado correctamente.")
    print("Cantidad de vértices:", len(vertices))
    mostrar_grafo(grafo)