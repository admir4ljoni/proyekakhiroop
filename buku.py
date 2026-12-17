class Buku:
    def __init__(self, kode, judul, penulis, tahun):
        self.kode = kode
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun
    
    def ke_baris(self):
        return f"{self.kode} | {self.judul} | {self.penulis} | {self.tahun}"

    @staticmethod
    def dari_row(row):
        return Buku(row['kode'], row['judul'], row['penulis'], row['tahun'])