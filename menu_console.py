from buku import Buku


class MenuConsole:
    """Mengurus tampilan dan input user. Logika data ada di LayananBuku."""

    def __init__(self, layanan):
        self.layanan = layanan

    def jalankan(self):
        aksi = {
            "1": self.menu_tambah,
            "2": self.menu_cari,
            "3": self.menu_ubah,
            "4": self.menu_hapus,
            "5": self.menu_log,
        }
        while True:
            print("\n=== PERPUSTAKAAN ===")
            print("1. Tambah Buku")
            print("2. Cari Buku")
            print("3. Ubah Buku")
            print("4. Hapus Buku")
            print("5. Lihat Log")
            print("0. Keluar")
            pilihan = input("Pilih menu: ").strip()

            if pilihan == "0":
                print("Terima kasih.")
                break
            if pilihan not in aksi:
                print("Pilihan tidak tersedia.")
                continue
            try:
                aksi[pilihan]()
            except Exception as e:
                print(f"Terjadi kesalahan: {e}")

    def menu_tambah(self):
        print("\n--- Tambah Buku ---")
        kode = self._input_wajib("Kode   : ")
        judul = self._input_wajib("Judul  : ")
        penulis = self._input_wajib("Penulis: ")
        tahun = self._input_tahun("Tahun  : ")

        if self.layanan.tambah(Buku(kode, judul, penulis, tahun)):
            print("Buku berhasil ditambahkan.")
        else:
            print("Gagal: kode buku sudah dipakai.")

    def menu_cari(self):
        print("\n--- Cari Buku ---")
        kode = self._input_wajib("Kode: ")
        buku = self.layanan.cari(kode)
        if buku is None:
            print("Buku tidak ditemukan.")
        else:
            self._tampilkan(buku)

    def menu_ubah(self):
        print("\n--- Ubah Buku ---")
        kode = self._input_wajib("Kode: ")
        buku = self.layanan.cari(kode)
        if buku is None:
            print("Buku tidak ditemukan.")
            return

        self._tampilkan(buku)
        print("Kosongkan (tekan Enter) jika tidak ingin diubah.")
        judul = input("Judul baru  : ").strip() or buku.judul
        penulis = input("Penulis baru: ").strip() or buku.penulis
        tahun = self._input_tahun("Tahun baru  : ", bawaan=buku.tahun)

        if self.layanan.ubah(kode, judul, penulis, tahun):
            print("Buku berhasil diubah.")
        else:
            print("Gagal mengubah buku.")

    def menu_hapus(self):
        print("\n--- Hapus Buku ---")
        kode = self._input_wajib("Kode: ")
        buku = self.layanan.cari(kode)
        if buku is None:
            print("Buku tidak ditemukan.")
            return

        self._tampilkan(buku)
        if input("Yakin hapus? (y/n): ").strip().lower() != "y":
            print("Penghapusan dibatalkan.")
            return

        if self.layanan.hapus(kode):
            print("Buku berhasil dihapus.")
        else:
            print("Gagal menghapus buku.")

    def menu_log(self):
        print("\n--- Log Aktivitas ---")
        daftar = self.layanan.riwayat_log()
        if not daftar:
            print("Belum ada log.")
            return
        for id_log, jenis, waktu in daftar:
            print(f"{id_log:<5}{jenis:<8}{waktu}")

    def _tampilkan(self, buku):
        print(f"{buku.kode} | {buku.judul} | {buku.penulis} | {buku.tahun}")

    def _input_wajib(self, pesan):
        while True:
            nilai = input(pesan).strip()
            if nilai:
                return nilai
            print("Tidak boleh kosong.")

    def _input_tahun(self, pesan, bawaan=None):
        while True:
            tahun_input = input(pesan).strip()
            if not tahun_input and bawaan is not None:
                return bawaan
            try:
                tahun = int(tahun_input)
            except ValueError:
                print("Tahun harus berupa angka.")
                continue
            if tahun > 0:
                return tahun
            print("Tahun harus lebih dari 0.")
