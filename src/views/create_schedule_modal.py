import discord
from commands.generate_placeholder_schedule import generate_placeholder_schedule
from events.edit_configurator_message import edit_configurator_message

class CreateScheduleModal(discord.ui.Modal):
    def __init__(self, message_id: int, masjids: list):
        super().__init__(title="Buat Jadwal")
        self.message_id = message_id
        self.masjids = masjids

        select_options = []

        for masjid in masjids:
            select_options.append(
                discord.SelectOption(
                    label=masjid["nama_masjid"], value=f"{masjid['id_masjid']}/{masjid['is_weekly']}"
                )
            )

        self.add_item(
            discord.ui.Label(
                id=0, 
                text="🕌 Pilih Masjid",
                component=discord.ui.Select(
                    placeholder="Pilih Masjid",
                    options=select_options[:25]
                )
            )
        )

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer()
        selected_masjid = self.find_item(0).component.values[0].split("/")
        id_masjid = selected_masjid[0]
        is_weekly = int(selected_masjid[1])
        await generate_placeholder_schedule(interaction.guild_id, id_masjid, is_weekly)
        await edit_configurator_message(interaction, self.message_id, True, True, True)