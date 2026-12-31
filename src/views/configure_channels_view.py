import discord
from events.configure_server import configure_server
from events.edit_configurator_message import edit_configurator_message

class ConfigureChannelsButton(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Konfigurasi Channel", style=discord.ButtonStyle.primary, custom_id="button_configure_channels")
    async def button_configure_server(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(ConfirmConfigureChannelsModal(interaction.message.id))

class ConfirmConfigureChannelsModal(discord.ui.Modal):
    def __init__(self, message_id):
        self.message_id = message_id
        super().__init__(title="Konfigurasi Channel")
        self.add_item(
            discord.ui.TextDisplay("## Berikut adalah hal-hal yang akan dikonfigurasi:\n- 3 buah role (Admin, Belum Daftar, dan Terdaftar)\n- 5 buah channel (selamat-datang, jadwal-harian, pengingat, permintaan-pengganti, dan khusus-admin)")
        )

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer()
        await configure_server(interaction.guild)
        await edit_configurator_message(interaction, self.message_id)
