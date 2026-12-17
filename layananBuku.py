from buku import Buku
from repositoryBuku import RepositoryBuku
from repositoryLog import RepositoryLog

class LayananBuku:
    def __init__(self, repo : RepositoryBuku, log : RepositoryLog):
        self.__repo = repo
        self.__log = log

    def tambah(self, buku : Buku) -> bool:
        if self.__repo.ada(buku.kode):
            return False
        self.__repo.taruh(buku)
        self.__log.catat("add")
        return True

    def cari(self, kode : str) -> Buku:
        buku = self.__repo.ambil(kode)
        self.__log.catat("find")
        return buku

    def hapus(self, kode : str) -> bool:
        if not self.__repo.ada(kode):
            return False
        self.__repo.hapus(kode)
        self.__log.catat("delete")
        return True

    def ubah(self, kode : str, judul : str, penulis : str, tahun : int) -> bool:
        if not self.__repo.ada(kode):
            return False
        buku = Buku(kode, judul, penulis, tahun)
        self.__repo.taruh(buku)
        self.__log.catat("update")
        return True

    def semua_buku(self) -> list:
        return self.__repo.semua()

    def riwayat_log(self):
        return self.__log.semua()