import configparser
import mysql.connector

class Koneksi:
    def __init__(self, file_config="config.ini"):
        cfg = configparser.ConfigParser()
        cfg.read(file_config)

        user = cfg["mysql"]["user"]
        host = cfg["mysql"]["host"]
        password = cfg["mysql"]["password"]
        database = cfg["mysql"]["database"]
        port = int(cfg["mysql"]["port"])

        try:
            self.conn = mysql.connector.connect(
                host=host,
                port=port,
                user=user,
                password=password,
                database=database,
                autocommit=True,
            )
        except mysql.connector.Error as e:
            print(f"Gagal terhubung ke MySQL di {host}:{port} Karena: {e}")
            raise SystemExit(1)
