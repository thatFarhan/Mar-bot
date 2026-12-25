import discord
from config import NAMA_HARI
from builders.edit_schedule_builder import build_schedule
from database.masjid import get_enabled_masjids_from_server
from database.jadwal_tetap import get_day_schedule_for_masjid

class DaySelector(discord.ui.Select):
    def __init__(self):
        options=[]
        for i, day in enumerate(NAMA_HARI):
            options.append(discord.SelectOption(label=day, value=i))

        super().__init__(placeholder="Pilih hari", min_values=1, max_values=1, options=options)

    async def callback(self, interaction: discord.Interaction):
        day_number = self.values[0]
        embeds=[]
        masjids = await get_enabled_masjids_from_server(interaction.guild_id)
        for masjid in masjids:
            jadwal_harian = await get_day_schedule_for_masjid(int(day_number), int(masjid["id_masjid"]))
            schedule = build_schedule(jadwal_harian)
        
            if not schedule: continue
        
            embeds.append(schedule)

        await interaction.response.edit_message(content=f"## 💫 Jadwal hari {NAMA_HARI[int(day_number)]}", embeds=embeds, view=DaySelectorView())

class DaySelectorView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(DaySelector())