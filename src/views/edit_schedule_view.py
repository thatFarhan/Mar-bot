import discord
from config import NAMA_HARI
from builders.edit_schedule_builder import build_schedule
from database.jadwal_tetap import get_day_schedule_for_masjid, get_clusters_for_day, get_schedule_from_cluster, update_default_pic_with_name
from database.masjid import get_enabled_masjids_from_server

class DaySelector(discord.ui.Select):
    def __init__(self, sholat_chosen: str, tempat_chosen: int):
        self.sholat_chosen = sholat_chosen
        self.tempat_chosen = tempat_chosen

        day_options=[]
        for i, day in enumerate(NAMA_HARI):
            day_options.append(discord.SelectOption(label=day, value=i))

        super().__init__(placeholder="Pilih hari", options=day_options)

    async def callback(self, interaction: discord.Interaction):
        day_number = int(self.values[0])
        clusters = await get_clusters_for_day(day_number, interaction.guild_id)
        await edit_schedule_message(interaction, clusters=clusters, day_number=day_number, sholat_chosen=self.sholat_chosen, tempat_chosen=self.tempat_chosen)

class ClusterSelector(discord.ui.Select):
    def __init__(self, clusters: list, day_number: int):
        self.clusters = clusters
        self.day_number = day_number

        cluster_options=[]
        for cluster in clusters:
            cluster_options.append(discord.SelectOption(label=f"{cluster['nama_masjid']} / {cluster['sholat']}", value=f"{cluster['id_masjid']}/{cluster['sholat']}"))

        super().__init__(placeholder="Pilih cluster", options=cluster_options)

    async def callback(self, interaction: discord.Interaction):
        cluster_chosen = self.values[0].split("/")
        new_tempat = int(cluster_chosen[0])
        new_sholat = cluster_chosen[1]
        await edit_schedule_message(interaction, clusters=self.clusters, day_number=self.day_number, sholat_chosen=new_sholat, tempat_chosen=new_tempat)

class EditButton(discord.ui.Button):
    def __init__(self, clusters: list, day_number: str, sholat_chosen: str, tempat_chosen: int):
        self.clusters = clusters
        self.day_number = day_number
        self.sholat_chosen = sholat_chosen
        self.tempat_chosen = tempat_chosen

        super().__init__(label="Edit cluster", style=discord.ButtonStyle.primary)

    async def callback(self, interaction):
        schedules = await get_schedule_from_cluster(self.day_number, self.sholat_chosen.capitalize(), self.tempat_chosen)
        await interaction.response.send_modal(EditModal(schedules, self.clusters))

class EditModal(discord.ui.Modal):
    def __init__(self, schedules: list, clusters: list):
        self.clusters = clusters
        self.day_number = schedules[0]["hari"]
        self.sholat_chosen = schedules[0]["sholat"]
        self.tempat_chosen = schedules[0]["id_masjid"]
        nama_masjid = schedules[0]["nama_masjid"]
        day_name = NAMA_HARI[self.day_number]

        super().__init__(title=f"{day_name} / {self.sholat_chosen} / {nama_masjid}")

        for schedule in schedules:
            nama_pic = schedule["nama_reg"] if schedule["nama_reg"] else "-"
            self.add_item(
                discord.ui.Label(
                    text=schedule["tugas"],
                    id=schedule["id_jadwal_tetap"],
                    component=discord.ui.TextInput(
                        required=False,
                        default=nama_pic
                    )
                )
            )

    async def on_submit(self, interaction: discord.Interaction):
        for child in self.children:
            if child.component.default.lower() == child.component.value.strip().lower(): continue
            id_jadwal_tetap = child.id
            new_pic = child.component.value.strip()

            await update_default_pic_with_name(id_jadwal_tetap, new_pic)

        await edit_schedule_message(interaction, self.clusters, self.day_number, self.sholat_chosen, self.tempat_chosen)

async def edit_schedule_message(interaction: discord.Interaction, clusters: list, day_number: int, sholat_chosen: str, tempat_chosen: int):
    content=f"# `📝 Edit jadwal hari {NAMA_HARI[day_number]}`"
    embeds=[]
    masjids = await get_enabled_masjids_from_server(interaction.guild_id)
    for masjid in masjids:
        jadwal_harian = await get_day_schedule_for_masjid(day_number, int(masjid["id_masjid"]))
        schedule = build_schedule(jadwal_harian, sholat_chosen, tempat_chosen)
    
        if not schedule: continue
    
        embeds.append(schedule)
    
    await interaction.response.edit_message(
        content=content,
        embeds=embeds,
        view=EditScheduleView(clusters, day_number, sholat_chosen, tempat_chosen)
    )

class EditScheduleView(discord.ui.View):
    def __init__(self, clusters: list, day_number: int, sholat_chosen: str, tempat_chosen: int):
        super().__init__(timeout=None)
        self.clusters = clusters
        self.day_number = day_number
        self.sholat_chosen = sholat_chosen
        self.tempat_chosen = tempat_chosen

        self.add_item(DaySelector(self.sholat_chosen, self.tempat_chosen))
        self.add_item(ClusterSelector(self.clusters, self.day_number))
        self.add_item(EditButton(self.clusters, self.day_number, self.sholat_chosen, self.tempat_chosen))