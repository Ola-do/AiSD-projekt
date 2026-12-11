class Node:
    def __init__(self, value):
        self.value = value
        self.next_node: Node | None = None
        self.previous_node: Node | None = None

class SinglyLinkedList:
    def __init__(self):
        self.head: Node | None = None
        self.tail: Node | None = None
        self._size = 0

    def add_at_beginning(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node

        else:
            new_node.next_node = self.head
            self.head = new_node

        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node

        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None

        removed_value = self.head.value

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node

        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None

        if self.head == self.tail:
            removed_value = self.head.value
            self.head = None
            self.tail = None
        else:
            current = self.head

            while current.next_node != self.tail:
                current = current.next_node

            removed_value = self.tail.value
            current.next_node = None
            self.tail = current

        self._size -= 1
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None

        current = self.head
        previous = None

        while current is not None:
            if current.value == value:

                if previous is None:
                    return self.remove_from_beginning()

                previous.next_node = current.next_node

                if current == self.tail:
                    self.tail = previous

                self._size -= 1
                return current.value

            previous = current
            current = current.next_node

        return None

    def find(self, value):
        current = self.head

        while current is not None:
            if current.value == value:
                return current

            current = current.next_node

        return None

    def count_elements(self):
        count = 0
        current = self.head

        while current is not None:
            count += 1
            current = current.next_node

        return count

    def display(self):
        current = self.head

        while current is not None:
            print(current.value, end=" -> ")
            current = current.next_node

        print("None")

    def to_list(self):
        wynik = []
        current = self.head

        while current is not None:
            wynik.append(current.value)
            current = current.next_node

        return wynik

    def to_list_reverse(self):
        wynik = self.to_list()
        wynik.reverse()

        return wynik

class DoublyLinkedList(SinglyLinkedList):

    def add_at_beginning(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head.previous_node = new_node
            self.head = new_node

        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.previous_node = self.tail
            self.tail.next_node = new_node
            self.tail = new_node

        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None

        removed_value = self.head.value

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node
            self.head.previous_node = None

        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None

        removed_value = self.head.value

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.previous_node
            self.tail.next_node = None

        self._size -= 1
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None

        current = self.head

        while current is not None:
            if current.value == value:

                if current == self.head:
                    return self.remove_from_beginning()

                if current == self.tail:
                    return self.remove_from_end()

                current.previous_node.next_node = current.next_node
                current.next_node.previous_node = current.previous_node

                self._size -= 1
                return current.value

            current = current.next_node

        return None

    def display(self):
        current = self.head

        while current is not None:
            print(current.value, end=" <-> ")
            current = current.next_node

        print("None")

class CircularSinglyLinkedList(SinglyLinkedList):

    def add_at_beginning(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.tail.next_node = self.head
        else:
            new_node.next_node = self.head
            self.tail.next_node = self.head
            self.head = new_node

        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.tail.next_node = self.head
        else:
            self.tail.next_node = new_node
            self.tail = new_node
            self.tail.next_node = self.head

        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None

        removed_value = self.head.value

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node
            self.tail.next_node = self.head

        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None

        if self.head == self.tail:
            removed_value = self.tail.value
            self.head = None
            self.tail = None
        else:
            current = self.head

            while current.next_node != self.tail:
                current = current.next_node

            removed_value = self.tail.value
            self.tail = current
            self.tail.next_node = self.head

        self._size -= 1
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None

        current = self.head
        previous = self.tail

        while True:
            if current.value == value:

                if self.head == self.tail:
                    self.head = None
                    self.tail = None

                elif current == self.head:
                    self.head = self.head.next_node
                    self.tail.next_node = self.head

                elif current == self.tail:
                    self.tail = previous
                    self.tail.next_node = self.head

                else:
                    previous.next_node = current.next_node

                self._size -= 1
                return current.value

            previous = current
            current = current.next_node

            if current == self.head:
                break

        return None

    def find(self, value):
        if self.head is None:
            return None

        current = self.head

        while True:
            if current.value == value:
                return  current

            current = current.next_node

            if current == self.head:
                break

        return None

    def count_elements(self):
        return self._size

    def display(self):
        if self.head is None:
            print("None")
            return

        current = self.head

        while True:
            print(current.value, end=" -> ")
            current = current.next_node

            if current == self.head:
                break

        print("(head)")

    def to_list(self):
        result = []

        if self.head is None:
            return result

        current = self.head

        while True:
            result.append(current.value)
            current = current.next_node

            if current == self.head:
                break

        return result

    def to_list_reverse(self):
        result = self.to_list()
        result.reverse()

        return result

class CircularDoublyLinkedList(DoublyLinkedList):

    def add_at_beginning(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node

        else:
            new_node.next_node = self.head
            self.head.previous_node = new_node
            self.head = new_node

        self.head.previous_node = self.tail
        self.tail.next_node = self.head

        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.previous_node =self.tail
            self.tail.next_node = new_node
            self.tail = new_node

        self.tail.next_node = self.head
        self.head.previous_node = self.tail

        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None

        removed_value = self.head.value

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node
            self.head.previous_node = self.tail
            self.tail.next_node = self.head

        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None

        removed_value = self.tail.value

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.previous_node
            self.tail.next_node = self.head
            self.head.previous_node = self.tail

        self._size -= 1
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None

        current = self.head

        while True:
            if current.value == value:

                if self.head == self.tail:
                    self.head = None
                    self.tail = None

                elif current == self.head:
                    return self.remove_from_beginning()

                else:
                    current.previous_node.next_node = current.next_node
                    current.next_node.previous_node = current.previous_node

                    if current == self.tail:
                        self.tail = current.previous_node

                self._size -= 1
                return current.value

            current = current.next_node

            if current == self.head:
                break

        return None

    def find(self, value):
        if self.head is None:
            return None

        current = self.head

        while True:
            if current.value == value:
                return current

            current = current.next_node

            if current == self.head:
                break

        return None

    def count_elements(self):
        return self._size

    def display(self):
        if self.head is None:
            print("None")
            return

        current = self.head

        while True:
            print(current.value, end=" <-> ")
            current = current.next_node

            if current == self.head:
                break

        print("(head)")

    def to_list(self):
        result = []

        if self.head is None:
            return result

        current = self.head

        while True:
            result.append(current.value)
            current = current.next_node

            if current == self.head:
                break

        return result

    def to_list_reverse(self):
        result = []

        if self.tail is None:
            return result

        current = self.tail

        while True:
            result.append(current.value)
            current = current.previous_node

            if current == self.tail:
                break

        return result

class QueueFIFO:
    def __init__(self):
        self.list = SinglyLinkedList()

    def enqueue(self, value):
        self.list.add_at_end(value)

    def dequeue(self):
        return self.list.remove_from_beginning()

    def peek(self):
        if self.list.head is None:
            return None

        return self.list.head.value

    def is_empty(self):
        return self.list.head is None

    def count_elements(self):
        return self.list.count_elements()

    def display(self):
        self.list.display()

class StackLIFO:
    def __init__(self):
        self.list = SinglyLinkedList()

    def push(self, value):
        self.list.add_at_beginning(value)

    def pop(self):
        return self.list.remove_from_beginning()

    def peek(self):
        if self.list.head is None:
            return None

        return self.list.head.value

    def is_empty(self):
        return self.list.head is None

    def count_elements(self):
        return self.list.count_elements()

    def display(self):
        self.list.display()
