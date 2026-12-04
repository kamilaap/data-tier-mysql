
# GOORBOOK — Data Tier (MySQL)

**Database Management System — Sports Venue Booking System**

## Deskripsi

Repository ini merupakan bagian **Data-Tier** dari proyek GOORBOOK (Sports Venue Booking System), yaitu aplikasi pemesanan lapangan olahraga berbasis desktop.

Data-Tier berfungsi sebagai lapisan penyimpanan dan pengelolaan data menggunakan **MySQL**. Database ini dirancang untuk menyimpan seluruh informasi yang dibutuhkan oleh sistem, mulai dari data pengguna, jenis olahraga, lapangan, pemesanan, pembayaran, hingga maintenance lapangan.

Data-Tier terintegrasi dengan Application-Tier yang dikembangkan menggunakan PHP Native untuk mendukung proses pengolahan dan pengaksesan data melalui REST API.

## Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| MySQL | Sistem manajemen basis data |
| SQL | Membuat dan mengelola struktur database |
| InnoDB | Storage Engine untuk mendukung relasi dan foreign key |
| phpMyAdmin | Mengelola dan memantau database |

## Database

**Nama Database:** `boogor_db`

Database GOORBOOK menggunakan relasi antar tabel dengan Primary Key (PK) dan Foreign Key (FK) untuk menjaga konsistensi serta integritas data.

## Struktur Tabel

Database GOORBOOK terdiri dari 12 tabel utama:

| No. | Nama Tabel | Deskripsi |
|---|---|---|
| 1 | `role` | Menyimpan data hak akses pengguna |
| 2 | `user` | Menyimpan data admin dan pengguna sistem |
| 3 | `pelanggan` | Menyimpan data pelanggan yang melakukan pemesanan |
| 4 | `jenis_olahraga` | Menyimpan jenis olahraga yang tersedia |
| 5 | `lapangan` | Menyimpan informasi dan harga lapangan |
| 6 | `prioritas_maintenance` | Menyimpan kategori prioritas maintenance |
| 7 | `maintenance` | Menyimpan riwayat dan informasi maintenance lapangan |
| 8 | `status_booking` | Menyimpan daftar status pemesanan |
| 9 | `booking` | Menyimpan data pemesanan lapangan |
| 10 | `metode_pembayaran` | Menyimpan pilihan metode pembayaran |
| 11 | `status_pembayaran` | Menyimpan daftar status pembayaran |
| 12 | `pembayaran` | Menyimpan data transaksi pembayaran |

## Relasi Antar Tabel

Database menggunakan relasi Foreign Key sebagai berikut:

- `user.id_role` → `role.id`
- `lapangan.id_jenis` → `jenis_olahraga.id`
- `maintenance.id_lapangan` → `lapangan.id`
- `maintenance.id_prioritas` → `prioritas_maintenance.id`
- `maintenance.id_admin` → `user.id`
- `booking.id_pelanggan` → `pelanggan.id`
- `booking.id_lapangan` → `lapangan.id`
- `booking.id_admin` → `user.id`
- `booking.id_status` → `status_booking.id`
- `pembayaran.id_booking` → `booking.id`
- `pembayaran.id_metode` → `metode_pembayaran.id`
- `pembayaran.id_status_bayar` → `status_pembayaran.id`
- `pembayaran.diverifikasi_oleh` → `user.id`

Setiap tabel menggunakan Primary Key sebagai identitas unik. Relasi antar tabel digunakan untuk menghubungkan data sesuai kebutuhan sistem.

## Data Awal (Seed Data)

Database menyediakan data awal untuk mendukung penggunaan aplikasi, meliputi:

- Role: Admin
- Jenis olahraga: Futsal, Badminton, dan Voli
- Status booking: Menunggu, Dikonfirmasi, Selesai, dan Dibatalkan
- Metode pembayaran: Tunai, Transfer, dan QRIS
- Status pembayaran: Belum Bayar, Menunggu Verifikasi, Lunas, dan Ditolak
- Prioritas maintenance: Rendah, Sedang, dan Tinggi
- Data lapangan untuk setiap jenis olahraga

## Instalasi Database

Ikuti langkah berikut untuk menggunakan database GOORBOOK:

### 1. Clone Repository

```bash
git clone https://github.com/kamilaap/data-tier-mysql.git
```

### 2. Masuk ke Folder Repository

```bash
cd data-tier-mysql
```

### 3. Buat Database

Buka MySQL atau phpMyAdmin, kemudian buat database dengan nama:

```sql
CREATE DATABASE boogor_db;
```

### 4. Import Database

Import file SQL yang tersedia di repository melalui phpMyAdmin atau MySQL Command Line.

Contoh menggunakan terminal:

```bash
mysql -u root -p boogor_db < boogor_db.sql
```

### 5. Periksa Database

Pastikan seluruh tabel berhasil dibuat dan relasi antar tabel sudah terbentuk.

## Integrasi Sistem

Data-Tier merupakan bagian dari arsitektur 3-Tier GOORBOOK.

Alur integrasi sistem:

```text
+-----------------------------+
|       CLIENT-TIER           |
|         Java Swing          |
+--------------+--------------+
               |
               | REST API
               v
+-----------------------------+
|     APPLICATION-TIER        |
|         PHP Native          |
|                             |
|   Service Layer + DAO       |
+--------------+--------------+
               |
               | SQL Query
               v
+-----------------------------+
|         DATA-TIER           |
|           MySQL             |
|                             |
|         boogor_db           |
+-----------------------------+
```

WebSocket Server berbasis Node.js digunakan sebagai komponen pendukung untuk komunikasi real-time antara server dan client. WebSocket tidak menggantikan fungsi MySQL sebagai penyimpanan data.

## Repository Lainnya

1. **Client-Tier:** https://github.com/kamilaap/client-tier-swing
2. **Application-Tier:** https://github.com/kamilaap/application-tier-php
3. **Realtime WebSocket Server:** (URL repository WebSocket)

---

## Informasi Proyek

**Nama Proyek:** GOORBOOK — Sports Venue Booking System  
**Mata Kuliah:** Pemrograman Berorientasi Objek (PBO)  
**Program Studi:** D3 Teknik Informatika  
**Kelas:** D3 TI 2C  
**Institusi:** Politeknik Negeri Indramayu
