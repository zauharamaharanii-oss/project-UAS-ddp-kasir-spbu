from data import ALAMAT_SPBU, LEBAR_STRUK, NAMA_SPBU
from fungsi import baris_kiri_kanan, rupiah

def buat_struk(t):
    """
    Susun teks struk dari data transaksi.
    't' adalah dictionary berisi: no_transaksi, waktu, nama, bbm,
    harga, liter, total, bayar, kembalian, metode.
    """
    garis = "=" * LEBAR_STRUK
    garis_putus = "-" * LEBAR_STRUK

    baris = [
        garis,
        NAMA_SPBU.center(LEBAR_STRUK),
        ALAMAT_SPBU.center(LEBAR_STRUK),
        garis,
        baris_kiri_kanan("No. Transaksi", t["no_transaksi"]),
        baris_kiri_kanan("Waktu", t["waktu"]),
        baris_kiri_kanan("Pelanggan", t["nama"]),
        garis_putus,
        baris_kiri_kanan("Produk", t["bbm"]),
        baris_kiri_kanan("Harga / liter", rupiah(t["harga"])),
        baris_kiri_kanan("Jumlah", f"{t['liter']:.2f} Liter"),
        garis_putus,
        baris_kiri_kanan("TOTAL", rupiah(t["total"])),
        baris_kiri_kanan(f"Bayar ({t['metode']})", rupiah(t["bayar"])),
        baris_kiri_kanan("Kembalian", rupiah(t["kembalian"])),
        garis,
        "TERIMA KASIH".center(LEBAR_STRUK),
        "Hati-hati di jalan!".center(LEBAR_STRUK),
        garis,
    ]
    return "\n".join(baris)
