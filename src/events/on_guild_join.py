import discord
from config import bot
from database.discord_server import insert_guild
from views.configure_channels_view import ConfigureChannelsButton

async def get_inviter(guild: discord.Guild):
    if not guild.me.guild_permissions.view_audit_log:
        return None

    async for entry in guild.audit_logs(limit=10, action=discord.AuditLogAction.bot_add):
        if entry.target.id == guild.me.id:
            return entry.user
    return None

async def send_onboard_message(guild: discord.Guild):
    inviter = await get_inviter(guild)
    mention = f" {inviter.mention}" if inviter else ""
    channel = guild.system_channel or next(
        (c for c in guild.text_channels if c.permissions_for(guild.me).send_messages),
        None,
    )
    if channel:
        embed = discord.Embed(
            title="Terima Kasih telah menambahkan Mar-bot!",
            description="Silahkan tekan tombol di bawah untuk mengonfigurasi channel di server agar Mar-bot bisa bertugas."
        )
        await channel.send(content=mention, embed=embed, view=ConfigureChannelsButton())

@bot.event
async def on_guild_join(guild: discord.Guild):
    await insert_guild(guild.id)
    await send_onboard_message(guild)