class Hoja:
    def __init__(self, datos, hijos=None):
        self.datos = datos
        self.hijos = None
        self.padre = None
        self.set_hijos(hijos)

    def __str__(self):
        return str(self.datos)

    def set_hijos(self, hijos):
        self.hijos = hijos
        if self.hijos is not None:
            for h in self.hijos:
                h.padre = self

    def get_hijos(self):
        return self.hijos

    def set_datos(self, datos):
        self.datos = datos

    def get_datos(self):
        return self.datos