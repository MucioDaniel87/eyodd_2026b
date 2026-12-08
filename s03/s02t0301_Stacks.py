# Importar el elemento Nodo
from s02t0201_Linked_list import Node

# Empezar la definicion de stack
class Stack:
    # Constructor
    def __init__(Self):
        self.top = None
        self.size = 0

    # Verifica si esta vacia
    # Si el stack esta vacio debe retornar
    # Verdadero
    def is_empty(Self):
        return self.size == 0

    # Metodo Push
    def push(Self,data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    # Metodo pop
    def pop(Self):
        if self.is_empty():
            return None
        # Tomo la referencia de top
        popped_value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_value

    # Peek()
    # La operacion peek nos permite
    # Inspeccionar el elemento del top
    # Sin retirarlo
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    # Borrado de la pila
    def clear(self):
        self.top = None
        self.size = 0

    # Retorna el tamaño de la pila
    def get_size(self):
        return self.size

    # Imprimir el Stack
    def print_stack(self):
        current = self.top
        stack_values = []
        while current:
            stack_values.append(current.data)
            current = current.next
    print(stack_values) 

# Crear una funcion principal
def main ():
    # Creo el stack
    book_stack = Satck()
    # Agregar
    book_Stack.push("Investor Coach")
    book_Stack.push("Vivir de las Fibras")
    book_Stack.push("Pequeño Cerdo Capitalista")
    book_Stack.push("Money Coach")
    book_Stack.push("Padre Rico Padre Pobre")

    # Orden para leer los libros
    print("Para volverte un maestro")
    print("de las finanzas personales")
    print("debes leer los libros en el siguiente orden:")
    while not book_stack.is_empty():
        print(book_stack.pop())

#
if __name__ == "__main__":
    main()
