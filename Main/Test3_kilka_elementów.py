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

    print("\nTest 3: Kilka elementów")

    for klasa in klasy_list:
        lista = klasa()

        for value in [4, 9, 2]:
            lista.add_at_end(value)

        print(f"\n{klasa.__name__}")
        lista.display()
        print("Lista:", lista.to_list())

if __name__ == "__main__":
    main()