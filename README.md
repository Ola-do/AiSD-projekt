# Struktury danych – Projekt

## 1. Opis projektu

Projekt przedstawia implementację oraz wizualizację podstawowych struktur danych w języku Python.

Aplikacja została wykonana z wykorzystaniem biblioteki Tkinter. 
Umożliwia obsługę i wizualizację sześciu struktur danych:

- Lista jednokierunkowa.
- Lista dwukierunkowa.
- Lista cykliczna jednokierunkowa.
- Lista cykliczna dwukierunkowa.
- Kolejka FIFO.
- Stos LIFO.

Aplikacja pozwala na wykonywanie podstawowych operacji na strukturach danych, 
takich jak dodawanie i usuwanie elementów oraz wyszukiwanie określonych wartości. 
Dodatkowo umożliwia wizualne obserwowanie połączeń między węzłami, 
co ułatwia zrozumienie sposobu działania poszczególnych struktur.

## 2. Działanie aplikacji

Aplikacja zawiera:

- Graficzny interfejs użytkownika umożliwiający wybór struktury danych.
- Możliwość dodawania i usuwania elementów.
- Funkcję wyszukiwania wartości.
- Wizualizację węzłów i połączeń między nimi.
- Obsługę kolejek zgodnie z zasadą FIFO.
- Obsługę stosów zgodnie z zasadą LIFO.
- Obsługę niepoprawnych danych wejściowych.

## 3. Zawartość projektu

Projekt składa się z następujących plików:

- `Node.py` – zawiera implementację węzłów oraz sześciu struktur danych.
- `GUI.py` – odpowiada za graficzny interfejs użytkownika.

- `Test1_pusta_struktura.py` – testowanie pustych struktur danych.
- `Test2_jeden_węzeł.py` – testowanie struktur zawierających jeden węzeł.
- `Test3_kilka_elementów.py` – testowanie struktur zawierających kilka elementów.
- `Test4_duplikaty.py` – testowanie obsługi powtarzających się wartości.
- `Test5_cykle.py` – testowanie poprawności działania list cyklicznych.
- `Test6_kolejka_FIFO.py` – testowanie działania kolejki FIFO.
- `Test7_stos_LIFO.py` – testowanie działania stosu LIFO.
- `Test8_błędne_dane.py` – testowanie obsługi niepoprawnych danych wejściowych.

- `Main.py` – umożliwia uruchomienie wszystkich testów jednocześnie.

## 4. Uruchomienie aplikacji

Aby uruchomić aplikację, należy wykonać następujące kroki:

1. Pobrać lub skopiować pliki projektu na komputer.
2. Otworzyć folder projektu w edytorze kodu lub terminalu.
3. Uruchomić terminal w folderze projektu.
4. Wpisać następujące polecenie:

```bash
python GUI.py
```

## 5. Testowanie struktur danych w terminalu

Oprócz możliwości korzystania z aplikacji za pomocą interfejsu graficznego (GUI), 
projekt umożliwia również przetestowanie działania struktur danych bezpośrednio w terminalu.

W tym celu należy uruchomić plik `Main.py` za pomocą polecenia:

```bash
python Main.py
```

## 6. Wersja Python'a

- Wersja Pythona: 26.0.1
- Python interpreter: 3.14

## 7. Wykorzystanie sztucznej inteligencji

Podczas realizacji projektu wykorzystano narzędzia sztucznej inteligencji
jako wsparcie przy tworzeniu graficznego interfejsu użytkownika z 
wykorzystaniem biblioteki Tkinter.
