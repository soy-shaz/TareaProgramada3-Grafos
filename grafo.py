import json


def cargar_grafo(nombre_archivo):
    """
    Carga un grafo desde un archivo JSON.

    Retorna:
    - Una lista con los vértices.
    - Un diccionario con la lista de adyacencia.

    Si ocurre un error, retorna None, None.
    """

    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

    except FileNotFoundError:
        print("Error: No se encontró el archivo JSON.")
        return None, None

    except json.JSONDecodeError:
        print("Error: El archivo JSON no tiene un formato válido.")
        return None, None

    except Exception as error:
        print("Ocurrió un error al leer el archivo:", error)
        return None, None

    if not validar_datos(datos):
        return None, None

    vertices = datos["vertices"]
    aristas = datos["aristas"]

    grafo = crear_lista_adyacencia(vertices, aristas)

    return vertices, grafo


def validar_datos(datos):
    """
    Verifica que el archivo JSON contenga
    la estructura básica esperada.
    """

    if not isinstance(datos, dict):
        print("Error: El contenido del JSON debe ser un diccionario.")
        return False

    if "vertices" not in datos:
        print("Error: El archivo no contiene la lista de vértices.")
        return False

    if "aristas" not in datos:
        print("Error: El archivo no contiene la lista de aristas.")
        return False

    if not isinstance(datos["vertices"], list):
        print("Error: Los vértices deben estar almacenados en una lista.")
        return False

    if not isinstance(datos["aristas"], list):
        print("Error: Las aristas deben estar almacenadas en una lista.")
        return False

    vertices = datos["vertices"]

    for arista in datos["aristas"]:

        if not isinstance(arista, dict):
            print("Error: Cada arista debe ser un diccionario.")
            return False

        if (
            "origen" not in arista
            or "destino" not in arista
            or "peso" not in arista
        ):
            print("Error: Una arista no contiene origen, destino o peso.")
            return False

        origen = arista["origen"]
        destino = arista["destino"]
        peso = arista["peso"]

        if origen not in vertices or destino not in vertices:
            print("Error: Una arista utiliza un vértice inexistente.")
            return False

        if not isinstance(peso, (int, float)) or peso < 0:
            print("Error: Los pesos deben ser números no negativos.")
            return False

    return True


def crear_lista_adyacencia(vertices, aristas):
    """
    Convierte la información del JSON
    en una lista de adyacencia.
    """

    grafo = {}

    for vertice in vertices:
        grafo[vertice] = []

    for arista in aristas:
        origen = arista["origen"]
        destino = arista["destino"]
        peso = arista["peso"]

        grafo[origen].append((destino, peso))

    return grafo


def mostrar_grafo(grafo):
    """
    Muestra la lista de adyacencia del grafo.
    """

    print("\n===== LISTA DE ADYACENCIA =====")

    for origen in grafo:
        print(origen, "->", grafo[origen])