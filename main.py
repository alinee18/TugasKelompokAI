from Laptop import Laptop
from Smartphone import Smartphone

def proses_transaksi(daftar_barang):
    print("\n--- STRUK TRANSAKSI ---")
    total = 0

    for i, (barang, qty) in enumerate(daftar_barang, start=1):
        print(f"{i}. ", end="")
        barang.tampilkan_detail()
        subtotal = barang.hitung_harga_total(qty)
        print()
        total += subtotal

    print("----------------------------------------")
    print(f"TOTAL TAGIHAN: Rp {total:,.0f}")
    print("----------------------------------------")


if __name__ == "__main__":
    print("=== INPUT DATA PRODUK ===")

    # Laptop
    nama_laptop = input("Nama Laptop        : ")
    harga_laptop = int(input("Harga Laptop       : "))
    proc_laptop  = input("Processor Laptop   : ")
    laptop = Laptop(nama_laptop, harga_laptop, proc_laptop)
    stok_laptop = int(input("Stok Laptop        : "))
    laptop.tambah_stok(stok_laptop)

    print()

    # Smartphone
    nama_hp = input("Nama Smartphone    : ")
    harga_hp = int(input("Harga Smartphone   : "))
    kamera_hp = input("Kamera Smartphone  : ")
    hp = Smartphone(nama_hp, harga_hp, kamera_hp)
    stok_hp = int(input("Stok Smartphone    : "))
    hp.tambah_stok(stok_hp)

    print("\n=== TRANSAKSI USER ===")

    while True:
        try:
            beli_laptop = int(input("User mau beli Laptop berapa? : "))
            beli_hp     = int(input("User mau beli HP berapa?     : "))

            if beli_laptop < 0 or beli_hp < 0:
                print("Jumlah beli tidak boleh negatif!\n")
                continue

            break
        except ValueError:
            print("Masukkan angka yang valid!\n")

    keranjang = [
        (laptop, beli_laptop),
        (hp, beli_hp)
    ]

    proses_transaksi(keranjang)
