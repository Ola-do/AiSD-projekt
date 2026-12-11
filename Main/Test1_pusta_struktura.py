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

    print("\nTest 1: Pusta struktura")

    for klasa in klasy_list:
        lista = klasa()

        print(f"\n{klasa.__name__}")

        print("Usunięcie z początku:", lista.remove_from_beginning())
        print("Usunięcie z końca:", lista.remove_from_end())
        print("Usunięcie wartości:", lista.remove_value(10))
        print("Wyszukiwanie:", lista.find(10))
        print("Liczba elementów:", lista.count_elements())

if __name__ == "__main__":
    main()