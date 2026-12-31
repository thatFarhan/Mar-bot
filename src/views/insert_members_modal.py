import discord
from database.anggota import insert_many_anggota
from events.edit_configurator_message import edit_configurator_message

class InsertMembersModal(discord.ui.Modal):
    def __init__(self, message_id: int = None):
        self.message_id = message_id
        super().__init__(title="Buat Masjid")

        self.add_item(
            discord.ui.Label(
                id=0,
                text="👨‍👩‍👧‍👦 Nama Lengkap Anggota",
                description="Masukkan nama lengkap anggota secara berurutan",
                component=discord.ui.TextInput(
                    style=discord.TextStyle.paragraph
                )
            )
        )

        self.add_item(
            discord.ui.Label(
                id=1,
                text="👨‍👩‍👧‍👦 Nama Panggilan Anggota",
                component=discord.ui.TextInput(
                    style=discord.TextStyle.paragraph
                )
            )
        )

    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer()
        full_names = self.find_item(0).component.value.strip().split("\n")
        nicknames = self.find_item(1).component.value.strip().split("\n")
        nicknames_no_dupes = list(dict.fromkeys(nicknames))

        if len(full_names) != len(nicknames_no_dupes):
            await interaction.followup.send(f"Jumlah nama lengkap tidak sama dengan nama panggilan. Coba lagi", ephemeral=True)
            return

        if len(nicknames) != len(nicknames_no_dupes):
            await interaction.followup.send(f"Ada nama panggilan duplikat. Coba lagi", ephemeral=True)
            return

        rows = []
        for i in range(len(nicknames_no_dupes)):
            rows.append((interaction.guild_id, nicknames_no_dupes[i], full_names[i]))

        await insert_many_anggota(rows)
        if self.message_id:
            await edit_configurator_message(interaction, self.message_id, step_1_done=True, step_2_done=True)
        else:
            await interaction.followup.send_message("Berhasil menambahkan anggota ke dalam database.", ephemeral=True)