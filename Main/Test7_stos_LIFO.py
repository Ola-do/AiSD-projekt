from Node import StackLIFO

def main():

    print("\nTest 7: Stos LIFO")

    stos = StackLIFO()

    for value in [4, 9, 2]:
        stos.push(value)

    print("Pobrane elementy:")

    for i in range(4):
        print(stos.pop())

if __name__ == "__main__":
    main()