import os
import pandas as pd

from data import FILE_RIWAYAT
# Nama kolom di tabel riwayat
KOLOM = [
    "No Transaksi", "Waktu", "Pelanggan", "BBM",
    "Harga/Liter", "Liter", "Total", "Bayar", "Kembalian", "Metode",
]

def simpan_transaksi(t):
    """Tambahkan satu transaksi baru ke baris paling bawah file riwayat."""
    baris = pd.DataFrame([{
        "No Transaksi": t["no_transaksi"],
        "Waktu": t["waktu"],
        "Pelanggan": t["nama"],
        "BBM": t["bbm"],
        "Harga/Liter": t["harga"],
        "Liter": round(t["liter"], 2),
        "Total": t["total"],
        "Bayar": t["bayar"],
        "Kembalian": t["kembalian"],
        "Metode": t["metode"],
    }])

    file_sudah_ada = os.path.exists(FILE_RIWAYAT)
    # mode="a" artinya "append" = menambah di bawah, bukan menimpa
    baris.to_csv(FILE_RIWAYAT, mode="a", header=not file_sudah_ada, index=False)

def baca_riwayat():
    """Baca semua riwayat. Kalau belum ada, kembalikan tabel kosong."""
    if not os.path.exists(FILE_RIWAYAT):
        return pd.DataFrame(columns=KOLOM)
    return pd.read_csv(FILE_RIWAYAT)

def hapus_riwayat():
    """Hapus semua riwayat (menghapus file riwayat.csv)."""
    if os.path.exists(FILE_RIWAYAT):
        os.remove(FILE_RIWAYAT)

