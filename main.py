import json
import os
from datetime import datetime

saldo = 0
transaksi = []
FILE_DATA = "data.json"

def simpan_saldo():
    global saldo, transaksi
    data = {"saldo": saldo, "transaksi": transaksi}
    with open(FILE_DATA, "w") as file:
        json.dump(data, file, indent=2)

def muat_saldo():
    global saldo, transaksi
    if os.path.exists(FILE_DATA):
        with open(FILE_DATA, "r") as file:
            data = json.load(file)
            saldo = data.get("saldo", 0)
            transaksi = data.get("transaksi", [])
    return saldo

def catat_transaksi(tipe, jumlah):
    global transaksi
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M")
    transaksi.append({"tipe": tipe, "jumlah": jumlah, "waktu": waktu})

def tambah_pemasukan():
    global saldo
    jumlah = int(input("Masukkan jumlah pemasukan: "))
    saldo = saldo + jumlah
    catat_transaksi("Pemasukan", jumlah)
    simpan_saldo()
    print(f"✓ Pemasukan sebesar Rp{jumlah:,} berhasil ditambahkan!")

def tambah_pengeluaran():
    global saldo
    jumlah = int(input("Masukkan jumlah pengeluaran: "))
    if saldo >= jumlah:
        saldo = saldo - jumlah
        catat_transaksi("Pengeluaran", jumlah)
        simpan_saldo()
        print(f"✓ Pengeluaran sebesar Rp{jumlah:,} berhasil dicatat!")
    else:
        print(f"⚠ Saldo tidak cukup! Saldo Anda: Rp{saldo:,}")

def lihat_saldo():
    print("\n" + "="*35)
    print(f"     Saldo Anda: Rp{saldo:,}")
    print("="*35 + "\n")

def laporan():
    if not transaksi:
        print("\n⚠ Belum ada transaksi!\n")
        return
    
    total_pemasukan = sum(t["jumlah"] for t in transaksi if t["tipe"] == "Pemasukan")
    total_pengeluaran = sum(t["jumlah"] for t in transaksi if t["tipe"] == "Pengeluaran")
    
    print("\n" + "="*50)
    print("           LAPORAN PEMASUKAN & PENGELUARAN")
    print("="*50)
    print(f"Total Pemasukan   : Rp{total_pemasukan:,}")
    print(f"Total Pengeluaran : Rp{total_pengeluaran:,}")
    print("-"*50)
    print(f"Saldo Akhir       : Rp{saldo:,}")
    print("="*50)
    
    print("\nRiwayat Transaksi:")
    print("-"*50)
    for i, t in enumerate(transaksi, 1):
        tipe = t["tipe"]
        jumlah = t["jumlah"]
        waktu = t["waktu"]
        print(f"{i}. [{waktu}] {tipe:12} : Rp{jumlah:>10,}")
    print("="*50 + "\n")

def menu():
    print("=== Aplikasi Pengelola Uang Saku ===")
    print("1. Tambah pemasukan")
    print("2. Tambah pengeluaran")
    print("3. Lihat saldo")
    print("4. Lihat laporan")
    print("5. Keluar")

saldo = muat_saldo()

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_pemasukan()
    elif pilihan == "2":
        tambah_pengeluaran()
    elif pilihan == "3":
        lihat_saldo()
    elif pilihan == "4":
        laporan()
    elif pilihan == "5":
        simpan_saldo()
        print("Terima kasih! Data saldo disimpan.")
        break
    else:
        print("Pilihan tidak valid")
