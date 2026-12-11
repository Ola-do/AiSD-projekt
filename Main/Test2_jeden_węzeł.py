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

    print("\nTest 2: Jeden węzeł")

    for klasa in klasy_list:

        print(f"\n{klasa.__name__}")
        lista = klasa()

        lista.add_at_beginning(4)
        print("Użyta metoda: add_at_beginning()")
        print("")

        print("Dodano:", lista.to_list())
        print("Usunięto z początku:", lista.remove_from_beginning())
        print("Head:", lista.head is None)
        print("Tail:", lista.tail is None)
        print("Liczba elementów:", lista.count_elements())
        print("")

        lista = klasa()

        lista.add_at_end(4)
        print("Użyta metoda: add_at_end()")
        print("")

        print("Dodano:", lista.to_list())
        print("Usunięto z końca:", lista.remove_from_end())
        print("Head:", lista.head is None)
        print("Tail:", lista.tail is None)
        print("Liczba elementów:", lista.count_elements())

if __name__ == "__main__":
    main()