import streamlit as st

from modul1_data import buat_csv_riwayat, format_rupiah


def tampilkan_riwayat() -> None:
    """Menampilkan modul riwayat penjualan dan unduh laporan CSV."""
    st.subheader("Riwayat Penjualan")
    if not st.session_state.riwayat_transaksi:
        st.info("Belum ada transaksi yang tercatat.")
        return

    tabel_riwayat = [
        {
            "No": trx["no"],
            "Pembeli": trx["pembeli"],
            "Item": trx["item_ringkas"],
            "Subtotal": format_rupiah(trx["total_awal"]),
            "Diskon": format_rupiah(trx["diskon"]),
            "Total Akhir": format_rupiah(trx["total_akhir"]),
        }
        for trx in st.session_state.riwayat_transaksi
    ]
    st.dataframe(tabel_riwayat, use_container_width=True, hide_index=True)

    csv_riwayat = buat_csv_riwayat(st.session_state.riwayat_transaksi)
    st.download_button(
        label="📥 Unduh Riwayat Transaksi (CSV)",
        data=csv_riwayat,
        file_name="riwayat_apotek.csv",
        mime="text/csv",
    )