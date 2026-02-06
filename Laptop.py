from BarangElektronik import BarangElektronik

class Laptop(BarangElektronik):
    def __init__(self, nama, harga_dasar, processor):
        super().__init__(nama, harga_dasar)
        self.processor = processor

    def tampilkan_detail(self):
        print(f"[LAPTOP] {self.nama} | Proc: {self.processor}")

    def hitung_harga_total(self, jumlah):
        harga = self._get_harga_dasar()
        pajak = 0.10 * harga
        subtotal = jumlah * (harga + pajak)

        print(f"Harga Dasar: Rp {harga:,.0f} | Pajak(10%): Rp {pajak:,.0f}")
        print(f"Beli: {jumlah} unit | Subtotal: Rp {subtotal:,.0f}")

        return subtotal
