import discord
from discord.ext import commands
from discord.ui import View
from dotenv import load_dotenv
import asyncio
import os

# =========================================
# LOAD ENV
# =========================================
load_dotenv()
TOKEN = os.getenv("TOKEN")

# =========================================
# CHANNEL ID
# =========================================
TICKET_CHANNEL_ID = 1511612425999356055

# =========================================
# CATEGORY NAME
# =========================================
CATEGORY_NAME = "🎫 UID WHITELIST SUPPORT"

# =========================================
# INTENTS
# =========================================
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

# =========================================
# BOT READY
# =========================================
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

    bot.add_view(TicketPanel())
    bot.add_view(ClosePanel())

# =========================================
# CLOSE BUTTON
# =========================================
class ClosePanel(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="🔒 CLOSE TICKET",
        style=discord.ButtonStyle.danger,
        custom_id="close_ticket_btn"
    )
    async def close_ticket(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        await interaction.response.send_message(
            "🔒 Ticket Will Close In 5 Seconds...",
            ephemeral=True
        )

        await asyncio.sleep(5)
        await interaction.channel.delete()

# =========================================
# CREATE TICKET BUTTON
# =========================================
class TicketPanel(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="🎫UID WHITELIST TICKET🎫",
        style=discord.ButtonStyle.primary,
        custom_id="create_ticket_btn"
    )
    async def create_ticket(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        try:
            guild = interaction.guild
            user = interaction.user

            existing_ticket = discord.utils.get(
                guild.channels,
                name=f"ticket-{user.name.lower()}"
            )

            if existing_ticket:
                await interaction.response.send_message(
                    f"❌ You Already Have A Ticket:\n{existing_ticket.mention}",
                    ephemeral=True
                )
                return

            category = discord.utils.get(
                guild.categories,
                name=CATEGORY_NAME
            )

            if category is None:
                category = await guild.create_category(CATEGORY_NAME)

            overwrites = {
                guild.default_role: discord.PermissionOverwrite(
                    view_channel=False
                ),

                user: discord.PermissionOverwrite(
                    view_channel=True,
                    send_messages=True,
                    read_message_history=True
                ),

                guild.me: discord.PermissionOverwrite(
                    view_channel=True,
                    send_messages=True,
                    read_message_history=True
                )
            }

            ticket_channel = await guild.create_text_channel(
                name=f"ticket-{user.name}",
                category=category,
                overwrites=overwrites
            )

            embed = discord.Embed(
                title="💎 UID WHITELIST SUPPORT",
                description=(
                    f"Welcome {user.mention} 👋\n\n"
                    f"🎫 Your UID WHITELIST Ticket Has Been Created.\n\n"
                    f"📺 Subscribe Our YouTube Channel\n"
                    f"👍 Like Our Latest Video\n"
                    f"💬 Comment On The Video\n"
                    f"📸 Send Screenshot Proof\n\n"
                    f"🆔 Send Your UID Below\n\n"
                    f"⚡ Support Team Will Assist You Soon.\n"
                    f"💎 Premium Support Active"
                ),
                color=0x8B5CF6
            )

            embed.set_footer(
                text="UID WHITELIST • Premium Support"
            )

            await ticket_channel.send(
                content=user.mention,
                embed=embed,
                view=ClosePanel()
            )

            await ticket_channel.send(
                "━━━━━━━━━━━━━━━━━━━━\n"
                "📺 SUBSCRIBE CHANNEL\n"
                "👍 LIKE LATEST VIDEO\n"
                "💬 COMMENT ON VIDEO\n"
                "📸 SEND SCREENSHOT PROOF\n"
                "🆔 SEND YOUR UID\n"
                "━━━━━━━━━━━━━━━━━━━━"
            )

            await interaction.response.send_message(
                f"✅ Ticket Created Successfully!\n{ticket_channel.mention}",
                ephemeral=True
            )

        except Exception as e:
            print(f"ERROR: {e}")

# =========================================
# PANEL COMMAND
# =========================================
@bot.command()
async def panel(ctx):

    if ctx.channel.id != TICKET_CHANNEL_ID:
        await ctx.send(
            "❌ This Command Only Works In The Ticket Channel."
        )
        return

    embed = discord.Embed(
        title="💎 UID WHITELIST SUPPORT CENTER",
        description=(
            "━━━━━━━━━━━━━━━━━━━━\n"
            "🎫 UID WHITELIST TICKET\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            "📺 Subscribe Channel\n"
            "👍 Like Video\n"
            "💬 Comment Video\n"
            "📸 Send Screenshot Proof\n"
            "🆔 Submit UID\n\n"
            "Click The Button Below\n"
            "To Open Your Private Ticket."
        ),
        color=0x8B5CF6
    )

    embed.set_footer(
        text="UID WHITELIST • Ticket System"
    )

    await ctx.send(
        embed=embed,
        view=TicketPanel()
    )

# =========================================
# RUN BOT
# =========================================
bot.run(TOKEN)