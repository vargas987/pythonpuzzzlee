from arbol import Hoja

def buscar_solucion(nodo_inicial, solucion, visitados):
    visitados.append(nodo_inicial.get_datos())

    if nodo_inicial.get_datos() == solucion:
        return nodo_inicial
    else:
        dato_nodo = nodo_inicial.get_datos()
        hijo_izquierdo = Hoja([dato_nodo[1], dato_nodo[0], dato_nodo[2], dato_nodo[3]])
        hijo_central   = Hoja([dato_nodo[0], dato_nodo[2], dato_nodo[1], dato_nodo[3]])
        hijo_derecho   = Hoja([dato_nodo[0], dato_nodo[1], dato_nodo[3], dato_nodo[2]])
        nodo_inicial.set_hijos([hijo_izquierdo, hijo_central, hijo_derecho])

        for nodo_hijo in nodo_inicial.get_hijos():
            if nodo_hijo.get_datos() not in visitados:
                sol = buscar_solucion(nodo_hijo, solucion, visitados)
                if sol is not None:
                    return sol
    return None

if __name__ == "__main__":
    print("Búsqueda recursiva")
    estado_inicial = [4,2,3,1]
    solucion = [1,2,3,4]
    nodo_inicial = Hoja(estado_inicial)
    visitados = []

    nodo = buscar_solucion(nodo_inicial, solucion, visitados)

    # Mostrar resultado desde nodo solución hasta raíz
    while nodo.padre is not None:
        print(nodo)
        nodo = nodo.padre
    print(nodo)