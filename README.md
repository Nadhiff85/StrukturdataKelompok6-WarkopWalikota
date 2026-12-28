# Sistem Kasir & Antrean Dapur Warkop Walikota — Kelompok 6

Proyek Akhir Mata Kuliah **Struktur Data** menggunakan **Python OOP manual dari nol (from scratch)** dengan mematuhi seluruh batasan sintaks:
- **0** baris `import`
- **0** pemanggilan `.sort()` maupun `sorted()`
- **0** penggunaan `dict` (`{}`), `set()`, `collections.deque`, `queue.Queue`, maupun `list.pop(0)`
- Seluruh class dan method wajib berawalan nama panggilan anggota pembuatnya (`Nadhif*`/`nadhif_*` dan `Rezky*`/`rezky_*`).

## Pembagian Tugas Anggota (Tim 2 Orang)

| Anggota | Prefix Class & Method | Modul yang Dikerjakan | Porsi Kode |
| :--- | :--- | :--- | :---: |
| **Nadhif** | `Nadhif*` / `nadhif_*` | Helper CLI, **Modul 1** Singly Linked List Katalog Menu + `nadhif_total_aset()`, **Modul 3A** Stack Undo & Proses Checkout | **49,4%** (33 fungsi/method) |
| **Rezky** | `Rezky*` / `rezky_*` | **Modul 2** Deque Antrean Dapur (`<= 2` porsi depan, lainnya belakang), **Modul 3B** Doubly Linked List Riwayat Struk, **Modul 4** Shell Sort Manual & Simpan Laporan TXT | **50,6%** (25 fungsi/method) |

## Data Master Menu Awal

| Kode | Nama Menu | Kategori | Harga Satuan | Stok Awal |
| :---: | :--- | :---: | :---: | :---: |
| 104 | Kopi Susu Gula Aren | Minuman | Rp 15.000 | 10 porsi |
| 102 | Es Teh Tarik | Minuman | Rp 12.000 | 8 porsi |
| 107 | Pisang Epe Cokelat Keju | Makanan | Rp 18.000 | 5 porsi |
| 101 | Jalangkote (isi 3) | Makanan | Rp 10.000 | 12 porsi |

## Spesifikasi 4 Modul Struktur Data Kelompok 6
1. **Modul 1 — Singly Linked List (Nadhif):** Penyimpanan katalog menu (`head`, `tail`, `next`), pencarian linear, pengurangan stok real-time, restock, ubah harga, filter kategori, peringatan stok menipis, statistik katalog, dan `nadhif_total_aset()`.
2. **Modul 2 — Deque Manual (Rezky):** Antrean dapur dua ujung (`head`, `tail`, `prev`, `next`) dengan aturan pesanan `<= 2` porsi masuk **DEPAN** (`head`), pesanan `> 2` porsi masuk **BELAKANG** (`tail`).
3. **Modul 3A & 3B — Stack Undo (Nadhif) & Doubly Linked List Struk (Rezky):** Stack LIFO (`push`/`pop`/`peek`) untuk membatalkan item terakhir sekaligus mengembalikan stok, serta Doubly Linked List untuk navigasi riwayat struk lunas maju/mundur (`P`/`N`/`H`/`T`/`R`/`K`).
4. **Modul 4 — Shell Sort Manual & File I/O TXT (Rezky):** Pengurutan katalog menu berdasarkan **Harga Termurah**, rekap transaksi dan omzet per menu berdasarkan **Omzet Terbesar** saat memilih **TUTUP KASIR (Menu 17)**, dan penyimpanan otomatis ke `laporan_warkop_walikota.txt`.

## 5 Titik Live-Edit Silang

| Titik | Pengedit → Pemilik | Method | Baris | Perubahan & Menu Uji |
| :---: | :--- | :--- | :---: | :--- |
| **Live-Edit 1 (Utama)** | **Rezky** edit **Nadhif** | `nadhif_total_aset()` | **224** | `None` → `"Minuman"` (Uji **Menu 4**) |
| **Live-Edit 2 (Utama)** | **Nadhif** edit **Rezky** | `rezky_shell_sort_menu_termurah()` | **1106** | `>` → `<` (Uji **Menu 16**) |
| **Live-Edit 3 (Tambahan)** | **Nadhif** edit **Rezky** | `RezkyAntreanDapur.__init__()` | **693** | `batas_deque_depan = 2` → `4` (Uji **Menu 11 & 12**) |
| **Live-Edit 4 (Tambahan)** | **Nadhif** edit **Rezky** | `rezky_shell_sort_omzet_terbesar()` | **1142** | `<` → `>` (Uji **Menu 17**) |
| **Live-Edit 5 (Tambahan)** | **Rezky** edit **Nadhif** | `nadhif_cek_stok_menipis()` | **373** | `<=` → `>` (Uji **Menu 6 → 2**) |

## Cara Menjalankan Program

```bash
python warkop_walikota_kelompok_6.py
```
