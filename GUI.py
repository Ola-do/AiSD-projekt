import tkinter as tk
from tkinter import ttk, messagebox

from Node import (
    SinglyLinkedList,
    DoublyLinkedList,
    CircularSinglyLinkedList,
    CircularDoublyLinkedList,
    QueueFIFO,
    StackLIFO
)

class Application:

    def __init__(self, root):
        self.root = root
        self.root.title("Struktury danych")
        self.root.geometry("1000x700")
        self.root.minsize(850, 595)

        self.combo = None
        self.canvas = None
        self.entry = None
        self.info_label = None
        self.result_label = None
        self.buttons = None

        self.structures = {
            "Lista jednokierunkowa": SinglyLinkedList,
            "Lista dwukierunkowa": DoublyLinkedList,
            "Lista cykliczna jednokierunkowa": CircularSinglyLinkedList,
            "Lista cykliczna dwukierunkowa": CircularDoublyLinkedList,
            "Kolejka FIFO": QueueFIFO,
            "Stos LIFO": StackLIFO
        }

        self.choice = tk.StringVar(
            value="Lista jednokierunkowa"
        )

        self.structure = SinglyLinkedList()

        self.create_window()
        self.update_view()

    def create_window(self):

        tk.Label(
            self.root,
            text="Wizualizacja struktur danych",
            font=("Calibri", 20, "bold")
        ).pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack(pady=5)

        tk.Label(
            frame,
            text="Wybierz strukturę:"
        ).pack(side="left")

        self.combo = ttk.Combobox(
            frame,
            textvariable=self.choice,
            values=list(self.structures.keys()),
            state="readonly",
            width=38
        )

        self.combo.pack(side="left", padx=10)

        self.combo.bind(
            "<<ComboboxSelected>>",
            self.change_structure
        )

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Label(
            frame,
            text="Liczba całkowita:"
        ).pack(side="left")

        self.entry = tk.Entry(
            frame,
            width=15
        )

        self.entry.pack(side="left", padx=10)

        self.buttons = tk.Frame(self.root)
        self.buttons.pack(pady=10)

        self.create_buttons()

        info = tk.LabelFrame(
            self.root,
            text="Informacje o strukturze",
            padx=10,
            pady=10
        )

        info.pack(
            fill="x",
            padx=20,
            pady=5
        )

        self.info_label = tk.Label(
            info,
            text="",
            font=("Arial", 10),
            justify="left"
        )

        self.info_label.pack(anchor="w")

        result = tk.LabelFrame(
            self.root,
            text="Wynik ostatniej operacji",
            padx=10,
            pady=10
        )

        result.pack(
            fill="x",
            padx=20,
            pady=5
        )

        self.result_label = tk.Label(
            result,
            text="Gotowy do pracy.",
            fg="blue",
            font=("Arial", 10)
        )

        self.result_label.pack(anchor="w")

        canvas_frame = tk.LabelFrame(
            self.root,
            text="Połączenia między węzłami"
        )

        canvas_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.canvas = tk.Canvas(
            canvas_frame,
            bg="white",
            height=200,
            highlightthickness=0
        )

        self.canvas.pack(
            fill="both",
            expand=True
        )

        self.canvas.bind(
            "<Configure>",
            self.on_canvas_resize
        )

    def on_canvas_resize(self, event=None):
        self.draw_nodes(self.get_values())

    def create_buttons(self):

        for widget in self.buttons.winfo_children():
            widget.destroy()

        name = self.choice.get()

        if name.startswith("Lista"):
            operations = [
                ("Dodaj początek", self.add_beginning),
                ("Dodaj koniec", self.add_end),
                ("Usuń początek", self.remove_beginning),
                ("Usuń koniec", self.remove_end),
                ("Usuń wartość", self.remove_value),
                ("Wyszukaj", self.find_value)
            ]

        elif name == "Kolejka FIFO":
            operations = [
                ("Enqueue", self.enqueue),
                ("Dequeue", self.dequeue),
                ("Peek", self.peek)
            ]

        else:
            operations = [
                ("Push", self.push),
                ("Pop", self.pop)
            ]

        for i, (text, function) in enumerate(operations):
            tk.Button(
                self.buttons,
                text=text,
                width=17,
                command=function
            ).grid(
                row=i // 3,
                column=i % 3,
                padx=5,
                pady=5
            )

    def change_structure(self, event=None):

        selected = self.choice.get()
        self.structure = self.structures[selected]()
        self.create_buttons()

        self.result_label.config(
            text="Wybrano nową strukturę."
        )

        self.update_view()

    def get_number(self):

        try:
            return int(self.entry.get())

        except ValueError:
            messagebox.showerror(
                "Błąd",
                "Wprowadź poprawną liczbę całkowitą!"
            )

            return None

    def add_beginning(self):

        value = self.get_number()

        if value is None:
            return

        self.structure.add_at_beginning(value)

        self.show_result(
            f"Dodano {value} na początku."
        )

    def add_end(self):

        value = self.get_number()

        if value is None:
            return

        self.structure.add_at_end(value)

        self.show_result(
            f"Dodano {value} na końcu."
        )

    def remove_beginning(self):

        value = self.structure.remove_from_beginning()
        self.removal_result(value)

    def remove_end(self):

        value = self.structure.remove_from_end()
        self.removal_result(value)

    def remove_value(self):

        value = self.get_number()

        if value is None:
            return

        removed = self.structure.remove_value(value)
        self.removal_result(removed)

    def find_value(self):

        value = self.get_number()

        if value is None:
            return

        found = self.structure.find(value)

        if found is None:
            self.show_result(
                f"Nie znaleziono wartości {value}."
            )

        else:
            self.show_result(
                f"Znaleziono wartość {found.value}."
            )

    def enqueue(self):

        value = self.get_number()

        if value is None:
            return

        self.structure.enqueue(value)

        self.show_result(
            f"Dodano {value} do kolejki."
        )

    def dequeue(self):

        value = self.structure.dequeue()
        self.removal_result(value)

    def peek(self):

        value = self.structure.peek()

        if value is None:
            self.show_result(
                "Kolejka jest pusta."
            )

        else:
            self.show_result(
                f"Pierwszy element: {value}."
            )

    def push(self):

        value = self.get_number()

        if value is None:
            return

        self.structure.push(value)

        self.show_result(
            f"Dodano {value} na stos."
        )

    def pop(self):

        value = self.structure.pop()
        self.removal_result(value)

    def show_result(self, text):

        self.result_label.config(text=text)
        self.update_view()

    def removal_result(self, value):

        if value is None:
            self.show_result(
                "Struktura jest pusta lub nie znaleziono wartości."
            )

        else:
            self.show_result(
                f"Usunięto element: {value}."
            )

    def get_values(self):

        if isinstance(self.structure, (QueueFIFO, StackLIFO)):
            return self.structure.list.to_list()

        return self.structure.to_list()

    def update_view(self):

        values = self.get_values()
        count = self.structure.count_elements()
        name = self.choice.get()

        if isinstance(self.structure, QueueFIFO):
            first = values[0] if values else "Brak"
            last = values[-1] if values else "Brak"

            labels = f"FRONT: {first}    REAR: {last}"

        elif isinstance(self.structure, StackLIFO):
            top = values[0] if values else "Brak"

            labels = f"TOP: {top}"

        else:
            first = values[0] if values else "Brak"
            last = values[-1] if values else "Brak"

            labels = f"HEAD: {first}    TAIL: {last}"

        self.info_label.config(
            text=(
                f"Struktura: {name}\n"
                f"{labels}\n"
                f"Liczba elementów: {count}"
            )
        )

        self.draw_nodes(values)

    def draw_nodes(self, values):

        self.canvas.delete("all")

        if not values:
            canvas_width = self.canvas.winfo_width()
            canvas_height = self.canvas.winfo_height()

            self.canvas.create_text(
                canvas_width / 2,
                canvas_height / 2,
                text="Struktura jest pusta",
                font=("Arial", 16),
                fill="gray",
                anchor="center"
            )
            return

        width = 80
        height = 45
        spacing = 140
        start = 40

        canvas_height = self.canvas.winfo_height()
        y = canvas_height / 2

        is_doubly = isinstance(
            self.structure,
            (
                DoublyLinkedList,
                CircularDoublyLinkedList
            )
        )

        is_circular = isinstance(
            self.structure,
            (
                CircularSinglyLinkedList,
                CircularDoublyLinkedList
            )
        )

        for i in range(len(values) - 1):
            x1 = start + i * spacing + width
            x2 = start + (i + 1) * spacing

            self.canvas.create_line(
                x1,
                y,
                x2,
                y,
                arrow=tk.BOTH if is_doubly else tk.LAST,
                width=2
            )

        if is_circular:
            if len(values) == 1:
                x = start
                center = x + width / 2

                self.canvas.create_line(
                    center - 25, y - height / 2,
                    center - 25, y - 75,
                    center - 15, y - 95,
                    center + 15, y - 95,
                    center + 25, y - 75,
                    center + 25, y - height / 2,
                    fill="green",
                    width=2,
                    smooth=True,
                    arrow=tk.LAST
                )

            else:
                last_x = start + (len(values) - 1) * spacing

                self.canvas.create_line(
                    last_x + width / 2,
                    y + height / 2,
                    last_x + width / 2,
                    y + 90,
                    start + width / 2,
                    y + 90,
                    start + width / 2,
                    y + height / 2,
                    arrow=tk.LAST,
                    fill="green",
                    width=2
                )

        for i, value in enumerate(values):
            x = start + i * spacing

            self.canvas.create_rectangle(
                x,
                y - height / 2,
                x + width,
                y + height / 2,
                fill="lightblue",
                outline="black",
                width=2
            )

            self.canvas.create_text(
                x + width / 2,
                y,
                text=str(value),
                font=("Arial", 13, "bold")
            )

            if i == 0:
                label = (
                    "TOP" if isinstance(self.structure, StackLIFO)
                    else "FRONT" if isinstance(self.structure, QueueFIFO)
                    else "HEAD"
                )

                self.canvas.create_text(
                    x + width / 2,
                    y - 35,
                    text=label,
                    fill="green"
                )

            if i == len(values) - 1:
                if isinstance(self.structure, QueueFIFO):
                    label = "REAR"

                elif isinstance(self.structure, StackLIFO):
                    label = ""

                else:
                    label = "TAIL"

                if label:

                    if len(values) == 1:
                        label_y = y + 45
                    else:
                        label_y = y - 35

                    self.canvas.create_text(
                        x + width / 2,
                        label_y,
                        text=label,
                        fill="red"
                    )

        total_width = max(
            self.canvas.winfo_width(),
            start + len(values) * spacing
        )

        self.canvas.configure(
            scrollregion=(
                0,
                0,
                total_width,
                self.canvas.winfo_height()
            )
        )

if __name__ == "__main__":
    app_window = tk.Tk()
    application = Application(app_window)
    app_window.mainloop()
