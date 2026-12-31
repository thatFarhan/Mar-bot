import discord
from config import SHOLAT_TUPLE
from database.anggota import get_all_anggota_from_server
from database.jadwal_tetap import insert_many_jadwal_tetap

async def generate_placeholder_schedule(guild_id: int, id_masjid: int, is_weekly: bool):
    all_anggota = await get_all_anggota_from_server(guild_id)
    if is_weekly:
        loop_range = 7
    else:
        loop_range = 31

    TUGAS_TUPLE = ("Muadzin", "Imam", "Badal")
    rows = []
    anggota_i = 0
    for day_number in range(loop_range):
        for sholat in SHOLAT_TUPLE:
            for tugas_order, tugas in enumerate(TUGAS_TUPLE):
                if anggota_i >= len(all_anggota):
                    anggota_i = 0
                id_anggota = all_anggota[anggota_i]["id_anggota"]
                rows.append((id_masjid, day_number, sholat.capitalize(), tugas, tugas_order, id_anggota))
                anggota_i += 1

    await insert_many_jadwal_tetap(rows)