import discord
from database.masjid import toggle_masjid
from database.discord_server import get_channel
from events.daily_schedule import write_pics_weekahead, send_daily_schedule
from events.reminder import set_reminders

class ToggleMasjidModal(discord.ui.Modal):
    def __init__(self, masjids: list):
        super().__init__(title="Aktifkan Masjid")
        self.masjids = masjids

        select_options = []

        for masjid in masjids:
            select_options.append(
                discord.SelectOption(
                    label=masjid["nama_masjid"], 
                    value=masjid["id_masjid"],
                    default=masjid["masjid_enabled"]
                )
            )

        self.add_item(
            discord.ui.Label(
                id=0, 
                text="🕌 Pilih Masjid untuk Diaktifkan",
                component=discord.ui.Select(
                    placeholder="Pilih Masjid",
                    options=select_options[:25],
                    min_values=0,
                    max_values=len(select_options[:25]),
                    required=False
                )
            )
        )

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        toggle_on_str = self.find_item(0).component.values
        toggle_on_int = [int(x) for x in toggle_on_str]
        toggle_options = dict()

        for masjid in self.masjids:
            toggle_options[masjid["id_masjid"]] = masjid["id_masjid"] in toggle_on_int

        content = "Pengaturan masjid telah diubah\n"
        for idx, (id_masjid, option) in enumerate(toggle_options.items()):
            await toggle_masjid(id_masjid, option)
            content += f"- {self.masjids[idx]['nama_masjid']} - "
            content += "**Aktif**\n" if option else "**Non-aktif**\n"

        if toggle_on_str:
            await write_pics_weekahead()
            await set_reminders(interaction.guild_id)
            schedule_channel = await get_channel("daily_schedule_channel", interaction.guild_id)
            await send_daily_schedule(interaction.guild_id, schedule_channel)

        await interaction.followup.send(content, ephemeral=True)

        