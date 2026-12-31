from config import bot

# INSERT

async def insert_jadwal_tetap(id_masjid: int, hari: int, sholat: str, tugas: str, tugas_order: int, id_anggota: int):
    async with bot.db.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT IGNORE INTO jadwal_tetap (id_masjid, hari, sholat, tugas, tugas_order, id_anggota) VALUES (%s, %s, %s, %s, %s, %s)",
                (id_masjid, hari, sholat, tugas, tugas_order, id_anggota)
            )

async def insert_many_jadwal_tetap(rows: list):
    async with bot.db.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.executemany(
                "INSERT IGNORE INTO jadwal_tetap (id_masjid, hari, sholat, tugas, tugas_order, id_anggota) VALUES (%s, %s, %s, %s, %s, %s)",
                rows,
            )

# GET

async def get_id_jadwal_tetap_on_day(hari: int, id_masjid: int):
    async with bot.db.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "SELECT id_jadwal_tetap FROM jadwal_tetap WHERE hari = %s AND id_masjid = %s",
                (hari, id_masjid)
            )
            rows = await cur.fetchall()
            return [row["id_jadwal_tetap"] for row in rows]

async def get_day_schedule_for_masjid(hari: int, id_masjid: int):
    async with bot.db.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                """
                SELECT j.sholat, j.tugas, m.id_masjid, m.nama_masjid,
                reg.nama_panggilan AS nama_reg,
                reg.discord_uid AS uid_reg
                FROM jadwal_tetap j
                JOIN masjid m ON j.id_masjid = m.id_masjid
                LEFT JOIN anggota reg ON j.id_anggota = reg.id_anggota
                WHERE j.hari = %s AND j.id_masjid = %s
                ORDER BY j.tugas_order ASC;
                """,
                (hari, id_masjid)
            )
            return await cur.fetchall()

async def get_clusters_for_day(hari: int, id_server: int):
    async with bot.db.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                """
                SELECT DISTINCT j.id_masjid, m.nama_masjid, j.sholat
                FROM jadwal_tetap j
                JOIN masjid m
                ON j.id_masjid = m.id_masjid
                WHERE j.hari = %s AND m.id_server = %s
                ORDER BY j.id_masjid ASC,
                CASE j.sholat
                    WHEN 'Subuh' THEN 1
                    WHEN 'Dzuhur' THEN 2
                    WHEN 'Ashar' THEN 3
                    WHEN 'Maghrib' THEN 4
                    ELSE 5
                END ASC;
                """,
                (hari, id_server)
            )
            return await cur.fetchall()

async def get_schedule_from_cluster(hari: int, sholat: str, id_masjid: int):
    async with bot.db.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                """
                SELECT j.id_jadwal_tetap, j.hari, j.sholat, j.tugas, j.id_anggota, m.id_masjid, m.nama_masjid,
                reg.nama_panggilan AS nama_reg, reg.discord_uid AS uid_reg
                FROM jadwal_tetap j
                JOIN masjid m ON j.id_masjid = m.id_masjid
                LEFT JOIN anggota reg ON j.id_anggota = reg.id_anggota
                WHERE j.hari = %s AND j.sholat = %s AND j.id_masjid = %s
                ORDER BY j.tugas_order ASC;
                """,
                (hari, sholat, id_masjid)
            )
            return await cur.fetchall()

# UPDATE

async def update_default_pic_with_name(id_jadwal_tetap: int, nama_pic: str):
    async with bot.db.acquire() as conn:
        async with conn.cursor() as cur:
            if not nama_pic.strip():
                await cur.execute(
                    "UPDATE jadwal_tetap SET id_anggota = NULL WHERE id_jadwal_tetap = %s",
                    (id_jadwal_tetap,)
                )
            else:
                await cur.execute(
                    """
                    UPDATE jadwal_tetap AS j
                    JOIN (
                        SELECT id_anggota FROM anggota
                        WHERE nama_panggilan LIKE %s
                        ORDER BY id_anggota
                        LIMIT 1
                    ) AS a
                    SET j.id_anggota = a.id_anggota
                    WHERE j.id_jadwal_tetap = %s
                    """,
                    (f"%{nama_pic.strip()}%", id_jadwal_tetap)
                )
            return cur.rowcount
