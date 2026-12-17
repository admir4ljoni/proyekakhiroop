# (menambahkan dengan menggunakan mysql.connector)
import mysql.connector
from buku import Buku 

class RepositoryBuku:
    # diganti karena pemrosesan data udah di MySQL
    # def __init__(self, nama_file):
    #     self.nama_file = nama_file
    #     self.data = {} 

    def __init__(self):
        self.koneksi = mysql.connector.connect (
            host="localhost",
            user="root",
            password=""
        )

    # memuat buku
    def memuat(self):
        try: 
            with open(self.nama_file, "r") as file:
                for baris in file:
                    baris = baris.strip()
                    if baris == "":
                        continue
                    buku = Buku.dari_baris(baris)
                    self.data[buku.kode] = buku
        except FileNotFoundError:
            pass

    # menyimpan
    def simpan(self):
        with open(self.nama_file, "w") as file:
            for buku in self.data.values():
                file.write(buku.ke_baris() + "\n")

    # jika ada
    # def ada(self, kode):
    #     return kode in self.data
    # buat ngecek 1 baris kode = %s. kalo ketemu maka bakalan True, gaada bakalan False
    def ada(self):
        kode = int(input("Masukkan kode buku: "))

        cursor = self.koneksi.cursor()
        sql = "SELECT * FROM buku WHERE kode = %s"
        data = (kode,)
        cursor.execute(sql, data)    
        hasil = cursor.fetchone()
        return hasil is not None

       

    # mengambil semua buku
    # def semua(self):
    #     return list(self.data.values())
    # meminta ke sql buat cari 1 baris dengan kode = %s.
    def semua(self):
        cursor = self.koneksi.cursor()
        sql = "SELECT kode, judul, penulis, tahun FROM buku "
        cursor.execute(sql)    
        hasil = cursor.fetchall()

        if len(hasil) == 0:
            print("buku yang kamu cari tidak ada.")
        else:
            print("Daftar Buku: ")
            for baris in hasil:
                print(baris[0], baris[1], baris[2], baris[3])
        cursor.close()
    

    # ambil salah satu data
    # def ambil(self, kode):
    #     return self.data.get(kode)
    def ambil(self, kode):
        cursor = self.koneksi.cursor()
        sql = "SELECT kode, judul, penulis, tahun FROM buku WHERE kode = %s"
        data = (kode,)
        cursor.execute(sql, data)
        baris = cursor.fetchone()
        cursor.close()

        if baris is None:
            return None
        return Buku(baris[0], baris[1], baris[2], baris[3])

    # nambah buku
    # def taruh(self, buku):
    #     self.data[buku.kode] = buku
    #     self.simpan()
    def tambah(self):
        buku = dict()
        kode = input("kode: ")
        judul = input("judul: ")
        penulis = input("penulis: ")
        tahun = input("tahun: ")

        # membuat objek cursor untuk menjalankan kueri atas
        cursor = self.koneksi.cursor()

        #mengatur kueri
        sql = """INSERT INTO buku (kode, judul, penulis, tahun)
        VALUES (%s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
        judul = %s,
        penulis = %s,
        tahun = %s
    """
                
    data = (
        kode, judul, penulis, tahun, judul, penulis, tahun
    )

    # jalankan kueri
    cursor.execute(sql, data)
    # hubugnkan ke database
    self.koneksi.commit()
    # menutup obyek cursor untuk menghapus semua memory
 	# selama eksekusi query
    cursor.close()
    print("Buku berhasil ditambahkan.")



    # hapus buku
    # def hapus(self, kode):
    #     if kode in self.data:
    #         del self.data[kode]
    #         self.simpan()

    # menghapus data buku berdasarkan kode
    def hapus(self):
        kode = var(input("Masukkan kode buku: "))

        cursor = self.koneksi.cursor()
        sql = "DELETE FROM buku  WHERE kode = %s"
        
        kueri = (kode,)
        cursor.execute(sql, kueri)
        self.koneksi.commit()

        # saumpama ada yang terhapus, maka
        if cursor.rowcount > 0:
            print("Buku berhasil dihapus.")
        else:
            print("Buku tidak ditemukan")

        cursor.close()