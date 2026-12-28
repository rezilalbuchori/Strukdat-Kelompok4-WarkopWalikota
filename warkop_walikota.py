# ============================================================
# PROYEK AKHIR STRUKTUR DATA - KELOMPOK 4
# Studi Kasus : Sistem Kasir & Antrean Dapur Warkop Walikota
# Aturan      : Tanpa import, dict, set, .sort(), sorted(), pop(0)
#
# Pembagian Modul:
# - Anggota 1 : Rezil Albuchori (rezil_)
#               Modul 1  -> Singly Linked List Menu + restock_menu()
#               Modul 3A -> Stack Manual (Fitur Undo Item)
# - Anggota 2 : Nur Anisa Putri (anisa_)
#               Modul 2  -> Circular Queue (array/list, maks = 5)
#               Modul 3B -> Doubly Linked List (Riwayat Struk)
# - Anggota 3 : Nadia Rahma (nadia_)
#               Modul 4  -> Merge Sort Manual (Harga Termahal & Omzet)
#                           + File I/O laporan_warkop_walikota.txt
# ============================================================

# ============================================================
# ANGGOTA 1: Rezil Albuchori (Katalog & Undo)
# Modul 1  : Singly Linked List (Katalog Menu, Stok & restock_menu())
# Modul 3A : Stack manual (Fitur Undo Item)
# ============================================================


class RezilMenuNode:
    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None

class RezilMenuLinkedList:
    """Singly Linked List biasa: next dari node terakhir menunjuk ke None."""

    def __init__(self):
        self.head = None
        self.tail = None

    def rezil_tambah_menu(self, kode, nama, kategori, harga, stok):
        node_baru = RezilMenuNode(kode, nama, kategori, harga, stok)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            self.tail = node_baru

    def rezil_cari_menu(self, kode):
        curr = self.head
        while curr is not None:
            if curr.kode == kode:
                return curr
            curr = curr.next
        return None

    def rezil_kurangi_stok(self, kode, jumlah):
        node = self.rezil_cari_menu(kode)
        if node is None or node.stok < jumlah:
            return False
        node.stok = node.stok - jumlah
        return True
    
    def rezil_restock_menu(self, kode, jumlah):
            """Fitur wajib Kelompok 4: menambah stok pada node menu tertentu."""
            # Validasi jumlah tambahan harus lebih dari 0
            if jumlah <= 0:
                return False
            # Cari node menu berdasarkan kode di Singly Linked List
            node = self.rezil_cari_menu(kode)
            if node is None:
                return False
            # Tambah stok langsung pada node yang ditemukan
            node.stok = node.stok + jumlah
            return True

    def rezil_tampil_menu(self, judul="KATALOG MENU WARKOP WALIKOTA"):
        print("\n================ " + judul + " ================")
        print("Kode | Nama Menu               | Kategori | Harga     | Stok")
        print("-" * 66)
        if self.head is None:
            print("(Menu kosong)")
            print("-" * 66 + "\n")
            return
        curr = self.head
        while curr is not None:
            if curr.kategori == "Minuman":
                print(
                    str(curr.kode).ljust(4) + " | " +
                    curr.nama.ljust(23) + " | " +
                    curr.kategori.ljust(8) + " | Rp " +
                    format(curr.harga, ",").ljust(6) + " | " +
                    str(curr.stok) + " porsi"
                )
            curr = curr.next
        print("-" * 66 + "\n")

class RezilItemNode:
    def __init__(self, kode, nama, kategori, harga, jumlah):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.jumlah = jumlah
        self.next = None

class RezilUndoStack:
    """Stack manual (LIFO): item terakhir yang dimasukkan berada di top."""

    def __init__(self):
        self.top = None

    def rezil_kosong(self):
        return self.top is None

    def rezil_push(self, node_baru):
        node_baru.next = self.top
        self.top = node_baru

    def rezil_pop(self):
        if self.top is None:
            return None
        node = self.top
        self.top = self.top.next
        node.next = None
        return node

    def rezil_tampil_keranjang(self):
        print("--- Isi Keranjang (Item Terakhir di Paling Atas) ---")
        if self.top is None:
            print("  (kosong)\n")
            return
        curr = self.top
        while curr is not None:
            print("  - " + curr.nama + " x" + str(curr.jumlah) + " = Rp " +
                  format(curr.harga * curr.jumlah, ","))
            curr = curr.next
        print("")

    def rezil_hitung_total(self):
        total = 0
        curr = self.top
        while curr is not None:
            total = total + curr.harga * curr.jumlah
            curr = curr.next
        return total

    def rezil_hitung_item(self):
        jumlah = 0
        curr = self.top
        while curr is not None:
            jumlah = jumlah + curr.jumlah
            curr = curr.next
        return jumlah

    def rezil_ringkasan(self):
        teks = ""
        curr = self.top
        while curr is not None:
            if teks != "":
                teks = teks + ", "
            teks = teks + curr.nama + " x" + str(curr.jumlah)
            curr = curr.next
        return teks


# ============================================================
# ANGGOTA 2: Nur Anisa Putri (Dapur & Riwayat Struk)
# Modul 2  : Circular Queue (array/list manual, kapasitas maks = 5)
# Modul 3B : Doubly Linked List Riwayat Struk (prev & next)
# ============================================================


class AnisaPesananNode:
    def __init__(self, nomor, pelanggan, total, total_item, ringkasan):
        self.nomor = nomor
        self.pelanggan = pelanggan
        self.total = total
        self.total_item = total_item
        self.ringkasan = ringkasan


class AnisaCircularQueue:
    """Circular Queue berbasis list manual dengan kapasitas tetap maksimal 5 antrean."""

    def __init__(self, kapasitas=5):
        self.kapasitas = kapasitas
        self.data = [None] * kapasitas
        self.front = 0
        self.rear = -1
        self.count = 0

    def anisa_kosong(self):
        return self.count == 0

    def anisa_penuh(self):
        return self.count == self.kapasitas

    def anisa_enqueue(self, node_baru):
        if self.anisa_penuh():
            return False
        self.rear = (self.rear + 1) % self.kapasitas
        self.data[self.rear] = node_baru
        self.count = self.count + 1
        return True

    def anisa_dequeue(self):
        if self.anisa_kosong():
            return None
        node = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % self.kapasitas
        self.count = self.count - 1
        if self.count == 0:
            self.front = 0
            self.rear = -1
        return node

    def anisa_peek(self):
        if self.anisa_kosong():
            return None
        return self.data[self.front]

    def anisa_tampilkan_antrean(self):
        print("\n================ ANTREAN DAPUR (CIRCULAR QUEUE " +
              str(self.count) + "/" + str(self.kapasitas) + ") ================")
        if self.anisa_kosong():
            print("(Antrean kosong)")
            print("=" * 68 + "\n")
            return
        idx = self.front
        urutan = 1
        for _ in range(self.count):
            pesanan = self.data[idx]
            print(
                str(urutan) + ". [#" + str(pesanan.nomor) + "] " +
                pesanan.pelanggan + " | " + pesanan.ringkasan +
                " | Rp " + format(pesanan.total, ",")
            )
            idx = (idx + 1) % self.kapasitas
            urutan = urutan + 1
        print("=" * 68)
        depan = self.anisa_peek()
        print("Pesanan Paling Depan (PEEK): #" + str(depan.nomor) + " - " + depan.pelanggan + "\n")


class AnisaStrukNode:
    def __init__(self, nomor, pelanggan, total, ringkasan):
        self.nomor = nomor
        self.pelanggan = pelanggan
        self.total = total
        self.ringkasan = ringkasan
        self.prev = None
        self.next = None


class AnisaStrukDLL:
    """Doubly Linked List: riwayat struk lunas, bisa navigasi maju dan mundur."""

    def __init__(self):
        self.head = None
        self.tail = None

    def anisa_tambah_struk(self, nomor, pelanggan, total, ringkasan):
        node_baru = AnisaStrukNode(nomor, pelanggan, total, ringkasan)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            node_baru.prev = self.tail
            self.tail.next = node_baru
            self.tail = node_baru

    def anisa_navigasi_struk(self):
        if self.head is None:
            print("\n>> Belum ada struk lunas.\n")
            return
        curr = self.head
        while True:
            print("\n---------------- RIWAYAT STRUK LUNAS ----------------")
            print("No Pesanan : #" + str(curr.nomor) + " | Pelanggan : " + curr.pelanggan +
                  " | Total Bayar: Rp " + format(curr.total, ","))
            print("Pesanan    : " + curr.ringkasan)
            ket_p = "Ada" if curr.prev is not None else "Awal"
            ket_n = "Ada" if curr.next is not None else "Akhir"
            print("Navigasi   : [P] Mundur (" + ket_p + ") | [N] Maju (" + ket_n + ") | [K] Keluar")
            pilih = input("Pilih navigasi (P/N/K): ").strip().upper()
            if pilih == "N":
                if curr.next is not None:
                    curr = curr.next
                else:
                    print(">> Sudah di struk terakhir.")
            elif pilih == "P":
                if curr.prev is not None:
                    curr = curr.prev
                else:
                    print(">> Sudah di struk pertama.")
            elif pilih == "K":
                print("")
                break
            else:
                print(">> Pilihan tidak valid.")


# ============================================================
# ANGGOTA 3: Nadia Rahma (Analitik & Laporan)
# Modul 4 : Merge Sort Manual (Menu Harga Termahal & Omzet Terbesar)
#           + File I/O Tutup Kasir (laporan_warkop_walikota.txt)
# ============================================================
# Modul 4 (Nadia): Merge Sort manual untuk harga menu dan omzet struk.
# Data dibagi dua secara rekursif, lalu digabung sesuai urutan.

class NadiaMergeSorter:
    """Merge Sort manual (divide and conquer) tanpa .sort() atau sorted()."""

    def nadia_konversi_ke_array(self, linked_list_head):
        hasil = []
        curr = linked_list_head
        while curr is not None:
            hasil.append(curr)
            curr = curr.next
        return hasil

    def nadia_merge_menu(self, kiri, kanan):
        hasil = []
        i = 0
        j = 0
        while i < len(kiri) and j < len(kanan):
            if kiri[i].harga >= kanan[j].harga:   # Termahal ke Termurah (Descending)
                hasil.append(kiri[i])
                i = i + 1
            else:
                hasil.append(kanan[j])
                j = j + 1
        while i < len(kiri):
            hasil.append(kiri[i])
            i = i + 1
        while j < len(kanan):
            hasil.append(kanan[j])
            j = j + 1
        return hasil

    def nadia_merge_sort_menu(self, arr):
        if len(arr) <= 1:
            return arr
        tengah = len(arr) // 2
        kiri = self.nadia_merge_sort_menu(arr[:tengah])
        kanan = self.nadia_merge_sort_menu(arr[tengah:])
        return self.nadia_merge_menu(kiri, kanan)

    def nadia_tampil_menu_urut_harga(self, katalog):
        arr = self.nadia_konversi_ke_array(katalog.head)
        arr_terurut = self.nadia_merge_sort_menu(arr)
        print("\n========== MENU URUT HARGA TERMAHAL (MERGE SORT) ==========")
        print("Kode | Nama Menu               | Kategori | Harga     | Stok")
        print("-" * 66)
        if len(arr_terurut) == 0:
            print("(Menu kosong)")
            print("-" * 66 + "\n")
            return
        for node in arr_terurut:
            print(
                str(node.kode).ljust(4) + " | " +
                node.nama.ljust(23) + " | " +
                node.kategori.ljust(8) + " | Rp " +
                format(node.harga, ",").ljust(6) + " | " +
                str(node.stok) + " porsi"
            )
        print("-" * 66 + "\n")

    def nadia_merge_omzet(self, kiri, kanan):
        hasil = []
        i = 0
        j = 0
        while i < len(kiri) and j < len(kanan):
            if kiri[i].total >= kanan[j].total:   # Omzet Terbesar ke Terkecil
                hasil.append(kiri[i])
                i = i + 1
            else:
                hasil.append(kanan[j])
                j = j + 1
        while i < len(kiri):
            hasil.append(kiri[i])
            i = i + 1
        while j < len(kanan):
            hasil.append(kanan[j])
            j = j + 1
        return hasil

    def nadia_merge_sort_omzet(self, arr):
        if len(arr) <= 1:
            return arr
        tengah = len(arr) // 2
        kiri = self.nadia_merge_sort_omzet(arr[:tengah])
        kanan = self.nadia_merge_sort_omzet(arr[tengah:])
        return self.nadia_merge_omzet(kiri, kanan)

    def nadia_tutup_kasir_simpan(self, riwayat_struk, nama_file="laporan_warkop_walikota.txt"):
        arr = self.nadia_konversi_ke_array(riwayat_struk.head)
        arr_terurut = self.nadia_merge_sort_omzet(arr)
        total_omzet = 0

        f = open(nama_file, "w")
        f.write("==================================================\n")
        f.write("LAPORAN PENUTUPAN KASIR WARKOP WALIKOTA (KEL 4)\n")
        f.write("Urutan: Omzet Terbesar (Merge Sort Manual)\n")
        f.write("==================================================\n")
        if len(arr_terurut) == 0:
            f.write("(Belum ada transaksi hari ini)\n")
        else:
            urutan = 1
            for struk in arr_terurut:
                f.write(str(urutan) + ". Struk #" + str(struk.nomor) +
                        " | Pelanggan: " + struk.pelanggan + "\n")
                f.write("   Pesanan : " + struk.ringkasan + "\n")
                f.write("   Omzet   : Rp " + format(struk.total, ",") + "\n")
                total_omzet = total_omzet + struk.total
                urutan = urutan + 1
        f.write("--------------------------------------------------\n")
        f.write("TOTAL OMZET HARI INI: Rp " + format(total_omzet, ",") + "\n")
        f.write("==================================================\n")
        f.close()
        print("\n[BERHASIL] Kasir ditutup. Laporan tersimpan ke '" + nama_file + "'.\n")


# ============================================================
# PROGRAM UTAMA (CLI)
# ============================================================


def main():
    katalog = RezilMenuLinkedList()
    # Data Master Menu Awal
    katalog.rezil_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
    katalog.rezil_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
    katalog.rezil_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
    katalog.rezil_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)

    antrean = AnisaCircularQueue(kapasitas=3)
    riwayat = AnisaStrukDLL()
    sorter = NadiaMergeSorter()
    nomor_pesanan = 1

    while True:
        print("=========== KASIR WARKOP WALIKOTA (KELOMPOK 4) ===========")
        print("1. Lihat Katalog Menu & Restock")
        print("2. Buat Pesanan Baru (Keranjang + Undo Stack + Bayar)")
        print("3. Lihat Antrean Dapur (Circular Queue & Peek)")
        print("4. Proses / Sajikan Antrean Terdepan (Dequeue)")
        print("5. Navigasi Riwayat Struk Lunas (DLL Maju/Mundur)")
        print("6. Urutkan Menu Harga Termahal (Merge Sort)")
        print("7. Tutup Kasir & Simpan Laporan (.txt)")
        print("0. Keluar Program")
        print("=" * 58)
        pilihan = input("Pilih menu (0-7): ").strip()

        if pilihan == "1":
            katalog.rezil_tampil_menu()
            sub = input("Ingin restock menu? (y/n): ").strip().lower()
            if sub == "y":
                kode_in = input("Kode Menu: ").strip()
                qty_in = input("Tambahan Stok: ").strip()
                if kode_in.isdigit() and qty_in.isdigit():
                    if katalog.rezil_restock_menu(int(kode_in), int(qty_in)):
                        print("\n>> Restock berhasil!")
                        katalog.rezil_tampil_menu()
                    else:
                        print("\n>> Kode menu tidak ditemukan atau jumlah tidak valid.\n")
                else:
                    print("\n>> Input harus berupa angka.\n")
            else:
                print("")

        elif pilihan == "2":
            if antrean.anisa_penuh():
                print("\n>> [DITOLAK] Antrean dapur penuh (" +
                      str(antrean.count) + "/" + str(antrean.kapasitas) + ")! "
                      "Proses antrean dulu di menu 4.\n")
                continue

            print("")
            pelanggan = input("Nama Pelanggan: ").strip()
            if pelanggan == "":
                pelanggan = "Tanpa Nama"
            keranjang = RezilUndoStack()

            while True:
                print("\n--- Pesanan a.n " + pelanggan + " ---")
                keranjang.rezil_tampil_keranjang()
                print("Aksi: [1] Tambah Item | [2] Undo Item Terakhir | [3] Bayar | [4] Batal")
                aksi = input("Pilih aksi (1-4): ").strip()

                if aksi == "1":
                    katalog.rezil_tampil_menu()
                    kode_in = input("--> Kode Menu: ").strip()
                    qty_in = input("--> Jumlah Porsi: ").strip()
                    if not (kode_in.isdigit() and qty_in.isdigit()):
                        print("\n>> Kode dan jumlah harus angka.")
                        continue
                    kode = int(kode_in)
                    qty = int(qty_in)
                    if qty <= 0:
                        print("\n>> Jumlah porsi harus lebih dari 0.")
                        continue
                    menu = katalog.rezil_cari_menu(kode)
                    if menu is None:
                        print("\n>> Kode menu tidak ditemukan.")
                    elif katalog.rezil_kurangi_stok(kode, qty):
                        item = RezilItemNode(menu.kode, menu.nama, menu.kategori, menu.harga, qty)
                        keranjang.rezil_push(item)
                        print("\n>> Ditambahkan: " + menu.nama + " x" + str(qty))
                    else:
                        print("\n>> Stok tidak cukup! Sisa stok: " + str(menu.stok))

                elif aksi == "2":
                    batal = keranjang.rezil_pop()
                    if batal is None:
                        print("\n>> Keranjang kosong, tidak ada yang bisa di-Undo.")
                    else:
                        katalog.rezil_restock_menu(batal.kode, batal.jumlah)
                        print("\n>> UNDO berhasil: " + batal.nama + " x" +
                              str(batal.jumlah) + " dikembalikan ke stok.")

                elif aksi == "3":
                    if keranjang.rezil_kosong():
                        print("\n>> Keranjang masih kosong.")
                        continue
                    total = keranjang.rezil_hitung_total()
                    total_item = keranjang.rezil_hitung_item()
                    ringkasan = keranjang.rezil_ringkasan()
                    pesanan = AnisaPesananNode(nomor_pesanan, pelanggan, total, total_item, ringkasan)
                    if antrean.anisa_enqueue(pesanan):
                        riwayat.anisa_tambah_struk(nomor_pesanan, pelanggan, total, ringkasan)
                        print("\n[LUNAS] Pesanan #" + str(nomor_pesanan) + " a.n " +
                              pelanggan + " (Total: Rp " + format(total, ",") + ")")
                        print("Masuk Circular Queue Dapur (Slot terpakai: " +
                              str(antrean.count) + "/" + str(antrean.kapasitas) + ")\n")
                        nomor_pesanan = nomor_pesanan + 1
                    else:
                        print("\n>> Antrean dapur penuh!\n")
                    break

                elif aksi == "4":
                    while not keranjang.rezil_kosong():
                        batal = keranjang.rezil_pop()
                        katalog.rezil_restock_menu(batal.kode, batal.jumlah)
                    print("\n>> Pesanan dibatalkan, seluruh stok dikembalikan.\n")
                    break
                else:
                    print("\n>> Pilihan aksi tidak valid.")

        elif pilihan == "3":
            antrean.anisa_tampilkan_antrean()

        elif pilihan == "4":
            selesai = antrean.anisa_dequeue()
            if selesai is None:
                print("\n>> Antrean dapur kosong.\n")
            else:
                print("\n[SELESAI DIMASAK] Pesanan #" + str(selesai.nomor) + " a.n " +
                      selesai.pelanggan + " sudah disajikan! (Sisa slot antrean: " +
                      str(antrean.count) + "/" + str(antrean.kapasitas) + ")\n")

        elif pilihan == "5":
            riwayat.anisa_navigasi_struk()

        elif pilihan == "6":
            sorter.nadia_tampil_menu_urut_harga(katalog)

        elif pilihan == "7":
            sorter.nadia_tutup_kasir_simpan(riwayat)

        elif pilihan == "0":
            print("\nTerima kasih. Program selesai.\n")
            break
        else:
            print("\n>> Pilihan tidak valid.\n")


if __name__ == "__main__":
    main()
