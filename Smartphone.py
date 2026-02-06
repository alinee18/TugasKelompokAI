from BarangElektronik import BarangElektronik

class Smartphone(BarangElektronik):
    def __init__(self, nama, harga_dasar, kamera):
        super().__init__(nama, harga_dasar)
        self.kamera = kamera

    def tampilkan_detail(self):
        print(f"[SMARTPHONE] {self.nama} | Cam: {self.kamera}")

    def hitung_harga_total(self, jumlah):
        harga = self._get_harga_dasar()
        pajak = 0.05 * harga
        subtotal = jumlah * (harga + pajak)

        print(f"Harga Dasar: Rp {harga:,.0f} | Pajak(5%): Rp {pajak:,.0f}")
        print(f"Beli: {jumlah} unit | Subtotal: Rp {subtotal:,.0f}")

        return subtotal
