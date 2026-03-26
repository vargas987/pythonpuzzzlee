from arbol import Hoja

def buscar_solucion():
    global solucionado, hojas_no_expandidas, hojas_expandidas, nodo_solucion, solucion

    while not solucionado and len(hojas_no_expandidas) != 0:
        nodo = hojas_no_expandidas.pop(0)
        hojas_expandidas.append(nodo)

        if nodo.get_datos() == solucion:
            solucionado = True
            nodo_solucion = nodo
        else:
            # Expandir nodos sucesores
            dato_nodo = nodo.get_datos()
            hijo_izquierdo = Hoja([dato_nodo[1], dato_nodo[0], dato_nodo[2], dato_nodo[3]])
            hijo_central   = Hoja([dato_nodo[0], dato_nodo[2], dato_nodo[1], dato_nodo[3]])
            hijo_derecho   = Hoja([dato_nodo[0], dato_nodo[1], dato_nodo[3], dato_nodo[2]])
            nodo.set_hijos([hijo_izquierdo, hijo_central, hijo_derecho])
            hojas_no_expandidas.extend([hijo_izquierdo, hijo_central, hijo_derecho])

if __name__ == "__main__":
    print("Búsqueda iterativa")
    estado_inicial = [4,2,3,1]
    solucion = [1,2,3,4]
    hojas_expandidas = []
    hojas_no_expandidas = []
    solucionado = False
    nodo_solucion = None

    nodoInicial = Hoja(estado_inicial)
    hojas_no_expandidas.append(nodoInicial)
    buscar_solucion()

    # Mostrar resultado desde nodo solución hasta raíz
    nodo = nodo_solucion
    while nodo.padre is not None:
        print(nodo)
        nodo = nodo.padre
    print(nodo)