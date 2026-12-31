import discord

from views.edit_schedule_view import EditScheduleView
from database.masjid import get_enabled_masjids_from_server
from database.jadwal_tetap import get_day_schedule_for_masjid, get_clusters_for_day
from builders.edit_schedule_builder import build_schedule

async def send_edit_schedule(interaction: discord.Interaction):
    embeds=[]
    masjids = await get_enabled_masjids_from_server(interaction.guild_id)

    if len(masjids) == 0: 
        await interaction.followup.send(content="Jadwal belum ada")
        return
    
    first_masjid = masjids[0]["id_masjid"]
    for masjid in masjids:
        jadwal_harian = await get_day_schedule_for_masjid(0, int(masjid["id_masjid"]))
        schedule = build_schedule(jadwal_harian, "subuh", first_masjid)

        if not schedule: continue

        embeds.append(schedule)

    DAY_NUMBER = 0
    clusters = await get_clusters_for_day(DAY_NUMBER, interaction.guild_id)

    await interaction.followup.send(
        content=f"# `📝 Edit jadwal hari Senin`",
        embeds=embeds,
        view=EditScheduleView(clusters=clusters, day_number=DAY_NUMBER, sholat_chosen="subuh", tempat_chosen=first_masjid)
    )