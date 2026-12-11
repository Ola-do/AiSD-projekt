from Node import QueueFIFO


def main():
    print("\nTest 6: Kolejka FIFO")

    kolejka = QueueFIFO()

    for value in [4, 9, 2]:
        kolejka.enqueue(value)

    print("Pobrane elementy:")

    for i in range(4):
        print(kolejka.dequeue())


if __name__ == "__main__":
    main()