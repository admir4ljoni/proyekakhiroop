from koneksi import Koneksi
from repositoryBuku import RepositoryBuku
from repositoryLog import RepositoryLog
from layananBuku import LayananBuku
from menu_console import MenuConsole

if __name__ == "__main__":
    # alamat server diambil dari config.ini, jadi bisa localhost maupun PC server lain
    koneksi = Koneksi()
    layanan = LayananBuku(RepositoryBuku(koneksi), RepositoryLog(koneksi))
    try:
        MenuConsole(layanan).jalankan()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")
    finally:
        koneksi.conn.close()
