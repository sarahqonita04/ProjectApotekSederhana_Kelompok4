import streamlit as st

from modul1_data import cari_obat_berdasarkan_nama, format_rupiah, hitung_diskon


def tampilkan_kasir() -> None:
    """Menampilkan modul kasir dan transaksi pembayaran."""
    if not st.session_state.shift_buka:
        st.warning(
            "🔒 Kasir sedang terkunci. Silakan pencet **Buka Shift Kasir** di tab "
            "**Shift** terlebih dahulu untuk mulai berjualan."
        )
        return

    st.caption(f"Kasir aktif: **{st.session_state.nama_kasir}**")
    kolom_input, kolom_keranjang = st.columns([1, 1.2])

    with kolom_input:
        st.subheader("Pilih Obat")
        obat_tersedia = [obat for obat in st.session_state.daftar_obat if obat["stok"] > 0]

        if not obat_tersedia:
            st.warning("Semua stok obat sedang habis. Silakan tambah stok terlebih dahulu.")
        else:
            opsi_nama = [obat["nama"] for obat in obat_tersedia]
            nama_dipilih = st.selectbox("Nama Obat", opsi_nama)
            obat_aktif = cari_obat_berdasarkan_nama(nama_dipilih)

            if obat_aktif is not None:
                st.info(
                    f"**Kode:** {obat_aktif['kode']} | "
                    f"**Kategori:** {obat_aktif['kategori']} | "
                    f"**Harga:** {format_rupiah(obat_aktif['harga'])} | "
                    f"**Stok:** {obat_aktif['stok']}"
                )

                if "Keras" in obat_aktif["kategori"]:
                    st.warning("Perhatian: Obat ini termasuk obat keras dan memerlukan resep dokter.")

                jumlah_beli = st.number_input(
                    "Jumlah Beli",
                    min_value=1,
                    max_value=obat_aktif["stok"],
                    value=1,
                    step=1,
                )

                if st.button("➕ Tambah ke Keranjang", use_container_width=True):
                    sudah_ada = False
                    for item in st.session_state.keranjang:
                        if item["kode"] == obat_aktif["kode"]:
                            total_baru = item["jumlah"] + jumlah_beli
                            if total_baru > obat_aktif["stok"]:
                                st.error("Jumlah melebihi stok yang tersedia!")
                            else:
                                item["jumlah"] = total_baru
                                item["subtotal"] = total_baru * item["harga"]
                                st.success(f"Jumlah {obat_aktif['nama']} diperbarui.")
                            sudah_ada = True
                            break

                    if not sudah_ada:
                        st.session_state.keranjang.append(
                            {
                                "kode": obat_aktif["kode"],
                                "nama": obat_aktif["nama"],
                                "harga": obat_aktif["harga"],
                                "jumlah": jumlah_beli,
                                "subtotal": obat_aktif["harga"] * jumlah_beli,
                            }
                        )
                        st.success(f"{obat_aktif['nama']} ditambahkan ke keranjang.")

    with kolom_keranjang:
        st.subheader("Keranjang & Pembayaran")
        if not st.session_state.keranjang:
            st.info("Keranjang belanja masih kosong.")
        else:
            tabel_keranjang = [
                {
                    "Kode": item["kode"],
                    "Nama Obat": item["nama"],
                    "Harga": format_rupiah(item["harga"]),
                    "Jumlah": item["jumlah"],
                    "Subtotal": format_rupiah(item["subtotal"]),
                }
                for item in st.session_state.keranjang
            ]
            st.dataframe(tabel_keranjang, use_container_width=True, hide_index=True)

            total_awal = sum(item["subtotal"] for item in st.session_state.keranjang)
            nama_pembeli = st.text_input("Nama Pembeli", value="Umum")
            is_member = st.checkbox("Pembeli memiliki kartu member (Diskon 10%)")

            diskon, keterangan_diskon = hitung_diskon(total_awal, is_member)
            total_akhir = total_awal - diskon

            st.write(f"Subtotal: **{format_rupiah(total_awal)}**")
            st.write(f"{keterangan_diskon}: **-{format_rupiah(diskon)}**")
            st.markdown(f"### Total Bayar: {format_rupiah(total_akhir)}")

            uang_bayar = st.number_input(
                "Uang Pembayaran (Rp)",
                min_value=0,
                value=total_akhir,
                step=1000,
            )

            btn_bayar, btn_batal = st.columns(2)
            with btn_bayar:
                if st.button("✅ Proses Pembayaran", type="primary", use_container_width=True):
                    if uang_bayar < total_akhir:
                        kekurangan = total_akhir - uang_bayar
                        st.error(f"Uang pembayaran kurang {format_rupiah(kekurangan)}.")
                    else:
                        for item in st.session_state.keranjang:
                            for obat in st.session_state.daftar_obat:
                                if obat["kode"] == item["kode"]:
                                    obat["stok"] -= item["jumlah"]

                        kembalian = uang_bayar - total_akhir
                        nomor_trx = f"TRX-{len(st.session_state.riwayat_transaksi) + 1:03d}"
                        ringkasan_item = "; ".join(
                            f"{item['nama']} x{item['jumlah']}"
                            for item in st.session_state.keranjang
                        )

                        st.session_state.riwayat_transaksi.append(
                            {
                                "no": nomor_trx,
                                "pembeli": nama_pembeli.strip() or "Umum",
                                "item_ringkas": ringkasan_item,
                                "total_awal": total_awal,
                                "diskon": diskon,
                                "total_akhir": total_akhir,
                            }
                        )
                        st.session_state.keranjang = []
                        st.success(
                            f"Transaksi **{nomor_trx}** berhasil! "
                            f"Kembalian: **{format_rupiah(kembalian)}**"
                        )
                        st.rerun()

            with btn_batal:
                if st.button("🗑️ Kosongkan Keranjang", use_container_width=True):
                    st.session_state.keranjang = []
                    st.rerun()