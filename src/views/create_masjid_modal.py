import discord
from database.masjid import insert_masjid
from events.edit_configurator_message import edit_configurator_message

class CreateMasjidModal(discord.ui.Modal):
    def __init__(self, message_id: int = None):
        self.message_id = message_id
        super().__init__(title="Buat Masjid")

        self.add_item(
            discord.ui.Label(
                id=0,
                text="🕌 Nama Masjid",
                component=discord.ui.TextInput(
                    default="Masjid ",
                    placeholder="Masjid ..."
                )
            )
        )

        self.add_item(
            discord.ui.Label(
                id=1,
                text="📜 Mode Jadwal",
                component=discord.ui.RadioGroup(
                    options=[
                        discord.RadioGroupOption(label="Mingguan", value="1"),
                        discord.RadioGroupOption(label="Bulanan", value="0")
                    ]
                )
            )
        )

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer()
        nama_masjid = self.find_item(0).component.value
        # TODO: uncomment when monthly schedule is fully supported
        # is_weekly = int(self.find_item(1).component.value)
        is_weekly = 1

        await insert_masjid(nama_masjid, is_weekly, interaction.guild_id)
        if self.message_id:
            await edit_configurator_message(interaction, self.message_id, step_1_done=True)
        else:
            await interaction.followup.send_message(f"Berhasil menambahkan {nama_masjid} ke dalam database.", ephemeral=True)