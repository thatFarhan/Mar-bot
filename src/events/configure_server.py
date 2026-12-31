import discord
from database.discord_server import update_channel, ChannelTypeEnum

async def create_roles(guild: discord.Guild):
    admin_permission = discord.Permissions(administrator=True)

    admin_exists = discord.utils.get(guild.roles, name="Admin")
    registered_exists = discord.utils.get(guild.roles, name="Terdaftar")
    unregistered_exists = discord.utils.get(guild.roles, name="Belum Daftar")

    if not admin_exists:
        await guild.create_role(
            name="Admin",
            color=discord.Color.red(),
            mentionable=True,
            permissions=admin_permission,
            hoist=True
        )

    if not registered_exists:
        await guild.create_role(
            name="Terdaftar",
            color=discord.Color.green(),
            mentionable=True,
        )

    if not unregistered_exists:
        await guild.create_role(
            name="Belum Daftar",
            color=discord.Color.light_grey(),
            mentionable=True,
        )

async def create_channels(guild: discord.Guild):
    registered_role = discord.utils.get(guild.roles, name="Terdaftar")
    registered_channels_rules = {
        guild.default_role: discord.PermissionOverwrite(view_channel=False),
        guild.me: discord.PermissionOverwrite(view_channel=True),
        registered_role: discord.PermissionOverwrite(view_channel=True)
    }

    admin_role = discord.utils.get(guild.roles, name="Admin")
    admin_channel_rules = {
        guild.default_role: discord.PermissionOverwrite(view_channel=False),
        guild.me: discord.PermissionOverwrite(view_channel=True),
        admin_role: discord.PermissionOverwrite(view_channel=True)
    }

    marbot_category = await guild.create_category(name="Ruang Mar-bot")
    await marbot_category.move(beginning=True)

    welcome_channel = await guild.create_text_channel(
        name="👋-selamat-datang",
        category=marbot_category
    )
    daily_schedule_channel = await guild.create_text_channel(
        name="📜-jadwal-harian",
        overwrites=registered_channels_rules,
        category=marbot_category
    )
    reminders_channel = await guild.create_text_channel(
        name="⏰-pengingat",
        overwrites=registered_channels_rules,
        category=marbot_category
    )
    sub_requests_channel = await guild.create_text_channel(
        name="💰-permintaan-pengganti",
        overwrites=registered_channels_rules,
        category=marbot_category
    )
    admin_channel = await guild.create_text_channel(
        name="⛔-khusus-admin",
        overwrites=admin_channel_rules,
        category=marbot_category
    )

    await update_channel(ChannelTypeEnum.Welcome.value, guild.id, welcome_channel.id)
    await update_channel(ChannelTypeEnum.Jadwal.value, guild.id, daily_schedule_channel.id)
    await update_channel(ChannelTypeEnum.Pengingat.value, guild.id, reminders_channel.id)
    await update_channel(ChannelTypeEnum.Pengganti.value, guild.id, sub_requests_channel.id)
    await update_channel(ChannelTypeEnum.Admin.value, guild.id, admin_channel.id)

async def configure_server(guild: discord.Guild):
    await create_roles(guild)
    await create_channels(guild)