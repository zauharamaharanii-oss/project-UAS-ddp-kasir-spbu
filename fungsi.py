import random
from datetime import datetime

from data import LEBAR_STRUK

def rupiah(angka):
    """Ubah angka jadi format rupiah. Contoh: 15000 -> Rp 15.000"""
    return "Rp " + f"{angka:,.0f}".replace(",", ".")

def baris_kiri_kanan(kiri, kanan):
    """Buat satu baris struk: teks di kiri dan teks di kanan (rata kanan)."""
    spasi = LEBAR_STRUK - len(kiri) - len(kanan)
    return kiri + " " * max(spasi, 1) + kanan

def hitung_dari_liter(liter, harga):
    """Hitung total bayar jika pelanggan mengisi berdasarkan liter."""
    return liter * harga

def hitung_dari_nominal(nominal, harga):
    """Hitung jumlah liter jika pelanggan mengisi berdasarkan nominal rupiah."""
    return nominal / harga

def buat_no_transaksi():
    """Buat nomor transaksi unik. Contoh: TRX2612011234"""
    return "TRX" + datetime.now().strftime("%y%m%d") + str(random.randint(1000, 9999))

def waktu_sekarang():
    """Ambil tanggal dan jam sekarang. Contoh: 01/12/2026 14:47:10"""
    return datetime.now().strftime("%d/%m/%Y %H:%M:%S")
