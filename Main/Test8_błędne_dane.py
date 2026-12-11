from Node import SinglyLinkedList

def main():

    print("\nTest 8: Błędne dane")

    lista = SinglyLinkedList()

    print("Stan początkowy:", lista.to_list())

    try:
        value = int(input("Podaj liczbę:"))
        lista.add_at_end(value)

    except ValueError:
        print("Błąd! Należy podać liczbę!")

    print("Stan końcowy:", lista.to_list())
    print("Liczba elementów:", lista.count_elements())

if __name__ == "__main__":
    main()