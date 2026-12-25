import discord
from config import SHOLAT_TUPLE

def build_schedule(jadwal_harian: list, sholat_chosen: str = "", tempat_chosen: int = None):
    id_masjid = jadwal_harian[0]["id_masjid"]
    nama_masjid = jadwal_harian[0]["nama_masjid"]
    schedule_message=discord.Embed(
        title="🕌 " + nama_masjid,
        color=discord.Color.blue() if id_masjid == tempat_chosen else None
    )

    field_values = dict()
    field_values["is_chosen"] = ""

    for sholat in SHOLAT_TUPLE:
        field_values[sholat.capitalize()] = []

    for schedule in jadwal_harian:
        cluster_chosen = sholat_chosen.capitalize() == schedule["sholat"] and tempat_chosen == id_masjid
        nama_reg = schedule["nama_reg"]

        if nama_reg is None: nama_reg = "-"
        tugas = schedule["tugas"]
        field_values[schedule["sholat"]].append(f"{tugas}: **{nama_reg}**" if cluster_chosen else f"{tugas}: {nama_reg}")

        if cluster_chosen:
            field_values["is_chosen"] = schedule["sholat"]

    for sholat in SHOLAT_TUPLE:
        if field_values[sholat.capitalize()]:
            cluster_chosen = field_values["is_chosen"] == sholat.capitalize()
            schedule_message.add_field(
                name=f"➡️ *{sholat.capitalize()}*" if cluster_chosen else f"⬛ {sholat.capitalize()}",
                value="\n".join(field_values[sholat.capitalize()]),
                inline=True
            )

    return schedule_message