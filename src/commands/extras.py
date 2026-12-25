import discord
from discord import app_commands
from config import bot, SHOLAT_TITLE
from server_config import GUILD_ID
from global_vars import global_vars
from repository.loader import jadwal
from views.day_selector import DaySelectorView
from builders.edit_schedule_builder import build_schedule
from database.masjid import get_enabled_masjids_from_server
from database.jadwal_tetap import get_day_schedule_for_masjid

@bot.tree.command(name="jadwalsholat", description="Menampilkan jadwal sholat untuk bulan ini pada tanggal tertentu", guild=GUILD_ID)
async def jadwalsholat(interaction: discord.Interaction, tanggal: str):
    if tanggal == "today":
        target_date=global_vars.system_day

    elif tanggal == "tomorrow":
        target_date=global_vars.system_day + 1

    else:
        try:
            target_date=int(tanggal) - 1
        except ValueError:
            await interaction.response.send_message("Parameter harus berupa angka atau 'Hari ini' / 'Besok'", ephemeral=True)
            return
        
    if target_date > len(jadwal.jadwal_sholat) - 1:
        await interaction.response.send_message("Tanggal tidak bisa melebihi tanggal terakhir bulan ini", ephemeral=True)
        return
    
    if target_date < 0:
        await interaction.response.send_message("Tanggal harus lebih dari 1", ephemeral=True)
        return

    embed=discord.Embed(
        title=f"🕌 Jadwal Sholat {jadwal.jadwal_sholat[target_date]['hari']}, {jadwal.jadwal_sholat[target_date]['tanggal_lengkap']}"
    )

    for sholat in SHOLAT_TITLE:
        if sholat not in jadwal.jadwal_sholat[target_date]:
            continue

        embed.add_field(
            name=SHOLAT_TITLE[sholat],
            value=jadwal.jadwal_sholat[target_date][sholat],
            inline=True
        )

    await interaction.response.send_message(embed=embed)

@jadwalsholat.autocomplete("tanggal")
async def hari_autocomplete(interaction: discord.Interaction, tanggal: str):
    choices=[
        app_commands.Choice(name="Hari ini", value="today"),
        app_commands.Choice(name="Besok", value="tomorrow")
    ]

    return choices

@bot.tree.command(name="jadwalpetugas", description="Menampilkan jadwal petugas", guild=GUILD_ID)
async def jadwalpetugass(interaction: discord.Interaction):
    embeds=[]
    masjids = await get_enabled_masjids_from_server(interaction.guild_id)
    for masjid in masjids:
        jadwal_harian = await get_day_schedule_for_masjid(global_vars.system_date.weekday(), int(masjid["id_masjid"]))
        schedule = build_schedule(jadwal_harian)
    
        if not schedule: continue
    
        embeds.append(schedule)

    await interaction.response.send_message(content=f"## 💫 Jadwal hari {global_vars.system_day_name}", embeds=embeds, view=DaySelectorView())