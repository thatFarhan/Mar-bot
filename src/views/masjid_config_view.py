import discord

class CreateMasjidButton(discord.ui.Button):
    def __init__(self, message_id: int):
        self.message_id = message_id
        super().__init__(style=discord.ButtonStyle.primary, label="Buat Masjid", emoji="1️⃣")

    async def callback(self, interaction):
        from views.create_masjid_modal import CreateMasjidModal

        await interaction.response.send_modal(CreateMasjidModal(self.message_id))

class InsertMembersButton(discord.ui.Button):
    def __init__(self, message_id: int, disabled: bool = False):
        self.message_id = message_id
        super().__init__(style=discord.ButtonStyle.primary, label="Masukkan Anggota", disabled=disabled, emoji="2️⃣")

    async def callback(self, interaction):
        from views.insert_members_modal import InsertMembersModal

        await interaction.response.send_modal(InsertMembersModal(self.message_id))

class CreateScheduleButton(discord.ui.Button):
    def __init__(self, message_id: int, disabled: bool = False):
        self.message_id = message_id
        super().__init__(style=discord.ButtonStyle.primary, label="Buat Jadwal", disabled=disabled, emoji="3️⃣")

    async def callback(self, interaction):
        from database.masjid import get_all_masjids_from_server
        from views.create_schedule_modal import CreateScheduleModal

        masjids = await get_all_masjids_from_server(interaction.guild_id)
        await interaction.response.send_modal(CreateScheduleModal(self.message_id, masjids))

class StartButton(discord.ui.Button):
    def __init__(self, message_id: int, disabled: bool = False):
        self.message_id = message_id
        super().__init__(style=discord.ButtonStyle.green, label="Mulai Bertugas", disabled=disabled, emoji="4️⃣")

    async def callback(self, interaction):
        from database.masjid import get_all_masjids_from_server
        from views.toggle_masjid_modal import ToggleMasjidModal

        masjids = await get_all_masjids_from_server(interaction.guild_id)
        await interaction.response.send_modal(ToggleMasjidModal(masjids))

class BotConfigButton(discord.ui.Button):
    def __init__(self):
        super().__init__(style=discord.ButtonStyle.secondary, label="Buka Bot Config", emoji="⚙️")

    async def callback(self, interaction):
        from database.discord_server import get_bot_config
        from views.botconfig_modal import BotConfigModal

        bot_config = await get_bot_config(interaction.guild_id)
        await interaction.response.send_modal(BotConfigModal(bot_config))

class MasjidConfigView(discord.ui.View):
    def __init__(self, message_id: int, step_1_done: bool = False, step_2_done: bool = False, step_3_done: bool = False):
        super().__init__(timeout=None)
        self.add_item(CreateMasjidButton(message_id))
        self.add_item(InsertMembersButton(message_id, not step_1_done))
        self.add_item(CreateScheduleButton(message_id, not step_2_done))
        self.add_item(StartButton(message_id, not step_3_done))
        self.add_item(BotConfigButton())