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


class NadhifUndoNode:
    """Node Stack manual untuk menyimpan satu baris item pesanan yang diinput."""

    def __init__(self, kode_menu, nama_menu, kategori, harga_satuan, jumlah):
        self.kode_menu = kode_menu
        self.nama_menu = nama_menu
        self.kategori = kategori
        self.harga_satuan = harga_satuan
        self.jumlah = jumlah
        self.subtotal = harga_satuan * jumlah
        self.next = None


class NadhifUndoStack:
    """Stack manual (LIFO) berbasis Linked List menggunakan pointer top (Nadhif)."""

    def __init__(self):
        self.top = None
        self.size = 0

    def nadhif_is_empty(self):
        """Memeriksa apakah stack pesanan aktif kosong."""
        return self.top is None

    def nadhif_push_item(self, katalog, kode_menu, jumlah):
        """
        Memvalidasi stok, mengurangi stok di katalog secara real-time,
        lalu mendorong item ke puncak Stack (push).
        """
        menu = katalog.nadhif_kurangi_stok(kode_menu, jumlah)
        if menu is None:
            return False, "Item gagal ditambahkan ke pesanan."

        node_baru = NadhifUndoNode(
            menu.kode, menu.nama, menu.kategori, menu.harga, jumlah
        )
        node_lama = self.top
        node_baru.next = node_lama
        self.top = node_baru
        self.size = self.size + 1

        label_lama = f"Node({node_lama.kode_menu})" if node_lama is not None else "None"
        print(
            f"[POINTER STACK] Push Node({menu.kode}: {menu.nama} x{jumlah}) | "
            f"node_baru.next -> {label_lama} | top -> Node({menu.kode})"
        )
        return True, (
            f"Berhasil tambah: {menu.nama} x{jumlah} "
            f"({nadhif_format_rupiah(node_baru.subtotal)})."
        )

    def nadhif_pop_undo(self, katalog):
        """
        Mengambil dan menghapus item paling atas (top) untuk fitur Undo
        serta mengembalikan stoknya ke katalog menu.
        """
        if self.nadhif_is_empty():
            print("[INFO] Stack pesanan kosong, tidak ada item yang bisa di-Undo.")
            return None

        node_keluar = self.top
        self.top = self.top.next
        node_keluar.next = None
        self.size = self.size - 1

        label_baru = f"Node({self.top.kode_menu})" if self.top is not None else "None"
        print(
            f"[POINTER STACK] Pop Node({node_keluar.kode_menu}: {node_keluar.nama_menu} "
            f"x{node_keluar.jumlah}) | top bergeser ke {label_baru}"
        )
        katalog.nadhif_kembalikan_stok(node_keluar.kode_menu, node_keluar.jumlah)
        return node_keluar

    def nadhif_peek(self):
        """Melihat item paling atas tanpa menghapusnya."""
        return self.top

    def nadhif_hitung_total_porsi(self):
        """Menghitung total seluruh porsi item di dalam Stack."""
        total_porsi = 0
        curr = self.top
        while curr is not None:
            total_porsi = total_porsi + curr.jumlah
            curr = curr.next
        return total_porsi

    def nadhif_hitung_total_harga(self):
        """Menghitung total harga seluruh item di dalam Stack."""
        total = 0
        curr = self.top
        while curr is not None:
            total = total + curr.subtotal
            curr = curr.next
        return total

    def nadhif_tampilkan_keranjang(self):
        """Menampilkan isi pesanan aktif dari puncak Stack (top) ke bawah."""
        print("\n" + "=" * 68)
        print("PESANAN AKTIF / KERANJANG (STACK LIFO - NADHIF)")
        print("=" * 68)

        if self.nadhif_is_empty():
            print("  (Belum ada item pada pesanan aktif)")
            print("=" * 68)
            return

        curr = self.top
        posisi = 1
        rantai = "top"
        while curr is not None:
            penanda = " <-- TOP (terakhir diinput)" if posisi == 1 else ""
            print(
                f"  {posisi}. [{curr.kode_menu}] {curr.nama_menu} ({curr.kategori}) "
                f"x{curr.jumlah} = {nadhif_format_rupiah(curr.subtotal)}{penanda}"
            )
            rantai = rantai + f" -> [{curr.kode_menu} x{curr.jumlah}]"
            curr = curr.next
            posisi = posisi + 1

        rantai = rantai + " -> None"
        total_porsi = self.nadhif_hitung_total_porsi()
        total_harga = nadhif_format_rupiah(self.nadhif_hitung_total_harga())
        print("-" * 68)
        print(f"Total Porsi : {total_porsi} porsi | Total Tagihan: {total_harga}")
        print(f"Pointer     : {rantai}")
        print("=" * 68)

    def nadhif_ekspor_dan_kosongkan(self):
        """
        Mengonversi isi Stack menjadi Singly Linked List RezkyItemNode
        dalam urutan input asli, lalu mengosongkan Stack.
        """
        head_item = None
        while self.top is not None:
            node_stack = self.top
            self.top = self.top.next
            node_stack.next = None
            item_baru = RezkyItemNode(
                node_stack.kode_menu,
                node_stack.nama_menu,
                node_stack.kategori,
                node_stack.harga_satuan,
                node_stack.jumlah,
            )
            item_baru.next = head_item
            head_item = item_baru
        self.size = 0
        print("[POINTER STACK] Seluruh item diekspor ke pesanan & Stack dikosongkan (top -> None)")
        return head_item

    def nadhif_batalkan_semua(self, katalog):
        """Membatalkan seluruh item dalam Stack dan mengembalikan semua stok."""
        jumlah_batal = 0
        while not self.nadhif_is_empty():
            self.nadhif_pop_undo(katalog)
            jumlah_batal = jumlah_batal + 1
        return jumlah_batal

    def nadhif_hitung_jumlah_baris(self):
        """Menghitung jumlah baris node di dalam Stack melalui traversal top -> next."""
        jumlah = 0
        curr = self.top
        while curr is not None:
            jumlah = jumlah + 1
            curr = curr.next
        return jumlah

    def nadhif_tampilkan_top(self):
        """Menampilkan detail item paling atas (top) yang akan dibatalkan saat Undo."""
        print("\n--- ITEM TERATAS STACK (PEEK TOP - NADHIF) ---")
        if self.nadhif_is_empty():
            print("  (Stack kosong — top = None)")
            return None

        t = self.top
        label_next = f"Node({t.next.kode_menu})" if t.next is not None else "None"
        print(f"  Menu      : [{t.kode_menu}] {t.nama_menu} ({t.kategori})")
        print(f"  Jumlah    : {t.jumlah} porsi x {nadhif_format_rupiah(t.harga_satuan)}")
        print(f"  Subtotal  : {nadhif_format_rupiah(t.subtotal)}")
        print(f"  Pointer   : top -> [{t.kode_menu}] -> {label_next}")
        print("  Info      : Item inilah yang akan di-Pop jika memilih Undo.")
        return t

    def nadhif_ringkasan_checkout(self, batas_deque_depan=2):
        """Menampilkan ringkasan pra-checkout termasuk estimasi jalur Deque dapur."""
        jumlah_baris = self.nadhif_hitung_jumlah_baris()
        total_porsi = self.nadhif_hitung_total_porsi()
        total_harga = self.nadhif_hitung_total_harga()
        if total_porsi <= batas_deque_depan:
            estimasi_jalur = f"DEQUE DEPAN (<= {batas_deque_depan} item)"
        else:
            estimasi_jalur = f"DEQUE BELAKANG (> {batas_deque_depan} item)"

        print("\n--- RINGKASAN PRA-CHECKOUT (STACK -> DEQUE) ---")
        print(f"  Jumlah Baris Item  : {jumlah_baris} baris (size={self.size})")
        print(f"  Total Porsi        : {total_porsi} porsi")
        print(f"  Estimasi Antrean   : {estimasi_jalur}")
        print(f"  Total Tagihan      : {nadhif_format_rupiah(total_harga)}")
        print("-" * 47)


# ==============================================================================
# MODUL 2 & MODUL 3B — ANGGOTA 2: REZKY
# Deque Antrean Dapur (head & tail) + Doubly Linked List Riwayat Struk
# ==============================================================================

class RezkyItemNode:
    """Node Linked List untuk menyimpan rincian item dalam satu pesanan/struk."""

    def __init__(self, kode_menu, nama_menu, kategori, harga_satuan, jumlah):
        self.kode_menu = kode_menu
        self.nama_menu = nama_menu
        self.kategori = kategori
        self.harga_satuan = harga_satuan
        self.jumlah = jumlah
        self.subtotal = harga_satuan * jumlah
        self.next = None


class RezkyPesanan:
    """Objek data transaksi pesanan pelanggan."""

    def __init__(self, nomor_struk, nama_pelanggan, items_head, total_porsi, total_harga):
        self.nomor_struk = nomor_struk
        self.nama_pelanggan = nama_pelanggan
        self.items_head = items_head
        self.total_porsi = total_porsi
        self.total_harga = total_harga
        self.status_dapur = "Menunggu di Dapur"
        self.keterangan_antrean = "Deque"


class RezkyDequeNode:
    """Node Doubly Linked untuk Deque (Double-Ended Queue) Antrean Dapur."""

    def __init__(self, pesanan):
        self.pesanan = pesanan
        self.prev = None
        self.next = None


class RezkyAntreanDapur:
    """
    [MODUL 2 — KELOMPOK 6]
    Deque (Double-Ended Queue) manual berbasis pointer head & tail (prev & next).
    Aturan Kelompok 6:
    - Pesanan <= 2 item/porsi otomatis masuk depan (head).
    - Pesanan > 2 item/porsi otomatis masuk belakang (tail).
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0
        self.batas_deque_depan = 2

    def rezky_is_empty(self):
        """Memeriksa apakah Deque antrean dapur kosong."""
        return self.head is None

    def rezky_enqueue_depan(self, pesanan):
        """Menambahkan pesanan ke ujung depan (head) Deque."""
        node_baru = RezkyDequeNode(pesanan)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
            print(
                f"[POINTER DEQUE] Antrean kosong -> head & tail menunjuk "
                f"Struk #{pesanan.nomor_struk} ({pesanan.nama_pelanggan})"
            )
        else:
            head_lama = self.head
            node_baru.next = head_lama
            head_lama.prev = node_baru
            self.head = node_baru
            print(
                f"[POINTER DEQUE - DEPAN] Struk #{pesanan.nomor_struk} "
                f"({pesanan.total_porsi} porsi <= {self.batas_deque_depan}) masuk DEPAN | "
                f"node_baru.next -> #{head_lama.pesanan.nomor_struk} | "
                f"#{head_lama.pesanan.nomor_struk}.prev -> #{pesanan.nomor_struk} | "
                f"head -> #{pesanan.nomor_struk} | tail tetap -> #{self.tail.pesanan.nomor_struk}"
            )
        self.count = self.count + 1

    def rezky_enqueue_belakang(self, pesanan):
        """Menambahkan pesanan ke ujung belakang (tail) Deque."""
        node_baru = RezkyDequeNode(pesanan)
        if self.tail is None:
            self.head = node_baru
            self.tail = node_baru
            print(
                f"[POINTER DEQUE] Antrean kosong -> head & tail menunjuk "
                f"Struk #{pesanan.nomor_struk} ({pesanan.nama_pelanggan})"
            )
        else:
            tail_lama = self.tail
            node_baru.prev = tail_lama
            tail_lama.next = node_baru
            self.tail = node_baru
            print(
                f"[POINTER DEQUE - BELAKANG] Struk #{pesanan.nomor_struk} "
                f"({pesanan.total_porsi} porsi > {self.batas_deque_depan}) masuk BELAKANG | "
                f"#{tail_lama.pesanan.nomor_struk}.next -> #{pesanan.nomor_struk} | "
                f"node_baru.prev -> #{tail_lama.pesanan.nomor_struk} | "
                f"tail -> #{pesanan.nomor_struk}"
            )
        self.count = self.count + 1

    def rezky_enqueue(self, pesanan):
        """
        [FITUR WAJIB KELOMPOK 6 — MODUL 2]
        Pesanan <= 2 item (total_porsi <= 2) masuk depan; lainnya masuk belakang.
        """
        if pesanan.total_porsi <= self.batas_deque_depan:
            pesanan.keterangan_antrean = f"DEQUE DEPAN (<= {self.batas_deque_depan} item)"
            self.rezky_enqueue_depan(pesanan)
        else:
            pesanan.keterangan_antrean = f"DEQUE BELAKANG (> {self.batas_deque_depan} item)"
            self.rezky_enqueue_belakang(pesanan)

        print(
            f"[OK] Pesanan Struk #{pesanan.nomor_struk} a.n. {pesanan.nama_pelanggan} "
            f"masuk antrean [{pesanan.keterangan_antrean}]."
        )

    def rezky_dequeue(self):
        """Memproses dan mengeluarkan pesanan terdepan (head) dari Deque."""
        if self.head is None:
            print("[INFO] Antrean dapur kosong, tidak ada pesanan untuk diproses.")
            return None

        node_keluar = self.head
        self.head = self.head.next
        if self.head is None:
            self.tail = None
            print(
                f"[POINTER DEQUE] Dequeue Struk #{node_keluar.pesanan.nomor_struk} -> "
                f"antrean kosong (head = None, tail = None)"
            )
        else:
            self.head.prev = None
            print(
                f"[POINTER DEQUE] Dequeue Struk #{node_keluar.pesanan.nomor_struk} -> "
                f"head bergeser ke #{self.head.pesanan.nomor_struk} (prev = None) | "
                f"tail -> #{self.tail.pesanan.nomor_struk}"
            )

        node_keluar.prev = None
        node_keluar.next = None
        self.count = self.count - 1
        node_keluar.pesanan.status_dapur = "Selesai Disajikan"
        return node_keluar.pesanan

    def rezky_peek(self):
        """Melihat pesanan paling depan (head) Deque tanpa mengeluarkannya."""
        print("\n--- PESANAN TERDEPAN ANTREAN DAPUR (PEEK DEQUE) ---")
        if self.head is None:
            print("  (Antrean dapur kosong)")
            return None

        p = self.head.pesanan
        print(f"  No. Struk : #{p.nomor_struk} [{p.keterangan_antrean}]")
        print(f"  Pelanggan : {p.nama_pelanggan}")
        print(f"  Total     : {p.total_porsi} porsi | {nadhif_format_rupiah(p.total_harga)}")
        print(f"  Status    : {p.status_dapur}")
        item_curr = p.items_head
        while item_curr is not None:
            print(
                f"    - {item_curr.nama_menu} x{item_curr.jumlah} "
                f"({nadhif_format_rupiah(item_curr.subtotal)})"
            )
            item_curr = item_curr.next
        return p

    def rezky_tampilkan_antrean(self):
        """Menampilkan seluruh antrean Deque dari head hingga tail."""
        print("\n" + "=" * 72)
        print(
            f"ANTREAN DAPUR (DEQUE <= {self.batas_deque_depan} ITEM DEPAN, "
            f"> {self.batas_deque_depan} BELAKANG - REZKY)"
        )
        print("=" * 72)

        if self.head is None:
            print("  (Antrean dapur sedang kosong)")
            print("=" * 72)
            return

        curr = self.head
        posisi = 1
        rantai = "head"
        while curr is not None:
            p = curr.pesanan
            tanda = ""
            if curr is self.head and curr is self.tail:
                tanda = "  <-- HEAD & TAIL"
            elif curr is self.head:
                tanda = "  <-- HEAD"
            elif curr is self.tail:
                tanda = "  <-- TAIL"

            print(
                f"  {posisi}. Struk #{p.nomor_struk} | {p.nama_pelanggan:<15} | "
                f"{p.total_porsi:>2} porsi | {nadhif_format_rupiah(p.total_harga):>10} | "
                f"[{p.keterangan_antrean}]{tanda}"
            )
            item_curr = p.items_head
            while item_curr is not None:
                print(f"       - {item_curr.nama_menu} x{item_curr.jumlah}")
                item_curr = item_curr.next

            rantai = rantai + f" <-> [#{p.nomor_struk}|{p.total_porsi}p]"
            curr = curr.next
            posisi = posisi + 1

        rantai = rantai + " -> None"
        print("-" * 72)
        print(f"Pointer Deque : {rantai}")
        print("=" * 72)


class RezkyStrukNode:
    """Node untuk Doubly Linked List Riwayat Struk Lunas (pointer prev & next)."""

    def __init__(self, pesanan, uang_bayar, kembalian):
        self.pesanan = pesanan
        self.uang_bayar = uang_bayar
        self.kembalian = kembalian
        self.prev = None
        self.next = None


class RezkyRiwayatStrukDLL:
    """Doubly Linked List untuk menyimpan & menavigasi riwayat struk lunas (Rezky)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.count = 0

    def rezky_is_empty(self):
        """Memeriksa apakah riwayat struk masih kosong."""
        return self.head is None

    def rezky_tambah_struk(self, pesanan, uang_bayar, kembalian):
        """Menyisipkan struk baru di akhir Doubly Linked List (mengatur prev & next)."""
        node_baru = RezkyStrukNode(pesanan, uang_bayar, kembalian)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
            print(
                f"[POINTER DLL] Struk pertama: head & tail -> #{pesanan.nomor_struk} "
                f"(prev=None, next=None)"
            )
        else:
            tail_lama = self.tail
            tail_lama.next = node_baru
            node_baru.prev = tail_lama
            self.tail = node_baru
            print(
                f"[POINTER DLL] #{tail_lama.pesanan.nomor_struk}.next -> #{pesanan.nomor_struk} | "
                f"#{pesanan.nomor_struk}.prev -> #{tail_lama.pesanan.nomor_struk} | "
                f"tail -> #{pesanan.nomor_struk}"
            )

        self.current = node_baru
        self.count = self.count + 1
        return node_baru

    def rezky_maju(self):
        """Menggeser pointer current maju (current = current.next)."""
        if self.current is None:
            return False, "Belum ada struk tersimpan."
        if self.current.next is None:
            return False, "Sudah berada di struk paling akhir (next == None)."
        self.current = self.current.next
        print(f"[POINTER DLL] Geser maju -> current = #{self.current.pesanan.nomor_struk}")
        return True, f"Berhasil pindah ke struk #{self.current.pesanan.nomor_struk}."

    def rezky_mundur(self):
        """Menggeser pointer current mundur (current = current.prev)."""
        if self.current is None:
            return False, "Belum ada struk tersimpan."
        if self.current.prev is None:
            return False, "Sudah berada di struk paling awal (prev == None)."
        self.current = self.current.prev
        print(f"[POINTER DLL] Geser mundur -> current = #{self.current.pesanan.nomor_struk}")
        return True, f"Berhasil pindah ke struk #{self.current.pesanan.nomor_struk}."

    def rezky_ke_awal(self):
        """Memindahkan pointer current ke head (struk pertama)."""
        if self.head is None:
            return False
        self.current = self.head
        print(f"[POINTER DLL] Lompat ke head -> current = #{self.current.pesanan.nomor_struk}")
        return True

    def rezky_ke_akhir(self):
        """Memindahkan pointer current ke tail (struk terakhir)."""
        if self.tail is None:
            return False
        self.current = self.tail
        print(f"[POINTER DLL] Lompat ke tail -> current = #{self.current.pesanan.nomor_struk}")
        return True

    def rezky_tampilkan_struk_aktif(self):
        """Menampilkan detail 1 node struk aktif beserta tautan prev dan next."""
        if self.current is None:
            print("\n[INFO] Belum ada riwayat struk lunas.")
            return

        node = self.current
        p = node.pesanan
        posisi_ke = 1
        cek = self.head
        while cek is not None and cek != node:
            posisi_ke = posisi_ke + 1
            cek = cek.next

        prev_label = f"#{node.prev.pesanan.nomor_struk}" if node.prev is not None else "None"
        next_label = f"#{node.next.pesanan.nomor_struk}" if node.next is not None else "None"

        print("\n" + "-" * 62)
        print(f"STRUK LUNAS WARKOP WALIKOTA ({posisi_ke} dari {self.count})")
        print(f"No. Struk   : #{p.nomor_struk}")
        print(f"Pelanggan   : {p.nama_pelanggan}")
        print(f"Jalur Dapur : {p.keterangan_antrean}")
        print(f"Status      : {p.status_dapur}")
        print(f"Pointer DLL : prev <- {prev_label} | [#{p.nomor_struk}] | {next_label} -> next")
        print("-" * 62)
        item = p.items_head
        while item is not None:
            print(
                f"  - [{item.kode_menu}] {item.nama_menu:<24} x{item.jumlah:<2} = "
                f"{nadhif_format_rupiah(item.subtotal):>12}"
            )
            item = item.next
        print("-" * 62)
        print(f"Total Porsi : {p.total_porsi} porsi | Total Harga: {nadhif_format_rupiah(p.total_harga)}")
        print(f"Uang Bayar  : {nadhif_format_rupiah(node.uang_bayar)} | Kembalian: {nadhif_format_rupiah(node.kembalian)}")
        print("-" * 62)

    def rezky_tampilkan_ringkasan(self):
        """Menampilkan seluruh daftar ringkas struk dari head ke tail."""
        print("\n--- DAFTAR RINGKAS RIWAYAT STRUK (HEAD -> TAIL) ---")
        if self.head is None:
            print("  (Belum ada struk tersimpan)")
            return
        curr = self.head
        nomor = 1
        while curr is not None:
            p = curr.pesanan
            penanda = " <-- AKTIF" if curr == self.current else ""
            print(
                f"  {nomor}. Struk #{p.nomor_struk} | {p.nama_pelanggan} | "
                f"{p.total_porsi} porsi | {nadhif_format_rupiah(p.total_harga)} | "
                f"{p.status_dapur}{penanda}"
            )
            curr = curr.next
            nomor = nomor + 1

    def rezky_navigasi_riwayat(self):
        """Navigasi interaktif maju (next) dan mundur (prev) pada Doubly Linked List."""
        if self.head is None:
            print("\n[INFO] Belum ada riwayat struk lunas.")
            return

        if self.current is None:
            self.current = self.tail

        while True:
            self.rezky_tampilkan_struk_aktif()
            print(
                "Navigasi DLL: [P] Mundur (prev) | [N] Maju (next) | "
                "[H] Pertama | [T] Terakhir | [R] Ringkasan | [K] Kembali"
            )
            pilih = input("Pilih navigasi: ").strip().lower()

            if pilih == "p":
                ok, msg = self.rezky_mundur()
                if not ok:
                    print(f"[INFO] {msg}")
            elif pilih == "n":
                ok, msg = self.rezky_maju()
                if not ok:
                    print(f"[INFO] {msg}")
            elif pilih == "h":
                self.rezky_ke_awal()
            elif pilih == "t":
                self.rezky_ke_akhir()
            elif pilih == "r":
                self.rezky_tampilkan_ringkasan()
            elif pilih == "k":
                break
            else:
                print("[PERINGATAN] Pilihan navigasi tidak valid.")

