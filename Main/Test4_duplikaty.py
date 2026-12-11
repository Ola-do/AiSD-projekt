from Node import (
    SinglyLinkedList,
    DoublyLinkedList,
    CircularSinglyLinkedList,
    CircularDoublyLinkedList
)

def main():

    klasy_list = [
        SinglyLinkedList,
        DoublyLinkedList,
        CircularSinglyLinkedList,
        CircularDoublyLinkedList
    ]

    print("\nTest 4: Duplikaty")

    for klasa in klasy_list:
        lista = klasa()

        for value in [4, 9, 4, 2]:
            lista.add_at_end(value)

        print(f"\n{klasa.__name__}")
        znaleziony = lista.find(4)

        if znaleziony is not None:
            print("Wyszukany pierwszy element:", znaleziony.value)
        else:
            print("Nie znaleziono elementu")

        print("Usunięto:", lista.remove_value(4))
        print("Lista po usunięciu:", lista.to_list())

if __name__ == "__main__":
    main()