# 🐍 Panduan Belajar Python (Bahasa Indonesia)

## Daftar Isi
1. [Pengenalan](#1-pengenalan)
2. [Instalasi](#2-instalasi)
3. [Variabel dan Tipe Data](#3-variabel-dan-tipe-data)
4. [Operator](#4-operator)
5. [Kondisional (if/elif/else)](#5-kondisional-ifelifelse)
6. [Perulangan (for/while)](#6-perulangan-forwhile)
7. [Fungsi](#7-fungsi)
8. [List, Tuple, Dictionary, Set](#8-list-tuple-dictionary-set)
9. [String Manipulation](#9-string-manipulation)
10. [Error Handling](#10-error-handling)
11. [File I/O](#11-file-io)
12. [OOP (Object-Oriented Programming)](#12-oop-object-oriented-programming)
13. [Latihan Soal](#13-latihan-soal)

---

## 1. Pengenalan

**Python** adalah bahasa pemrograman yang:
- ✅ Mudah dipelajari (syntax sederhana & mirip bahasa Inggris)
- ✅ Serbaguna (web, data science, AI, otomasi, dll)
- ✅ Memiliki komunitas besar dan banyak library

### Hello World - Program Pertama Anda

```python
print("Hello, Dunia!")
```

Fungsi `print()` digunakan untuk menampilkan output ke layar.

---

## 2. Instalasi

1. Download Python dari https://www.python.org/downloads/
2. Saat instalasi, **centang** "Add Python to PATH"
3. Verifikasi instalasi di terminal:

```bash
python --version
```

> 💡 Gunakan VS Code atau PyCharm sebagai editor/code IDE.

---

## 3. Variabel dan Tipe Data

Variabel adalah wadah untuk menyimpan data. Python **tidak perlu deklarasi tipe** secara eksplisit.

### Tipe Data Dasar

```python
# String (teks) - gunakan kutip tunggal atau ganda
nama = "Budi"
pesan = 'Halo, Dunia!'

# Integer (bilangan bulat)
umur = 25

# Float (bilangan desimal)
tinggi = 175.5

# Boolean (True/False)
is_student = True

# None (nilai kosong)
alamat = None
```

### Cek Tipe Data

```python
x = 42
print(type(x))        # <class 'int'>
print(isinstance(x, int))   # True
```

### Konversi Tipe Data

```python
angka_string = "100"
angka_int = int(angka_string)       # 100
angka_float = float(angka_string)   # 100.0
kembali_string = str(100)           # "100"
```

### Input dari User

```python
nama = input("Masukkan nama: ")
umur = int(input("Masukkan umur: "))
print(f"Halo {nama}, umur Anda {umur} tahun.")
```

---

## 4. Operator

### Aritmatika

```python
a, b = 10, 3

print(a + b)    # 13   (penjumlahan)
print(a - b)    # 7    (pengurangan)
print(a * b)    # 30   (perkalian)
print(a / b)    # 3.33 (pembagian → float)
print(a // b)   # 3    (pembagian bulat)
print(a % b)    # 1    (sisa bagi / modulo)
print(a ** b)   # 1000 (eksponen/pangkat)
```

### Perbandingan

```python
x, y = 5, 10

print(x == y)   # False  (sama dengan)
print(x != y)   # True   (tidak sama dengan)
print(x > y)    # False  (lebih besar)
print(x < y)    # True   (lebih kecil)
print(x >= y)   # False  (lebih besar atau sama)
print(x <= y)   # True   (lebih kecil atau sama)
```

### Logika

```python
umur = 25
is_member = True

# and → keduanya harus True
if umur > 18 and is_member:
    print("Dapat diskon!")

# or → salah satu True saja
if umur < 13 or umur > 60:
    print("Harga spesial")

# not → kebalikan
print(not is_member)   # False
```

---

## 5. Kondisional (if/elif/else)

```python
nilai = 85

if nilai >= 90:
    grade = "A"
elif nilai >= 80:
    grade = "B"
elif nilai >= 70:
    grade = "C"
elif nilai >= 60:
    grade = "D"
else:
    grade = "E"

print(f"Nilai Anda: {grade}")
```

### Contoh Praktis: Login Sederhana

```python
username = input("Username: ")
password = input("Password: ")

if username == "admin" and password == "1234":
    print("Login berhasil! ✅")
elif username != "admin":
    print("Username salah! ❌")
else:
    print("Password salah! ❌")
```

---

## 6. Perulangan (for/while)

### For Loop

```python
# Iterasi langsung
buah = ["Apel", "Mangga", "Jeruk"]
for item in buah:
    print(item)

# Menggunakan range()
for i in range(5):          # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):       # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2):   # 0, 2, 4, 6, 8 (step=2)
    print(i)
```

### While Loop

```python
# Hitung mundur
countdown = 5
while countdown > 0:
    print(countdown)
    countdown -= 1
print("🚀 GO!")

# Break dan Continue
for i in range(10):
    if i == 3:
        continue   # lewati angka 3
    if i == 7:
        break      # berhenti di angka 7
    print(i)       # Output: 0, 1, 2, 4, 5, 6
```

---

## 7. Fungsi

Fungsi adalah blok kode yang dapat digunakan kembali (reusable).

### Mendefinisikan Fungsi

```python
def sapa(nama):
    """Menampilkan pesan sapaan"""
    return f"Halo, {nama}! Selamat datang."

pesan = sapa("Budi")
print(pesan)   # Halo, Budi! Selamat datang.
```

### Parameter Default

```python
def pangkat(angka, exp=2):
    """Menghitung pangkat (default kuadrat)"""
    return angka ** exp

print(pangkat(5))      # 25  (exp default = 2)
print(pangkat(5, 3))   # 125
```

### *args dan **kwargs

```python
def total(*args):
    """Menjumlahkan semua argumen"""
    return sum(args)

print(total(1, 2, 3, 4))   # 10

def info(**kwargs):
    """Menerima keyword arguments"""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

info(nama="Budi", umur=25, kota="Jakarta")
```

### Lambda (Fungsi Anonim)

```python
kuadrat = lambda x: x ** 2
print(kuadrat(5))   # 25

# Sering digunakan dengan sorted(), map(), filter()
angka = [3, 1, 4, 1, 5]
angka.sort(key=lambda x: -x)   # sort descending
```

---

## 8. List, Tuple, Dictionary, Set

### List (Daftar yang bisa diubah/diemodifikasi)

```python
buah = ["Apel", "Mangga", "Jeruk"]

# Akses elemen
print(buah[0])       # Apel (index mulai dari 0)
print(buah[-1])      # Jeruk (index negatif dari belakang)

# Menambah & menghapus
buah.append("Pisang")        # tambah di akhir
buah.insert(1, "Anggur")     # insert di index tertentu
buah.remove("Mangga")        # hapus berdasarkan nilai
buah.pop()                   # hapus elemen terakhir

# Slice (potongan)
angka = [0, 1, 2, 3, 4, 5]
print(angka[1:4])    # [1, 2, 3]
print(angka[:3])     # [0, 1, 2]
print(angka[-2:])    # [4, 5]

# List Comprehension (cara elegan membuat list)
kuadrat = [x**2 for x in range(10)]
genap = [x for x in range(20) if x % 2 == 0]
```

### Tuple (List yang TIDAK bisa diubah / immutable)

```python
koordinat = (10, 20)
warna_RGB = (255, 128, 0)

# Tuple unpacking
x, y = koordinat
print(x)   # 10
```

### Dictionary (Kamus: key-value pairs)

```python
mahasiswa = {
    "nama": "Budi",
    "umur": 25,
    "jurusan": "Informatika"
}

# Akses data
print(mahasiswa["nama"])           # Budi
print(mahasiswa.get("alamat"))     # None (aman jika key tidak ada)

# Menambah & mengubah
mahasiswa["alamat"] = "Jakarta"
mahasiswa["umur"] = 26

# Loop dictionary
for key, value in mahasiswa.items():
    print(f"{key}: {value}")

# Dictionary comprehension
kuadrat_dict = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
```

### Set (Kumpulan unik, tanpa duplikat)

```python
angka = {1, 2, 3, 3, 4}   # {1, 2, 3, 4} (duplikat otomatis dihapus)

# Operasi set
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A | B)   # Union:     {1, 2, 3, 4, 5, 6}
print(A & B)   # Intersection: {3, 4}
print(A - B)   # Difference:  {1, 2}
```

---

## 9. String Manipulation

```python
teks = "Hello, Python World!"

# Properti string
print(len(teks))           # 20 (panjang string)
print(teks.upper())        # HELLO, PYTHON WORLD!
print(teks.lower())        # hello, python world!
print(teks.title())        # Hello, Python World!

# Pencarian & penggantian
print(teks.find("Python"))    # 7 (posisi pertama ditemukan)
print(teks.replace("Python", "Java"))   # Hello, Java World!

# Split & join
kalimat = "apel,mangga,jeruk"
buah_list = kalimat.split(",")     # ['apel', 'mangga', 'jeruk']
kembali_string = ", ".join(buah_list)  # "apel, mangga, jeruk"

# Strip (hapus spasi di awal/akhir)
teks_kotor = "   halo   "
print(teks_kotor.strip())    # "halo"

# f-string (formatted string literals) - CARA TERBAIK
nama = "Budi"
umur = 25
print(f"Halo, saya {nama}, umur {umur} tahun.")

# String formatting lainnya
print("Halo, saya {}, umur {} tahun.".format(nama, umur))
```

---

## 10. Error Handling

```python
# Try-Except dasar
try:
    angka = int(input("Masukkan angka: "))
    hasil = 10 / angka
except ValueError:
    print("Itu bukan angka! ❌")
except ZeroDivisionError:
    print("Tidak bisa membagi dengan nol! ❌")
except Exception as e:
    print(f"Error tidak terduga: {e}")
else:
    print(f"Hasil: {hasil}")   # dijalankan jika TIDAK ada error
finally:
    print("Selesai!")          # selalu dijalankan

# Contoh: kalkulator sederhana
def kalkulator():
    try:
        a = float(input("Angka pertama: "))
        op = input("Operator (+, -, *, /): ")
        b = float(input("Angka kedua: "))

        if op == "+":
            print(f"Hasil: {a + b}")
        elif op == "-":
            print(f"Hasil: {a - b}")
        elif op == "*":
            print(f"Hasil: {a * b}")
        elif op == "/":
            print(f"Hasil: {a / b}")
        else:
            print("Operator tidak dikenali!")

    except ValueError:
        print("Masukkan angka yang valid!")

kalkulator()
```

---

## 11. File I/O (Membaca & Menulis File)

### Menulis ke File

```python
# Mode 'w' = write (menimpa isi lama)
with open("contoh.txt", "w") as f:
    f.write("Baris pertama\n")
    f.write("Baris kedua\n")

# Mode 'a' = append (menambahkan di akhir)
with open("contoh.txt", "a") as f:
    f.write("Baris ketiga\n")
```

### Membaca File

```python
# Baca seluruh isi file
with open("contoh.txt", "r") as f:
    isi = f.read()
    print(isi)

# Baca per baris
with open("contoh.txt", "r") as f:
    for line in f:
        print(line.strip())   # strip() hapus \n di akhir
```

> 💡 Gunakan `with` statement agar file otomatis ditutup setelah selesai.

---

## 12. OOP (Object-Oriented Programming)

### Class dan Object

```python
class Hewan:
    """Class dasar untuk hewan"""

    # Constructor (dipanggil saat object dibuat)
    def __init__(self, nama, suara):
        self.nama = nama          # atribut instance
        self.suara = suara

    # Method
    def bersuara(self):
        return f"{self.nama} berkata: {self.suara}"

# Membuat object (instansi)
kucing = Hewan("Kucing", "Meow")
anjing = Hewan("Anjing", "Guk Guk")

print(kucing.bersuara())   # Kucing berkata: Meow
print(anjing.bersuara())   # Anjing berkata: Guk Guk
```

### Inheritance (Pewarisan)

```python
class Hewan:
    def __init__(self, nama):
        self.nama = nama

    def info(self):
        return f"Saya {self.nama}"


# Bird mewarisi dari Hewan
class Bird(Hewan):
    def __init__(self, nama, bisa_terbang=True):
        super().__init__(nama)          # panggil constructor parent
        self.bisa_terbang = bisa_terbang

    def terbang(self):
        if self.bisa_terbang:
            return f"{self.nama} sedang terbang 🕊️"
        return f"{self.nama} tidak bisa terbang"


elang = Bird("Elang")
pinguin = Bird("Penguin", False)

print(eLANG.info())       # Saya Elang
print(elang.terbang())    # Elang sedang terbang 🕊️
print(pinguin.terbang())  # Penguin tidak bisa terbang
```

### Encapsulation (Private Attributes)

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance   # private (dua underscore)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposit Rp{amount}. Saldo: Rp{self.__balance}"
        return "Jumlah harus positif!"

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            return f"Tarik tunai Rp{amount}. Saldo: Rp{self.__balance}"
        return "Saldo tidak cukup!"

    def get_balance(self):
        return self.__balance


akun = BankAccount("Budi", 100000)
print(akun.deposit(50000))     # Deposit Rp50000. Saldo: Rp150000
print(akun.withdraw(30000))    # Tarik tunai Rp30000. Saldo: Rp120000
```

---

## 13. Latihan Soal

### Level 1 - Pemula

**Soal 1:** Buat program yang meminta input nama dan umur, lalu tampilkan pesan "Halo [nama], dalam 5 tahun kamu akan berusia [umur+5] tahun."

<details>
<summary><b>💡 Lihat Jawaban</b></summary>

```python
nama = input("Nama: ")
umur = int(input("Umur: "))
print(f"Halo {nama}, dalam 5 tahun kamu akan berusia {umur + 5} tahun.")
```
</details>

---

**Soal 2:** Buat program yang mengecek apakah sebuah angka genap atau ganjil.

<details>
<summary><b>💡 Lihat Jawaban</b></summary>

```python
angka = int(input("Masukkan angka: "))
if angka % 2 == 0:
    print(f"{angka} adalah GENAP")
else:
    print(f"{angka} adalah GANJIL")
```
</details>

---

**Soal 3:** Buat program yang menghitung faktorial dari sebuah angka.

<details>
<summary><b>💡 Lihat Jawaban</b></summary>

```python
def faktorial(n):
    if n < 0:
        return "Angka harus positif!"
    hasil = 1
    for i in range(1, n + 1):
        hasil *= i
    return hasil

angka = int(input("Masukkan angka: "))
print(f"{angka}! = {faktorial(angka)}")
```
</details>

---

### Level 2 - Menengah

**Soal 4:** Buat program yang membaca file teks dan menghitung jumlah kata, baris, dan karakter.

<details>
<summary><b>💡 Lihat Jawaban</b></summary>

```python
def analisis_teks(filepath):
    with open(filepath, "r") as f:
        isi = f.read()

    karakter = len(isi)
    baris = len(isi.splitlines())
    kata = len(isi.split())

    print(f"Karakter: {karakter}")
    print(f"Baris: {baris}")
    print(f"Kata: {kata}")

# analisis_teks("contoh.txt")
```
</details>

---

**Soal 5:** Buat class `TodoList` yang bisa menambah, menghapus, menampilkan, dan menandai tugas sebagai selesai.

<details>
<summary><b>💡 Lihat Jawaban</b></summary>

```python
class TodoList:
    def __init__(self):
        self.tasks = []

    def add(self, task):
        self.tasks.append({"task": task, "done": False})
        print(f"✅ Tambah: {task}")

    def remove(self, index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            print(f"🗑️ Hapus: {removed['task']}")
        else:
            print("❌ Index tidak valid!")

    def mark_done(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = True
            print(f"✔️ Selesai: {self.tasks[index]['task']}")

    def show(self):
        for i, t in enumerate(self.tasks):
            status = "✅" if t["done"] else "⬜"
            print(f"[{i}] {status} {t['task']}")

# Contoh penggunaan:
# todo = TodoList()
# todo.add("Belajar Python")
# todo.add("Makan siang")
# todo.show()
# todo.mark_done(0)
```
</details>

---

### Level 3 - Lanjutan

**Soal 6:** Buat program sederhana untuk menyimpan data kontak (nama, telepon, email) ke file dan membacanya kembali.

<details>
<summary><b>💡 Lihat Jawaban</b></summary>

```python
import json

def simpan_kontak(kontak_list):
    with open("kontak.json", "w") as f:
        json.dump(kontak_list, f, indent=2)
    print("✅ Kontak tersimpan!")

def baca_kontak():
    try:
        with open("kontak.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# Contoh penggunaan:
# kontak = [
#     {"nama": "Budi", "telepon": "08123456789", "email": "budi@mail.com"},
#     {"nama": "Siti", "telepon": "08987654321", "email": "siti@mail.com"}
# ]
# simpan_kontak(kontak)
# data = baca_kontak()
# for k in data:
#     print(f"{k['nama']} - {k['telepon']}")
```
</details>

---

## 📚 Sumber Belajar Tambahan

| Topik | Link |
|-------|------|
| Dokumentasi Resmi Python | https://docs.python.org/3/ |
| W3Schools Python Tutorial | https://www.w3schools.com/python/ |
| Real Python (Tutorial) | https://realpython.com/ |
| Automate the Boring Stuff | https://automatetheboringstuff.com/ |

---

## 🎯 Tips Belajar

1. **Praktik setiap hari** — minimal 30 menit coding
2. **Jangan copy-paste buta** — ketik sendiri untuk melatih muscle memory
3. **Buat proyek kecil** — calculator, to-do list, dll
4. **Baca error message** — pesan error adalah teman belajar Anda
5. **Gabung komunitas** — forum, Discord, atau grup lokal

---

> 📝 *Panduan ini dibuat untuk membantu Anda memulai perjalanan di Python. Selamat belajar! 🚀*
