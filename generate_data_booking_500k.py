import random
import hashlib
from datetime import datetime, timedelta
from faker import Faker

fake = Faker('id_ID')
NUM_BOOKING = 500_000
BATCH_SIZE = 5_000
DB_NAME = 'db_booking_lapangan'  # Ganti ke 'boogor_db' jika pakai skema 11 tabel

def esc(val):
    return "NULL" if val is None else "'" + str(val).replace("'", "''") + "'"

harga_map = {
    1: 150000.00, 2: 150000.00, 3: 175000.00, 4: 175000.00,
    5: 60000.00,  6: 60000.00,  7: 65000.00,  8: 65000.00,
    9: 120000.00, 10: 120000.00, 11: 110000.00, 12: 110000.00
}
base_date = datetime(2024, 1, 1)

def write_booking_batches(f, start_idx, end_idx, total_pelanggan):
    for start in range(start_idx, end_idx + 1, BATCH_SIZE):
        end = min(start + BATCH_SIZE - 1, end_idx)
        booking_lines, pembayaran_lines = [], []

        for i in range(start, end + 1):
            kode = esc(f"BK-{i:07d}")
            id_pel = random.randint(1, total_pelanggan)
            id_lap = random.randint(1, 12)
            id_stat = random.randint(1, 4)
            id_adm = random.randint(1, 2) if id_stat != 1 else "NULL"

            tgl_bk = base_date + timedelta(days=random.randint(0, 700), hours=random.randint(0, 23))
            tgl_main = tgl_bk + timedelta(days=random.randint(1, 14))
            jam_mulai_int = random.randint(8, 20)
            durasi = random.randint(1, 3)

            harga = harga_map[id_lap]
            total = harga * durasi
            wkt_batal = esc((tgl_bk + timedelta(hours=2)).strftime('%Y-%m-%d %H:%M:%S')) if id_stat == 4 else "NULL"
            als_batal = esc("Perubahan jadwal mendadak") if id_stat == 4 else "NULL"
            catatan = esc("Booking via aplikasi") if i % 2 == 0 else "NULL"

            sep = "," if i < end else ";"
            booking_lines.append(
                f"({kode}, {id_pel}, {id_lap}, {id_adm}, {id_stat}, "
                f"'{tgl_bk.strftime('%Y-%m-%d %H:%M:%S')}', '{tgl_main.strftime('%Y-%m-%d')}', "
                f"'{jam_mulai_int:02d}:00:00', '{jam_mulai_int + durasi:02d}:00:00', "
                f"{durasi}, {harga}, {total}, {wkt_batal}, {als_batal}, {catatan}){sep}"
            )

            id_metode = random.randint(1, 3)
            id_stat_bayar = 3 if id_stat in (2, 3) else (1 if id_stat == 1 else 4)
            tgl_bayar = esc((tgl_bk + timedelta(minutes=30)).strftime('%Y-%m-%d %H:%M:%S')) if id_stat_bayar != 1 else "NULL"
            bukti = esc(f"uploads/bukti_{i}.jpg") if (id_metode != 1 and id_stat_bayar != 1) else "NULL"
            verif = random.randint(1, 2) if id_stat_bayar in (3, 4) else "NULL"
            tgl_verif = esc((tgl_bk + timedelta(hours=1)).strftime('%Y-%m-%d %H:%M:%S')) if verif != "NULL" else "NULL"

            pembayaran_lines.append(
                f"({i}, {id_metode}, {id_stat_bayar}, {total}, {tgl_bayar}, {bukti}, {verif}, {tgl_verif}, NULL){sep}"
            )

        f.write("INSERT INTO booking (kode_booking, id_pelanggan, id_lapangan, id_admin, id_status, tanggal_booking, tanggal_main, jam_mulai, jam_selesai, durasi, harga_per_jam, total_harga, waktu_pembatalan, alasan_pembatalan, catatan) VALUES\n")
        f.write("\n".join(booking_lines) + "\nCOMMIT;\n\n")

        f.write("INSERT INTO pembayaran (id_booking, id_metode, id_status_bayar, jumlah_bayar, tanggal_bayar, bukti_pembayaran, diverifikasi_oleh, tanggal_verifikasi, catatan) VALUES\n")
        f.write("\n".join(pembayaran_lines) + "\nCOMMIT;\n\n")

# --- FILE 1: Master Data + Booking 1 s.d 250.000 ---
print("Membuat data_booking_part1.sql...")
with open('data_booking_part1.sql', 'w', encoding='utf-8') as f1:
    f1.write(f"USE {DB_NAME};\nSET autocommit = 0; SET unique_checks = 0; SET foreign_key_checks = 0;\n\n")
    
    # 2 Admin
    hashed_pw = hashlib.sha256("admin123".encode()).hexdigest()
    f1.write("INSERT INTO user (id_role, nama, email, no_hp, password) VALUES\n")
    f1.write(f"(1, 'Admin Utama', 'admin1@sportcenter.com', '081200000001', '{hashed_pw}'),\n")
    f1.write(f"(1, 'Admin Operasional', 'admin2@sportcenter.com', '081200000002', '{hashed_pw}');\nCOMMIT;\n\n")

    # 1.000 Pelanggan
    f1.write("INSERT INTO pelanggan (nama, no_hp, email, alamat) VALUES\n")
    for i in range(1, 1001):
        nama = esc(f"{fake.first_name()} {fake.last_name()}")
        email = esc(f"pelanggan{i}@example.com") if i % 3 != 0 else "NULL"
        alamat = esc(fake.address().replace("\n", ", ")) if i % 4 != 0 else "NULL"
        sep = ",\n" if i < 1000 else ";\nCOMMIT;\n\n"
        f1.write(f"({nama}, '0857{i:08d}', {email}, {alamat}){sep}")

    # 50 Maintenance
    f1.write("INSERT INTO maintenance (id_lapangan, id_prioritas, id_admin, tanggal_maintenance, deskripsi, biaya, status) VALUES\n")
    for i in range(1, 51):
        tgl = esc((base_date + timedelta(days=random.randint(0, 700))).strftime('%Y-%m-%d'))
        status = esc(random.choice(['Dijadwalkan', 'Dalam Proses', 'Selesai']))
        sep = ",\n" if i < 50 else ";\nCOMMIT;\n\n"
        f1.write(f"({random.randint(1,12)}, {random.randint(1,3)}, {random.randint(1,2)}, {tgl}, 'Perawatan rutin lapangan ke-{i}', {round(random.uniform(50000,1500000),2)}, {status}){sep}")

    write_booking_batches(f1, 1, 250_000, 1000)
    f1.write("SET foreign_key_checks = 1; SET unique_checks = 1; SET autocommit = 1;\n")

# --- FILE 2: Booking 250.001 s.d 500.000 ---
print("Membuat data_booking_part2.sql...")
with open('data_booking_part2.sql', 'w', encoding='utf-8') as f2:
    f2.write(f"USE {DB_NAME};\nSET autocommit = 0; SET unique_checks = 0; SET foreign_key_checks = 0;\n\n")
    write_booking_batches(f2, 250_001, 500_000, 1000)
    f2.write("SET foreign_key_checks = 1; SET unique_checks = 1; SET autocommit = 1;\n")

print("Selesai! Kedua file siap.")