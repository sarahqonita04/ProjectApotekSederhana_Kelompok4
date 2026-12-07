import streamlit as st


def format_rupiah(nominal: int | float) -> str:
    """Mengubah angka menjadi format mata uang Rupiah."""
    angka = round(nominal)
    return f"Rp {angka:,}".replace(",", ".")


def hitung_diskon(total_belanja: int, is_member: bool) -> tuple[int, str]:
    """Menghitung nominal diskon berdasarkan status member atau total belanja."""
    if is_member:
        return round(total_belanja * 0.10), "Diskon Member (10%)"
    elif total_belanja >= 100_000:
        return round(total_belanja * 0.05), "Diskon Belanja >= Rp 100.000 (A5%)"
    return 0, "Tidak ada diskon"


def inisialisasi_data() -> None:
    """Menyiapkan data awal obat, keranjang, dan riwayat transaksi."""
    if "daftar_obat" not in st.session_state:
        st.session_state.daftar_obat = [
            {
                "kode": "OBT001",
                "nama": "Paracetamol 500mg",
                "kategori": "Obat Bebas",
                "harga": 8000,
                "stok": 25,
            },
            {
                "kode": "OBT002",
                "nama": "Amoxicillin 500mg",
                "kategori": "Obat Keras (Resep)",
                "harga": 15000,
                "stok": 15,
            },
            {
                "kode": "OBT003",
                "nama": "Vitamin C 500mg",
                "kategori": "Vitamin & Suplemen",
                "harga": 12000,
                "stok": 30,
            },
            {
                "kode": "OBT004",
                "nama": "OBH Combi Sirup 100ml",
                "kategori": "Obat Bebas Terbatas",
                "harga": 22000,
                "stok": 10,
            },
            {
                "kode": "OBT005",
                "nama": "Antasida Doen Tablet",
                "kategori": "Obat Bebas",
                "harga": 6000,
                "stok": 20,
            },
            {
                "kode": "OBT006",
                "nama": "Betadine Antiseptik 30ml",
                "kategori": "Obat Luar",
                "harga": 28000,
                "stok": 5,
            },
        ]

    if "keranjang" not in st.session_state:
        st.session_state.keranjang = []

    if "riwayat_transaksi" not in st.session_state:
        st.session_state.riwayat_transaksi = []

    if "shift_buka" not in st.session_state:
        st.session_state.shift_buka = False

    if "nama_kasir" not in st.session_state:
        st.session_state.nama_kasir = ""


def cari_obat_berdasarkan_nama(nama_obat: str) -> dict | None:
    """Mencari dictionary obat di daftar_obat berdasarkan nama."""
    for obat in st.session_state.daftar_obat:
        if obat["nama"] == nama_obat:
            return obat
    return None


def buat_csv_riwayat(riwayat: list[dict]) -> str:
    """Membuat teks CSV riwayat transaksi menggunakan string Python dasar."""
    baris = ["No Transaksi,Nama Pembeli,Item Dibeli,Total Awal,Diskon,Total Akhir"]
    for item in riwayat:
        daftar_item = item["item_ringkas"].replace(",", " |")
        baris.append(
            f"{item['no']},{item['pembeli']},{daftar_item},"
            f"{item['total_awal']},{item['diskon']},{item['total_akhir']}"
        )
    return "\n".join(baris)


def tampilkan_data():
    st.subheader("📊 Data Obat Apotek")
    daftar_obat = st.session_state.daftar_obat

    if daftar_obat:
        st.write("Daftar seluruh data obat:")
        st.dataframe(daftar_obat, use_container_width=True, hide_index=True)
        st.metric("Jumlah Jenis Obat", len(daftar_obat))
        total_stok = sum(obat["stok"] for obat in daftar_obat)
        st.metric("Total Stok Obat", total_stok)
    else:
        st.warning("Belum ada data obat.")