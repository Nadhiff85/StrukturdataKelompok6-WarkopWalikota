# ==============================================================================
# PROYEK AKHIR KELOMPOK — MATA KULIAH STRUKTUR DATA (PYTHON)
# Studi Kasus : Sistem Kasir & Manajemen Antrean Dapur "Warkop Walikota"
# Kelompok    : Kelompok 6 (Tim 2 Anggota)
# Nama File   : warkop_walikota_kelompok_6.py
# ==============================================================================
# PEMBAGIAN MODUL ANGGOTA (BEBAN KODE SEIMBANG ~50% : 50%):
#   1. Anggota 1 — Nadhif (Front-Office, Katalog, Statistik & Undo)
#      - Modul 1  : Singly Linked List Katalog Menu & Stok
#                   (Wajib Kelompok 6: method nadhif_total_aset())
#                   + Restock, Ubah Harga, Filter Kategori, Cek Stok Menipis,
#                     dan Statistik Katalog (Termurah/Termahal/Total Aset)
#      - Modul 3A : Stack Manual Fitur Undo Item (push / pop / peek / top /
#                   ringkasan pra-checkout / ekspor / batalkan semua)
#      - Helper   : Format Rupiah, Validasi Input & Alur CLI Front-Office
#      - Prefix   : Nadhif / nadhif_
#
#   2. Anggota 2 — Rezky (Dapur, Riwayat & Laporan)
#      - Modul 2  : Deque / Double-Ended Queue Antrean Dapur (head & tail)
#                   (Wajib Kelompok 6: <= 2 item masuk depan, > 2 masuk belakang)
#      - Modul 3B : Doubly Linked List Riwayat Struk Lunas (prev & next)
#      - Modul 4  : Shell Sort Manual (Menu Harga Termurah & Omzet Terbesar)
#                   + File I/O laporan_warkop_walikota.txt saat TUTUP KASIR
#      - Prefix   : Rezky / rezky_
#
# KEPATUHAN BATASAN SINTAKS:
#   - Tanpa baris pustaka eksternal maupun bawaan (NOL baris impor)
#   - Tanpa fungsi pengurutan instan Python
#   - Tanpa dict, set, deque, queue, maupun pop(0)
#   - Seluruh ADT dibangun manual menggunakan class & pointer antar-Node
# ==============================================================================


# ==============================================================================
# FUNGSI BANTU FORMAT & INPUT CLI — ANGGOTA 1: NADHIF
# ==============================================================================

def nadhif_format_rupiah(nominal):
    """Memformat angka bulat menjadi string Rupiah tanpa library eksternal."""
    negatif = nominal < 0
    angka = -nominal if negatif else nominal
    teks = str(angka)
    hasil = ""
    hitung = 0
    i = len(teks) - 1
    while i >= 0:
        if hitung > 0 and hitung % 3 == 0:
            hasil = "." + hasil
        hasil = teks[i] + hasil
        hitung = hitung + 1
        i = i - 1
    if negatif:
        return "-Rp " + hasil
    return "Rp " + hasil


def nadhif_baca_integer(pesan, minimal=None, maksimal=None):
    """Meminta input bilangan bulat valid dari pengguna."""
    while True:
        mentah = input(pesan).strip()
        if mentah == "":
            print("[PERINGATAN] Input tidak boleh kosong.")
            continue
        valid = True
        idx = 0
        if mentah[0] == "-":
            if len(mentah) == 1:
                valid = False
            idx = 1
        while idx < len(mentah) and valid:
            if mentah[idx] < "0" or mentah[idx] > "9":
                valid = False
            idx = idx + 1
        if not valid:
            print("[PERINGATAN] Harap masukkan angka bulat yang valid.")
            continue
        nilai = int(mentah)
        if minimal is not None and nilai < minimal:
            print(f"[PERINGATAN] Nilai minimal adalah {minimal}.")
            continue
        if maksimal is not None and nilai > maksimal:
            print(f"[PERINGATAN] Nilai maksimal adalah {maksimal}.")
            continue
        return nilai


def nadhif_baca_teks_wajib(pesan):
    """Meminta input teks non-kosong dari pengguna."""
    while True:
        nilai = input(pesan).strip()
        if nilai == "":
            print("[PERINGATAN] Input tidak boleh kosong.")
            continue
        return nilai


def nadhif_pilih_kategori():
    """Meminta pilihan kategori menu: Minuman atau Makanan."""
    while True:
        print("Pilih Kategori: [1] Minuman  [2] Makanan")
        pilih = input("Pilihan kategori (1/2): ").strip()
        if pilih == "1":
            return "Minuman"
        if pilih == "2":
            return "Makanan"
        print("[PERINGATAN] Pilihan tidak valid. Ketik 1 atau 2.")


# ==============================================================================
# MODUL 1 & MODUL 3A — ANGGOTA 1: NADHIF
# Singly Linked List Katalog Menu (+ total_aset) + Stack Manual Fitur Undo
# ==============================================================================

class NadhifMenuNode:
    """Node untuk Singly Linked List Katalog Menu (pointer next)."""

    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None


class NadhifMenuLinkedList:
    """Singly Linked List katalog menu & manajemen stok real-time (Nadhif)."""

    def __init__(self):
        self.head = None
        self.tail = None

    def nadhif_inisialisasi_menu_awal(self):
        """Memuat 4 data master menu awal sesuai instruksi tugas."""
        self.nadhif_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10, tampilkan_info=False)
        self.nadhif_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8, tampilkan_info=False)
        self.nadhif_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5, tampilkan_info=False)
        self.nadhif_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12, tampilkan_info=False)

    def nadhif_cari_menu(self, kode):
        """Mencari node menu berdasarkan kode dengan traversal head -> next."""
        curr = self.head
        while curr is not None:
            if curr.kode == kode:
                return curr
            curr = curr.next
        return None

    def nadhif_tambah_menu(self, kode, nama, kategori, harga, stok, tampilkan_info=True):
        """Menambahkan node menu baru ke akhir (tail) Singly Linked List."""
        if self.nadhif_cari_menu(kode) is not None:
            if tampilkan_info:
                print(f"[GAGAL] Kode menu {kode} sudah ada di katalog.")
            return False

        node_baru = NadhifMenuNode(kode, nama, kategori, harga, stok)

        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
            if tampilkan_info:
                print(f"[POINTER] head & tail -> Node({kode}: {nama})")
        else:
            tail_lama = self.tail
            tail_lama.next = node_baru
            self.tail = node_baru
            if tampilkan_info:
                print(f"[POINTER] Node({tail_lama.kode}).next -> Node({kode}: {nama}) -> None | tail -> Node({kode})")

        if tampilkan_info:
            print(f"[OK] Menu '{nama}' berhasil ditambahkan ke katalog.")
        return True

    def nadhif_kurangi_stok(self, kode, jumlah):
        """Mengurangi stok node menu secara real-time saat item diinput ke pesanan."""
        node = self.nadhif_cari_menu(kode)
        if node is None:
            print(f"[GAGAL] Menu dengan kode {kode} tidak ditemukan.")
            return None
        if jumlah <= 0:
            print("[GAGAL] Jumlah porsi harus lebih dari 0.")
            return None
        if node.stok < jumlah:
            print(f"[GAGAL] Stok '{node.nama}' tidak cukup (sisa stok: {node.stok} porsi).")
            return None

        node.stok = node.stok - jumlah
        print(f"[STOK] '{node.nama}' berkurang {jumlah} porsi -> sisa stok: {node.stok} porsi.")
        return node

    def nadhif_kembalikan_stok(self, kode, jumlah):
        """Mengembalikan stok node menu saat item dibatalkan (Undo / batal pesan)."""
        node = self.nadhif_cari_menu(kode)
        if node is None or jumlah <= 0:
            print(f"[GAGAL] Gagal mengembalikan stok kode menu {kode}.")
            return False

        node.stok = node.stok + jumlah
        print(f"[STOK] Undo berhasil: stok '{node.nama}' kembali +{jumlah} -> {node.stok} porsi.")
        return True

    def nadhif_total_aset(self, tampilkan_detail=False):
        """
        [FITUR WAJIB KELOMPOK 6 — MODUL 1]
        Menghitung total nilai aset stok seluruh node (harga * stok)
        melalui traversal manual Singly Linked List.
        """
        total = 0
        curr = self.head

        if tampilkan_detail:
            print("\n" + "=" * 72)
            print("RINCIAN TOTAL NILAI ASET STOK (SINGLY LINKED LIST - NADHIF)")
            print("=" * 72)
            if curr is None:
                print("  (Katalog menu kosong)")
                print("=" * 72)
                return 0
            print(f"{'Kode':<6} | {'Nama Menu':<26} | {'Harga':>10} | {'Stok':>5} | {'Nilai Aset':>13}")
            print("-" * 72)

        # [LIVE-EDIT NADHIF — Diedit oleh Rezky saat Demo]
        # Ubah None menjadi "Minuman" atau "Makanan" untuk menghitung aset kategori tertentu saja.
        filter_kategori = None

        while curr is not None:
            if filter_kategori is None or curr.kategori == filter_kategori:
                nilai_node = curr.harga * curr.stok
                total = total + nilai_node
                if tampilkan_detail:
                    print(
                        f"{curr.kode:<6} | {curr.nama:<26} | {nadhif_format_rupiah(curr.harga):>10} | "
                        f"{curr.stok:>5} | {nadhif_format_rupiah(nilai_node):>13}"
                    )
            curr = curr.next

        if tampilkan_detail:
            print("-" * 72)
            print(f"TOTAL NILAI ASET STOK : {nadhif_format_rupiah(total)}")
            print("=" * 72)

        return total

    def nadhif_hitung_jumlah_menu(self):
        """Menghitung total node menu di dalam Singly Linked List."""
        hitung = 0
        curr = self.head
        while curr is not None:
            hitung = hitung + 1
            curr = curr.next
        return hitung

    def nadhif_tampilkan_katalog(self):
        """Menampilkan seluruh node katalog menu dan rantai pointer next."""
        print("\n" + "=" * 72)
        print("KATALOG MENU WARKOP WALIKOTA (SINGLY LINKED LIST - NADHIF)")
        print("=" * 72)

        if self.head is None:
            print("  (Katalog menu kosong)")
            print("=" * 72)
            return

        print(f"{'Kode':<6} | {'Nama Menu':<26} | {'Kategori':<10} | {'Harga':>10} | {'Stok':>9}")
        print("-" * 72)

        curr = self.head
        rantai = "head"
        while curr is not None:
            status_stok = f"{curr.stok} porsi" if curr.stok > 0 else "HABIS (0)"
            print(
                f"{curr.kode:<6} | {curr.nama:<26} | {curr.kategori:<10} | "
                f"{nadhif_format_rupiah(curr.harga):>10} | {status_stok:>9}"
            )
            rantai = rantai + f" -> [{curr.kode}|stok:{curr.stok}]"
            curr = curr.next

        rantai = rantai + " -> None"
        print("-" * 72)
        print(f"Rantai Pointer: {rantai}")
        print("=" * 72)

    def nadhif_restock_menu(self, kode, tambahan):
        """Menambah stok pada node menu tertentu melalui pencarian Linked List."""
        node = self.nadhif_cari_menu(kode)
        if node is None:
            print(f"[GAGAL] Menu dengan kode {kode} tidak ditemukan.")
            return None
        if tambahan <= 0:
            print("[GAGAL] Jumlah tambahan stok harus lebih dari 0.")
            return None

        stok_lama = node.stok
        node.stok = node.stok + tambahan
        print(
            f"[STOK] Restock '{node.nama}' [{node.kode}] "
            f"+{tambahan} porsi ({stok_lama} -> {node.stok} porsi)."
        )
        return node

    def nadhif_ubah_harga_menu(self, kode, harga_baru):
        """Memperbarui harga satuan pada node menu di Singly Linked List."""
        node = self.nadhif_cari_menu(kode)
        if node is None:
            print(f"[GAGAL] Menu dengan kode {kode} tidak ditemukan.")
            return None
        if harga_baru <= 0:
            print("[GAGAL] Harga baru harus lebih dari Rp 0.")
            return None

        harga_lama = node.harga
        node.harga = harga_baru
        print(
            f"[HARGA] '{node.nama}' [{node.kode}] diubah dari "
            f"{nadhif_format_rupiah(harga_lama)} -> {nadhif_format_rupiah(harga_baru)}."
        )
        return node

    def nadhif_filter_kategori(self, kategori):
        """Menampilkan node menu berdasarkan kategori lewat traversal head -> next."""
        print("\n" + "=" * 72)
        print(f"FILTER KATALOG KATEGORI: {kategori.upper()} (SLL - NADHIF)")
        print("=" * 72)

        curr = self.head
        jumlah_cocok = 0
        total_aset_kategori = 0
        total_stok_kategori = 0

        print(f"{'Kode':<6} | {'Nama Menu':<26} | {'Harga':>10} | {'Stok':>6} | {'Nilai Aset':>13}")
        print("-" * 72)

        while curr is not None:
            if curr.kategori == kategori:
                nilai_node = curr.harga * curr.stok
                total_aset_kategori = total_aset_kategori + nilai_node
                total_stok_kategori = total_stok_kategori + curr.stok
                jumlah_cocok = jumlah_cocok + 1
                print(
                    f"{curr.kode:<6} | {curr.nama:<26} | {nadhif_format_rupiah(curr.harga):>10} | "
                    f"{curr.stok:>6} | {nadhif_format_rupiah(nilai_node):>13}"
                )
            curr = curr.next

        print("-" * 72)
        if jumlah_cocok == 0:
            print(f"  (Tidak ada menu dengan kategori '{kategori}')")
        else:
            print(
                f"Ditemukan: {jumlah_cocok} menu | Total Stok: {total_stok_kategori} porsi | "
                f"Subtotal Aset: {nadhif_format_rupiah(total_aset_kategori)}"
            )
        print("=" * 72)
        return jumlah_cocok

    def nadhif_cek_stok_menipis(self, batas=5):
        """Mendeteksi seluruh node menu dengan stok <= batas (peringatan restock)."""
        print("\n" + "=" * 72)
        print(f"PERINGATAN STOK MENIPIS (STOK <= {batas} PORSI - NADHIF)")
        print("=" * 72)

        if self.head is None:
            print("  (Katalog menu kosong)")
            print("=" * 72)
            return 0

        curr = self.head
        jumlah_menipis = 0
        print(f"{'Kode':<6} | {'Nama Menu':<26} | {'Kategori':<10} | {'Stok':>5} | {'Status':<10}")
        print("-" * 72)

        while curr is not None:
            if curr.stok <= batas:
                status = "HABIS" if curr.stok == 0 else "MENIPIS"
                print(
                    f"{curr.kode:<6} | {curr.nama:<26} | {curr.kategori:<10} | "
                    f"{curr.stok:>5} | {status:<10}"
                )
                jumlah_menipis = jumlah_menipis + 1
            curr = curr.next

        print("-" * 72)
        if jumlah_menipis == 0:
            print(f"[OK] Seluruh stok menu aman (di atas {batas} porsi).")
        else:
            print(f"[PERINGATAN] Terdapat {jumlah_menipis} menu yang perlu segera di-restock.")
        print("=" * 72)
        return jumlah_menipis

    def nadhif_statistik_katalog(self):
        """Menghitung statistik katalog menu secara manual melalui traversal SLL."""
        print("\n" + "=" * 72)
        print("STATISTIK KATALOG MENU (TRAVERSAL MANUAL SLL - NADHIF)")
        print("=" * 72)

        if self.head is None:
            print("  (Katalog menu kosong)")
            print("=" * 72)
            return

        total_menu = 0
        jml_minuman = 0
        jml_makanan = 0
        total_stok = 0
        total_aset = 0
        node_termurah = self.head
        node_termahal = self.head

        curr = self.head
        while curr is not None:
            total_menu = total_menu + 1
            if curr.kategori == "Minuman":
                jml_minuman = jml_minuman + 1
            elif curr.kategori == "Makanan":
                jml_makanan = jml_makanan + 1

            total_stok = total_stok + curr.stok
            total_aset = total_aset + (curr.harga * curr.stok)

            if curr.harga < node_termurah.harga:
                node_termurah = curr
            if curr.harga > node_termahal.harga:
                node_termahal = curr

            curr = curr.next

        rata_harga = total_aset // total_stok if total_stok > 0 else 0
        print(f"Total Jenis Menu          : {total_menu} menu")
        print(f"  - Kategori Minuman      : {jml_minuman} menu")
        print(f"  - Kategori Makanan      : {jml_makanan} menu")
        print(f"Total Seluruh Porsi Stok  : {total_stok} porsi")
        print(f"Menu Harga Termurah       : [{node_termurah.kode}] {node_termurah.nama} ({nadhif_format_rupiah(node_termurah.harga)})")
        print(f"Menu Harga Termahal       : [{node_termahal.kode}] {node_termahal.nama} ({nadhif_format_rupiah(node_termahal.harga)})")
        print(f"Rata-rata Nilai per Porsi : {nadhif_format_rupiah(rata_harga)}")
        print(f"Total Nilai Aset Stok     : {nadhif_format_rupiah(total_aset)}")
        print("=" * 72)

