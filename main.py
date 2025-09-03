# %%
class CNC:
    def __init__(self, n):  # El tamaño de la lista
        self.capacidad = n  # ED Estática
        self.V = []  # Lista vacia

    def ColaVacia(self):
        return len(self.V) == 0  # Cola esta vacia

    def ColaLLena(self):
        return len(self.V) == self.capacidad  # Cola esta llena

    def EncolarCNC(self, valor):
        if self.ColaLLena():  # Si es verdadero
            print("Cola está llena, no se puede insertar, no hay espacio")
            return
        else:
            self.V.append(valor)  # Adicionar el valor en V

    def imprimirCNC(self):
        if self.ColaVacia():
            print("Cola está vacía")
            return
        print(self.V)

    def DesencolarCNC(self):
        if self.ColaVacia():  # Si es verdadero
            print("Cola está vacía")
            return None
        else:
            return self.V.pop(0)  # Eliminar desde la primera posición

# %%


class CC:
    def __init__(self, n):
        self.capacidad = n
        self.V = [None]*n  # [None, None, None,...]
        self.primero = self.final = -1

    def ColaVacia(self):
        return self.primero == -1  # Si Primero esta en la posición -1 OJO

    def ColaLLena(self):
        # Primero = (Final + 1) % n  ojo
        return self.primero == (self.final+1) % self.capacidad

    def EncolarCC(self, valor):
        if self.ColaLLena():  # Si es verdadero
            print("La cola esta llena")
            return
        else:
            if self.ColaVacia():  # ojo
                self.primero = 0  # Va a empezar a encolar
            # Actualizamos el puntero final
            self.final = (self.final + 1) % self.capacidad
            # Adicionar el valor en la nueva posición del puntero final
            self.V[self.final] = valor

    def DesencolarCC(self):  # desencola o encuentra e elemento a desencolar
        if self.ColaVacia():  # Si es verdadero
            print("La cola esta vacia")
            return None
        valor_eliminar = self.V[self.primero]  # ojo
        if self.primero == self.final:  # ojo
            self.primero = self.final = -1  # ojo
        else:
            self.primero = (self.primero + 1) % self.capacidad
        # Primero = (Primero + 1) % n
            return valor_eliminar

    def MostrarCCActualizada(self):
        if self.ColaVacia():
            print("Cola esta vacia")
        else:
            Vector = []
            print("La CC es la siguiente:")
            i = self.primero
            while True:
                Vector.append(self.V[i])
                if i == self.final:
                    break
                i = (i + 1) % self.capacidad
            print(Vector)


# %%
cola = CC(10)
# %%
