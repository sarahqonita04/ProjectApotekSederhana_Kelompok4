import streamlit as st


def tampilkan_shift() -> None:
    """Menampilkan modul buka/tutup shift kasir secara sederhana."""
    st.subheader("Pengaturan Shift Kasir")

    if st.session_state.shift_buka:
        st.success(
            f"🔓 Shift sedang **BUKA** (Kasir: **{st.session_state.nama_kasir}**). "
            "Menu transaksi kasir sudah bisa digunakan."
        )
        if st.button("🔒 Tutup Shift (Kunci Kasir)", type="primary"):
            st.session_state.shift_buka = False
            st.rerun()
    else:
        st.warning(
            "🔒 Shift sedang **TUTUP**. Buka shift terlebih dahulu sebelum mulai berjualan."
        )
        nama = st.text_input(
            "Nama Kasir",
            value=st.session_state.nama_kasir or "Kasir 1",
        )
        if st.button("🔓 Buka Shift Kasir", type="primary"):
            st.session_state.nama_kasir = nama.strip() or "Kasir 1"
            st.session_state.shift_buka = True
            st.rerun()