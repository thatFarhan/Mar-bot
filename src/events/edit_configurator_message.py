import discord
from views.masjid_config_view import MasjidConfigView

async def edit_configurator_message(interaction: discord.Interaction, message_id: int, step_1_done: bool = False, step_2_done: bool = False, step_3_done: bool = False):
    emoji_1 = "✅" if step_1_done else "⬛"
    emoji_2 = "✅" if step_2_done else "⬛"
    emoji_3 = "✅" if step_3_done else "⬛"
    desc = f"""**Lanjutkan dengan mengikuti langkah langkah di bawah ini:**
    {emoji_1} Buat Masjid
    {emoji_2} Masukkan Anggota
    {emoji_3} Buat Jadwal"""
    embed = discord.Embed(
        title="Server Telah Dikonfigurasi!",
        description=desc
    )
    await interaction.followup.edit_message(message_id=message_id, embed=embed, view=MasjidConfigView(message_id, step_1_done, step_2_done, step_3_done))