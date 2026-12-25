# ============================================================
# ANGGOTA 3: Nadia Rahma (Analitik & Laporan)
# Modul 4 : Merge Sort Manual (Menu Harga Termahal & Omzet Terbesar)
#           + File I/O Tutup Kasir (laporan_warkop_walikota.txt)
# ============================================================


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
