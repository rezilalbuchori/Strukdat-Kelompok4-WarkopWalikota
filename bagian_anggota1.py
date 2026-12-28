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
        if jumlah <= 0:
            return False
        node = self.rezil_cari_menu(kode)
        if node is None:
            return False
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
