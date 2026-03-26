import pytest
from src.arbol import Hoja

def test_creacion_hoja_sin_hijos():
    datos = [1, 2, 3, 4]
    nodo = Hoja(datos)
    assert nodo.get_datos() == datos
    assert nodo.get_hijos() is None
    assert nodo.padre is None

def test_asignacion_hijos():
    padre = Hoja([1, 2, 3, 4])
    hijo1 = Hoja([2, 1, 3, 4])
    hijo2 = Hoja([1, 3, 2, 4])
    padre.set_hijos([hijo1, hijo2])
    assert padre.get_hijos() == [hijo1, hijo2]
    assert hijo1.padre == padre
    assert hijo2.padre == padre

def test_str_hoja():
    nodo = Hoja([4, 3, 2, 1])
    assert str(nodo) == "[4, 3, 2, 1]"