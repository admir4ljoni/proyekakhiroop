from buku import Buku


class RepositoryBuku:
    # koneksi didapat dari class Koneksi (config.ini), jadi bisa localhost maupun server lain
    def __init__(self, koneksi):
        self.__koneksi = koneksi

    # True jika buku dengan kode tersebut sudah ada
    def ada(self, kode):
        return self.ambil(kode) is not None

    # ambil satu buku berdasarkan kode, None jika tidak ada
    def ambil(self, kode):
        cursor = self.__koneksi.conn.cursor(dictionary=True)
        cursor.execute("SELECT kode, judul, penulis, tahun FROM buku WHERE kode = %s", (kode,))
        baris = cursor.fetchone()
        cursor.close()
        return Buku.dari_row(baris) if baris else None

    # ambil semua buku
    def semua(self):
        cursor = self.__koneksi.conn.cursor(dictionary=True)
        cursor.execute("SELECT kode, judul, penulis, tahun FROM buku ORDER BY kode")
        hasil = [Buku.dari_row(baris) for baris in cursor.fetchall()]
        cursor.close()
        return hasil

    # tambah buku baru, atau perbarui jika kode sudah ada
    def taruh(self, buku):
        cursor = self.__koneksi.conn.cursor()
        sql = """INSERT INTO buku (kode, judul, penulis, tahun)
                 VALUES (%s, %s, %s, %s)
                 ON DUPLICATE KEY UPDATE judul = %s, penulis = %s, tahun = %s"""
        data = (buku.kode, buku.judul, buku.penulis, buku.tahun,
                buku.judul, buku.penulis, buku.tahun)
        cursor.execute(sql, data)
        cursor.close()

    # hapus buku berdasarkan kode
    def hapus(self, kode):
        cursor = self.__koneksi.conn.cursor()
        cursor.execute("DELETE FROM buku WHERE kode = %s", (kode,))
        cursor.close()
