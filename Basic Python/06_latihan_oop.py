# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

# ============================================
# LATIHAN: Object-Oriented Programming (OOP)
# ============================================

print("=" * 40)
print("   BELAJAR OOP")
print("=" * 40)

# --- Contoh 1: Class Dasar ---
class Hewan:
    """Class untuk merepresentasikan hewan"""

    def __init__(self, nama, jenis):
        self.nama = nama       # atribut instance
        self.jenis = jenis

    def info(self):
        return f"{self.nama} ({self.jenis})"

    def bersuara(self):
        return "..."


kucing = Hewan("Kitty", "Felis catus")
print(f"\n📌 Class Dasar:")
print(f"  {kucing.info()}")


# --- Contoh 2: Inheritance (Pewarisan) ---
class Bird(Hewan):
    """Bird mewarisi dari Hewan"""

    def __init__(self, nama, bisa_terbang=True):
        super().__init__(nama, "Aves")   # panggil constructor parent
        self.bisa_terbang = bisa_terbang

    def bersuara(self):
        return "Chirp! 🐦"

    def terbang(self):
        if self.bisa_terbang:
            return f"{self.nama} sedang terbang tinggi! 🕊️"
        return f"{self.nama} tidak bisa terbang."


elang = Bird("Elang", True)
pinguin = Bird("Penguin", False)

print(f"\n📌 Inheritance:")
print(f"  {elang.info()} → {elang.bersuara()}")
print(f"  {elang.terbang()}")
print(f"  {pinguin.terbang()}")


# --- Contoh 3: Encapsulation (Private Attributes) ---
class BankAccount:
    """Class untuk rekening bank"""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance   # private attribute (dua underscore)
        self.__riwayat = []        # riwayat transaksi

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.__riwayat.append(f"Deposit +Rp{amount:,}")
            return f"✅ Deposit Rp{amount:,}. Saldo: Rp{self.__balance:,}"
        return "❌ Jumlah harus positif!"

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.__riwayat.append(f"Withdraw -Rp{amount:,}")
            return f"✅ Tarik Rp{amount:,}. Saldo: Rp{self.__balance:,}"
        elif amount > self.__balance:
            return "❌ Saldo tidak cukup!"
        return "❌ Jumlah harus positif!"

    def get_balance(self):
        return self.__balance

    def riwayat(self):
        if not self.__riwayat:
            return "  Belum ada transaksi."
        for i, trx in enumerate(self.__riwayat, 1):
            print(f"  {i}. {trx}")


print("\n📌 Bank Account:")
akun = BankAccount("Budi", 5_000_000)
print(f"  Saldo awal: Rp{akun.get_balance():,}")
print(f"  {akun.deposit(2_000_000)}")
print(f"  {akun.withdraw(1_500_000)}")
print(f"  {akun.withdraw(10_000_000)}")   # saldo tidak cukup
print(f"\n  Riwayat transaksi:")
akun.riwayat()


# --- Contoh Praktis: Todo List App ---
class TodoList:
    """Aplikasi Todo List sederhana"""

    def __init__(self):
        self.tasks = []

    def add(self, task):
        self.tasks.append({"task": task, "done": False})
        print(f"  ✅ Tambah: {task}")

    def remove(self, index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            print(f"  🗑️ Hapus: {removed['task']}")
        else:
            print("  ❌ Index tidak valid!")

    def mark_done(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = True
            print(f"  ✔️ Selesai: {self.tasks[index]['task']}")

    def show(self):
        if not self.tasks:
            print("  📋 Daftar kosong.")
            return
        print("\n  📋 DAFTAR TUGAS:")
        for i, t in enumerate(self.tasks):
            status = "✅" if t["done"] else "⬜"
            print(f"     [{i}] {status} {t['task']}")


print("\n" + "=" * 40)
print("   TODO LIST APP")
print("=" * 40)

todo = TodoList()
todo.add("Belajar Python 🐍")
todo.add("Makan siang 🍱")
todo.add("Olahraga 💪")
todo.show()
todo.mark_done(0)
todo.show()


# ============================================
# 🏋️ LATIHAN (Uncomment dan selesaikan!)
# ============================================

# class Student:
#     """Class untuk merepresentasikan mahasiswa"""
#
#     def __init__(self, nama, nim):
#         self.nama = nama
#         self.nim = nim
#         self.mata_kuliah = []
#
#     def add_course(self, course_name, grade):
#         """Tambah mata kuliah dan nilai"""
#         # TODO: Implementasikan
#         pass
#
#     def get_average(self):
#         """Hitung rata-rata nilai"""
#         # TODO: Implementasikan
#         pass
#
#     def show_report(self):
#         """Tampilkan laporan mahasiswa"""
#         # TODO: Implementasikan
#         pass
