import streamlit as st

from modul1_data import cari_obat_berdasarkan_nama, format_rupiah


def tampilkan_stok() -> None:
    """Menampilkan modul daftar inventaris, restock, dan tambah obat baru."""
    st.subheader("Daftar Inventaris Obat")
    kata_kunci = st.text_input("Cari nama atau kategori obat", placeholder="Contoh: Paracetamol")

    data_tampil = []
    for obat in st.session_state.daftar_obat:
        cocok = (
            kata_kunci.lower() in obat["nama"].lower()
            or kata_kunci.lower() in obat["kategori"].lower()
        )
        if not kata_kunci or cocok:
            if obat["stok"] == 0:
                status = "Habis"
            elif obat["stok"] <= 5:
                status = "Menipis"
            else:
                status = "Tersedia"

            data_tampil.append(
                {
                    "Kode": obat["kode"],
                    "Nama Obat": obat["nama"],
                    "Kategori": obat["kategori"],
                    "Harga": format_rupiah(obat["harga"]),
                    "Stok": obat["stok"],
                    "Status": status,
                }
            )

    if data_tampil:
        st.dataframe(data_tampil, use_container_width=True, hide_index=True)
    else:
        st.info("Obat tidak ditemukan.")

    st.divider()
    kolom_restok, kolom_tambah = st.columns(2)

    with kolom_restok:
        st.subheader("Tambah Stok Obat (Restock)")
        with st.form("form_restock"):
            nama_restok = st.selectbox(
                "Pilih Obat",
                [obat["nama"] for obat in st.session_state.daftar_obat],
            )
            jumlah_restok = st.number_input("Jumlah Tambahan Stok", min_value=1, value=10, step=1)
            if st.form_submit_button("Simpan Tambahan Stok"):
                obat_target = cari_obat_berdasarkan_nama(nama_restok)
                if obat_target is not None:
                    obat_target["stok"] += jumlah_restok
                    st.success(f"Stok {nama_restok} bertambah {jumlah_restok} unit.")
                    st.rerun()

    with kolom_tambah:
        st.subheader("Tambah Obat Baru")
        with st.form("form_obat_baru", clear_on_submit=True):
            nama_baru = st.text_input("Nama Obat Baru")
            kategori_baru = st.selectbox(
                "Kategori",
                [
                    "Obat Bebas",
                    "Obat Bebas Terbatas",
                    "Obat Keras (Resep)",
                    "Vitamin & Suplemen",
                    "Obat Luar",
                ],
            )
            harga_baru = st.number_input("Harga Satuan (Rp)", min_value=500, value=10000, step=500)
            stok_baru = st.number_input("Stok Awal", min_value=1, value=10, step=1)

            if st.form_submit_button("Tambah ke Daftar Obat"):
                nama_bersih = nama_baru.strip()
                if not nama_bersih:
                    st.error("Nama obat tidak boleh kosong.")
                elif cari_obat_berdasarkan_nama(nama_bersih) is not None:
                    st.error("Obat dengan nama tersebut sudah ada.")
                else:
                    kode_baru = f"OBT{len(st.session_state.daftar_obat) + 1:03d}"
                    st.session_state.daftar_obat.append(
                        {
                            "kode": kode_baru,
                            "nama": nama_bersih,
                            "kategori": kategori_baru,
                            "harga": harga_baru,
                            "stok": stok_baru,
                        }
                    )
                    st.success(f"Obat baru '{nama_bersih}' berhasil ditambahkan ({kode_baru}).")
                    st.rerun()