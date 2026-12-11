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

    print("\nTest 5: Cykle")

    for klasa in klasy_list:
        lista = klasa()

        for value in [4, 9, 2]:
            lista.add_at_end(value)

        print(f"\n{klasa.__name__}")
        print("Wyszukiwanie 99:", lista.find(99))
        print("Lista:", lista.to_list())

if __name__ == "__main__":
    main()