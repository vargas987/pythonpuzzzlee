from arbol import Hoja

def heuristica(nodo_padre, nodo_hijo):
    calidad_padre = 0
    calidad_hijo = 0
    dato_padre = nodo_padre.get_datos()
    dato_hijo = nodo_hijo.get_datos()

    for n in range(1, len(dato_padre)):
        if dato_padre[n] > dato_padre[n-1]:
            calidad_padre += 1
        if dato_hijo[n] > dato_hijo[n-1]:
            calidad_hijo += 1
    return calidad_hijo >= calidad_padre

def buscar_solucion(nodo_inicial, solucion, visitados, nivel):
    global mejor_solucion
    visitados.append(nodo_inicial.get_datos())

    if nodo_inicial.get_datos() == solucion:
        if not mejor_solucion or mejor_solucion[0] > nivel:
            mejor_solucion = [nivel, nodo_inicial]
    else:
        dato_nodo = nodo_inicial.get_datos()
        hijo_izquierdo = Hoja([dato_nodo[1], dato_nodo[0], dato_nodo[2], dato_nodo[3]])
        hijo_central   = Hoja([dato_nodo[0], dato_nodo[2], dato_nodo[1], dato_nodo[3]])
        hijo_derecho   = Hoja([dato_nodo[0], dato_nodo[1], dato_nodo[3], dato_nodo[2]])
        nodo_inicial.set_hijos([hijo_izquierdo, hijo_central, hijo_derecho])

        for nodo_hijo in nodo_inicial.get_hijos():
            if nodo_hijo.get_datos() not in visitados and heuristica(nodo_inicial, nodo_hijo):
                buscar_solucion(nodo_hijo, solucion, visitados, nivel+1)

if __name__ == "__main__":
    print("Búsqueda recursiva con heurística (mejor solución)")
    estado_inicial = [4,2,3,1]
    solucion = [1,2,3,4]
    visitados = []
    mejor_solucion = []
    nodo_inicial = Hoja(estado_inicial)

    buscar_solucion(nodo_inicial, solucion, visitados, 0)

    # Mostrar resultado desde mejor nodo solución hasta raíz
    nodo = mejor_solucion[1]
    while nodo.padre is not None:
        print(nodo)
        nodo = nodo.padre
    print(nodo)