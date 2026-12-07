import streamlit as st

from modul1_data import format_rupiah, inisialisasi_data, tampilkan_data
from modul2_kasir import tampilkan_kasir
from modul3_riwayat import tampilkan_riwayat
from modul4_shift import tampilkan_shift
from modul5_stok import tampilkan_stok

st.set_page_config(
    page_title="Apotek Sederhana",
    page_icon="💊",
    layout="wide",
)

def main() -> None:
    inisialisasi_data()

    st.title("Sistem Informasi Apotek Sederhana")
    st.caption("Program dasar  python + streamlit untuk pengelolaan stok obat dan kasir apotek")

    total_jenis_obat = len(st.session_state.daftar_obat)
    total_stok = sum(obat["stok"] for obat in st.session_state.daftar_obat)
    total_pendapatan = sum(trx["total_akhir"] for trx in st.session_state.riwayat_transaksi)

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Jumlah Jenis Obat", f"{total_jenis_obat} jenis")
    k2.metric("Total Stok Tersedia", f"{total_stok} unit")
    k3.metric("Total Pendapatan", format_rupiah(total_pendapatan))
    k4.metric("Status Shift", "🔓 Buka" if st.session_state.shift_buka else "🔒 Tutup")

    st.divider()
    st.sidebar.title("Navigasi Menu")
    menu=st.sidebar.radio(
        "Pilih Halaman",
        [
            "Shift",
            "Kasir",
            "Stok Obat",
            "Riwayat Transaksi",
            "Data"
        ]
    )
    st.sidebar.divider()
    st.sidebar.info("Proyek Kelompok 4 DDP - Apotek Sederhana")

#menampilkan halaman berdasarkan pilihan sidebar
    if menu == "Shift":
        tampilkan_shift()
    elif menu == "Kasir":
        tampilkan_kasir()
    elif menu == "Stok Obat":
        tampilkan_stok()
    elif menu == "Riwayat Transaksi":
        tampilkan_riwayat()
    elif menu == "Data":
        tampilkan_data()

if __name__ == "__main__":
    main()