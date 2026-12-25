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
