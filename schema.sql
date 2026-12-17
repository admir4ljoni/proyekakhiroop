CREATE DATABASE IF NOT EXISTS db_perpustakaan;
USE db_perpustakaan;

CREATE TABLE IF NOT EXISTS buku (
    kode VARCHAR(20) PRIMARY KEY,
    judul VARCHAR(255) NOT NULL,
    penulis VARCHAR(150) NOT NULL,
    tahun INT NOT NULL
);

INSERT INTO buku(kode, judul, penulis, tahun) VALUES
    ('B001', 'Ayah, ini arahnya kemana?', 'Maman', 2024),
    ('B002', 'Bila esok ibu telah tiada', 'Eco', 2023),
    ('B003', '3726 mdpl', 'Wawan', 2020),
    ('B004', 'Islam Ala Prabowo', 'Susi', 2025)
ON DUPLICATE KEY  UPDATE
    judul = VALUES(judul),
    penulis = VALUES(penulis),
    tahun = VALUES(tahun);

CREATE TABLE IF NOT EXISTS log_transaksi (
    id INT AUTO_INCREMENT PRIMARY KEY,
    jenis ENUM('add', 'find', 'delete', 'update') NOT NULL,
    waktu TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);