import discord
from views.botconfig_modal import BotConfigModal
from database.discord_server import get_bot_config

class BotConfigButton(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Buka Bot Config", style=discord.ButtonStyle.secondary, emoji="⚙️")
    async def button_botconfig(self, interaction: discord.Interaction, button: discord.ui.Button):
        bot_config = await get_bot_config(interaction.guild_id)
        await interaction.response.send_modal(BotConfigModal(bot_config))