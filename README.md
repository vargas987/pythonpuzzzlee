# PuzzleSolver

Este proyecto implementa un **simulador de rompecabezas lineal de 4 piezas** usando diferentes estrategias de búsqueda en árboles.  
El objetivo es ordenar las piezas mediante intercambios, utilizando:

- Búsqueda iterativa (`backtracking_i.py`)
- Búsqueda recursiva simple (`backtracking_r.py`)
- Búsqueda recursiva con heurística (`backtracking_r_h.py`)
- Búsqueda recursiva con heurística que busca la mejor solución (`backtracking_r_h_m.py`)

## Estructura de Carpetas


PuzzleSolver/
│
├── README.md
├── requirements.txt
├── src/
│ ├── arbol.py
│ ├── backtracking_i.py
│ ├── backtracking_r.py
│ ├── backtracking_r_h.py
│ └── backtracking_r_h_m.py
└── tests/
├── test_arbol.py
└── test_backtracking.py


## Cómo ejecutar

1. Clonar o descargar el proyecto.
2. Instalar dependencias (opcional, ver `requirements.txt`).
3. Ejecutar cualquiera de los scripts de `src/`:

```bash
python src/backtracking_i.py
python src/backtracking_r.py
python src/backtracking_r_h.py
python src/backtracking_r_h_m.py
Explicación breve de los scripts
arbol.py: Clase Hoja para manejar nodos y relaciones padre-hijo.
backtracking_i.py: Implementa búsqueda iterativa usando listas de nodos expandidos y no expandidos.
backtracking_r.py: Implementa búsqueda recursiva simple.
backtracking_r_h.py: Implementa búsqueda recursiva con heurística para evitar movimientos que empeoren la solución.
backtracking_r_h_m.py: Implementa búsqueda recursiva con heurística y encuentra la mejor solución en términos de menor número de movimientos.
Autor

Alberto García Serrano
http://divertimentosinformaticos.blogspot.com


---

### **requirements.txt**

Como tu proyecto está en **Python puro**, no necesitas paquetes externos obligatorios. Pero si quieres dejarlo preparado para extensiones futuras o para pruebas unitarias:

```text
# Requerimientos del proyecto PuzzleSolver
# Python 3.x es suficiente

Opcionalmente, si vas a usar pytest para tests:

pytest>=7.0