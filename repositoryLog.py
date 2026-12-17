class RepositoryLog:
    def __init__(self, koneksi):
        self.__koneksi = koneksi

    def catat(self, jenis):
        cursor = self.__koneksi.conn.cursor()
        cursor.execute("INSERT INTO log_transaksi (jenis) VALUES (%s)", (jenis,))
        cursor.close()

    def semua(self):
        cursor = self.__koneksi.conn.cursor()
        cursor.execute("SELECT id, jenis, waktu FROM log_transaksi ORDER BY id DESC")
        hasil = cursor.fetchall()
        cursor.close()
        return hasil