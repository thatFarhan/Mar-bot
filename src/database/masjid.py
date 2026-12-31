from config import bot

# INSERT

async def insert_masjid(nama_masjid: str, is_weekly: bool, id_server: int):
    async with bot.db.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO masjid (nama_masjid, is_weekly, id_server) VALUES (%s, %s, %s)",
                (nama_masjid, is_weekly, id_server)
            )

# GET

async def get_all_id_masjid_and_is_weekly():
    async with bot.db.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT id_masjid, is_weekly FROM masjid WHERE masjid_enabled")
            return await cur.fetchall()

async def get_enabled_masjids_from_server(id_server: int):
    async with bot.db.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT id_masjid, nama_masjid FROM masjid WHERE id_server = %s AND masjid_enabled", (id_server))
            return await cur.fetchall()

async def get_all_masjids_from_server(id_server: int):
    async with bot.db.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT id_masjid, nama_masjid, is_weekly, masjid_enabled FROM masjid WHERE id_server = %s", (id_server))
            return await cur.fetchall()

# UPDATE

async def toggle_masjid(id_masjid: int, enable: bool):
    async with bot.db.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "UPDATE masjid SET masjid_enabled = %s WHERE id_masjid = %s",
                (enable, id_masjid)
            )
            return cur.rowcount