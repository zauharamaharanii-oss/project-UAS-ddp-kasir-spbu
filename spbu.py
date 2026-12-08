import streamlit as st

from data import HARGA_BBM, METODE_BAYAR
from fungsi import (
    buat_no_transaksi,
    hitung_dari_liter,
    hitung_dari_nominal,
    rupiah,
    waktu_sekarang,
)
from riwayat import baca_riwayat, hapus_riwayat, simpan_transaksi
from struk import buat_struk

# ------------------------------------------------------------
# Pengaturan halaman
st.set_page_config(page_title="Kasir SPBU", page_icon="⛽")
st.title("⛽ Kasir SPBU")

# Bikin 2 tab: satu untuk transaksi, satu untuk riwayat
tab_transaksi, tab_riwayat = st.tabs(["🛒 Transaksi Baru", "📜 Riwayat Pembelian"])

# TAB 1: TRANSAKSI BARU

with tab_transaksi:
    st.write("Isi data pembelian BBM, lalu klik **Proses Transaksi**.")

    # --- Data pelanggan & BBM ---
    nama = st.text_input("Nama pelanggan", value="Umum")
    bbm = st.selectbox("Pilih jenis BBM", list(HARGA_BBM.keys()))
    harga = HARGA_BBM[bbm]
    st.info(f"Harga {bbm}: {rupiah(harga)} / liter")

    # --- Cara pengisian: liter atau nominal ---
    cara = st.radio("Isi berdasarkan:", ["Jumlah liter", "Nominal rupiah"], horizontal=True)

    if cara == "Jumlah liter":
        liter = st.number_input("Jumlah liter", min_value=1.0, max_value=200.0, value=5.0, step=0.5)
        total = int(round(hitung_dari_liter(liter, harga)))
    else:
        nominal = st.number_input("Nominal (Rp)", min_value=5000, max_value=5000000, value=50000, step=5000)
        liter = hitung_dari_nominal(nominal, harga)
        total = int(nominal)

    st.write(f"**Total yang harus dibayar: {rupiah(total)}** ({liter:.2f} liter)")

    # --- Pembayaran ---
    metode = st.selectbox("Metode pembayaran", METODE_BAYAR)
    bayar = st.number_input("Uang yang dibayarkan (Rp)", min_value=0, value=total, step=5000)

    # --- Tombol proses transaksi ---
    if st.button("💳 Proses Transaksi", type="primary"):
        if bayar < total:
            st.error("Uang yang dibayarkan kurang!")
        else:
            # 1. Kumpulkan semua data transaksi dalam satu dictionary
            transaksi = {
                "no_transaksi": buat_no_transaksi(),
                "waktu": waktu_sekarang(),
                "nama": nama,
                "bbm": bbm,
                "harga": harga,
                "liter": liter,
                "total": total,
                "bayar": int(bayar),
                "kembalian": int(bayar) - total,
                "metode": metode,
            }

            # 2. Simpan ke riwayat (file riwayat.csv)
            simpan_transaksi(transaksi)

            # 3. Buat struk, lalu simpan di session_state supaya
            st.session_state["struk_terakhir"] = buat_struk(transaksi)

    # --- Tampilkan struk terakhir (kalau ada) ---
    if "struk_terakhir" in st.session_state:
        st.success("Transaksi berhasil disimpan ke riwayat!")
        st.subheader("Struk Pembelian")
        st.code(st.session_state["struk_terakhir"], language=None)

        st.download_button(
            label="⬇️ Unduh Struk (.txt)",
            data=st.session_state["struk_terakhir"],
            file_name="struk_spbu.txt",
            mime="text/plain",
        )

# TAB 2: RIWAYAT PEMBELIAN
with tab_riwayat:
    st.subheader("Riwayat Pembelian")

    df = baca_riwayat()

    if df.empty:
        st.info("Belum ada transaksi. Coba buat transaksi dulu di tab sebelah.")
    else:
        # --- Filter berdasarkan jenis BBM ---
        pilihan = st.selectbox("Filter jenis BBM", ["Semua"] + list(HARGA_BBM.keys()))
        if pilihan != "Semua":
            df = df[df["BBM"] == pilihan]

        # --- Ringkasan angka penting ---
        col1, col2, col3 = st.columns(3)
        col1.metric("Jumlah Transaksi", len(df))
        col2.metric("Total Liter", f"{df['Liter'].sum():.2f} L")
        col3.metric("Total Pendapatan", rupiah(df["Total"].sum()))

        # --- Tabel riwayat (yang terbaru di paling atas) ---
        st.dataframe(df.iloc[::-1], hide_index=True)

        # --- Unduh semua riwayat sebagai file CSV ---
        st.download_button(
            label="⬇️ Unduh Riwayat (.csv)",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="riwayat_spbu.csv",
            mime="text/csv",
        )

        # --- Hapus riwayat (ada konfirmasi biar tidak kepencet) ---
        st.divider()
        yakin = st.checkbox("Saya yakin ingin menghapus SEMUA riwayat")
        if st.button("🗑️ Hapus Semua Riwayat", disabled=not yakin):
            hapus_riwayat()
            st.session_state.pop("struk_terakhir", None)
            st.rerun()
