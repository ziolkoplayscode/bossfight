import discord
from discord.ext.commands import Cog
from discord.ext import commands
from helpers.datafiles import make_userfile, get_userfile, set_userfile
import json
from helpers import rpg
from copy import copy

class Basic(Cog):
    def __init__(self, bot):
        self.bot = bot
        self.defaultboss = rpg.boss('None', 0, 0, 'None', 0, 0)
        self.bosses = [rpg.boss('The Archmage', 600, 200, 'Generic', 1, 1)]
        self.emojis = {'hp_friendly':'<:hp_friendly:1480760683023831051>','mana_friendly':'<:mana_friendly:1480760628116455595>','hp_enemy':'<:hp_enemy:1480760637280747611>', 'mana_enemy':'<:mana_enemy:1480760637889187953>'}


    @commands.command(aliases=['options'])
    async def help(self, ctx):
        await ctx.send(
            "**Combat:**\n"+
            "`bossfight attack`: Deals a small amount of damage. May miss/crit.\n"+
            "`bossfight spell [spell]`: Uses some amount of mana to cast a spell of your choice, which have various effects.\n"+
            "`bossfight focus`: Gives a small amount of mana and slightly reduces damage taken.\n"+
            "**Other:**\n"+
            "`bossfight help`: Lists the options for what you can do.\n"+
            "`bossfight status`: Tells the status of the bossfight.\n"+
            "`bossfight record`: Shows the record for lowest rounds to win in this server.\n"+
            "`bossfight spell`: Lists the spells you have available.\n"+
            "`bossfight reset`: **Completely** resets the bossfight."
        )
    
    def user_init(self, userid):

        default = {'level':0, 'exp':0, 'max_health':None, 'max_mana':None, 'health':None, 'mana':None, 'round':0, 'status_effects':[], 'current_boss':self.defaultboss.exportdict(), 'materials':{}}

        userfile = get_userfile(userid, 'player')
        if userfile == {}:
            set_userfile(userid, 'player', json.dumps(default))

    def user_set_value(self, userid, key, value):
        userfile = get_userfile(userid, 'player')
        for n, k in enumerate(key):
            userfile[k] = value[n]
        set_userfile(userid, 'player', json.dumps(userfile))


    @commands.command()
    async def bosslist(self, ctx):
        strings = []
        for boss in self.bosses:
            strings.append(f'**{boss.name}:**\n\t**Class:**\n\t\t`{boss.spell_class}`\n\t**Difficulity:**\n\t\t`{boss.diff}`')
        print(strings)
        await ctx.send("\n".join(strings))

    @commands.command()
    async def attack(self, ctx):
        boss = copy(self.defaultboss)
        userid = ctx.author.id
        userfile = get_userfile(userid, 'player')
        bossdict = userfile['current_boss']
        boss.importdict(bossdict)
        round = userfile['round']
        await ctx.send(boss.attack(1))
        self.user_set_value(ctx.author.id, ['round', 'current_boss'], [round+1, boss.exportdict()])

    @commands.command()
    async def set(self, ctx, *bossname):
        #boss = copy(self.defaultboss)
        userid = ctx.author.id
        userfile = get_userfile(userid, 'player')
        bossdict = userfile['current_boss']
        if bossdict['name'] == 'None':
            for boss in self.bosses:
                if bossname.lower() == boss.exportdict()['name'].lower():
                    self.user_set_value(ctx.author.id, ['current_boss'], [boss.exportdict()])
                    await ctx.send("Boss selected!")
                else:
                    await ctx.send("That's not a boss!")
        else:
            await ctx.send("You already have a boss selected! Reset your data to choose another boss.")
    
    @commands.command()
    async def reset(self, ctx, confirmation=None):
        if confirmation == 'confirm':
            self.user_init(ctx.author.id)
            self.user_set_value(ctx.author.id, ['max_health', 'max_mana', 'health', 'mana', 'round', 'status_effects', 'current_boss', 'materials'], [None, None, None, None, 0, [], self.defaultboss.exportdict(), {}])
            await ctx.send("Data reset.")
        else:
            await ctx.send("You are about to reset your progress! Type `bossfight reset confirm` to reset.")
    
    @commands.command()
    async def status(self, ctx):
        userid = ctx.author.id
        userfile = get_userfile(userid, 'player')
        bossdict = userfile['current_boss']
        round = userfile['round']
        health = userfile['health']
        mana = userfile['mana']
        maxhealth = userfile['max_health']
        maxmana = userfile['max_mana']
        bosshealth = userfile['current_boss']['health']
        bossmana = userfile['current_boss']['mana']
        bossmaxhealth = userfile['current_boss']['max_health']
        bossmaxmana = userfile['current_boss']['max_mana']



        await ctx.send(f"**Round {round} status:**\n\tYou have **{health}/{maxhealth}** {self.emojis['hp_friendly']}, and {mana}/{maxmana} {self.emojis['mana_friendly']}\n\t {bossdict['name']} has {bosshealth}/{bossmaxhealth} {self.emojis['hp_enemy']}, and {bossmana}/{bossmaxmana} {self.emojis['mana_enemy']}")
        


async def setup(bot):
    await bot.add_cog(Basic(bot))

