import random

class player():
    def __init__(self, name, max_health, max_mana, spell_class, dmg_multiplier, diff):
        self.name = name
        self.max_health = max_health
        self.max_mana = max_mana
        self.health = max_health
        self.mana = max_mana
        self.spell_class = spell_class
        self.dmg = dmg_multiplier
        self.diff = diff
        self.statfx = {}

class boss():
    def __init__(self, name, max_health, max_mana, spell_class, dmg_multiplier, diff):
        self.name = name
        self.max_health = max_health
        self.max_mana = max_mana
        self.health = max_health
        self.mana = max_mana
        self.spell_class = spell_class
        self.dmg = dmg_multiplier
        self.diff = diff
        self.statfx = {}
        
    def exportdict(self):
        return {'name':self.name, 'max_health':self.max_health, 'max_mana':self.max_mana, 'health':self.health, 'mana':self.mana, 'spellclass':self.spell_class, 'dmg': self.dmg, 'diff':self.diff, 'statfx':self.statfx}
    def importdict(self, inputdict):
        self.name = inputdict['name']
        self.max_health = inputdict['max_health']
        self.max_mana = inputdict['max_mana']
        self.health = inputdict['health']
        self.mana = inputdict['mana']
        self.spellclass = inputdict['spellclass']
        self.dmg = inputdict['dmg']
        self.diff = inputdict['diff']
        self.statfx = inputdict['statfx']

    def attack(self, multiplier):
        atk = random.choices([0,1,2], weights=[.1,.8,.2], k=1)[0]
        self.health += -((25*multiplier)*atk)
        return f"You attack, dealing {((25*multiplier)*atk)} damage." if atk == 1 else f"You crit, dealing {((25*multiplier)*atk)} damage" if atk == 2 else "You attack, but miss!"
    
    def turn(self):
        pass
        

class spell_class():
    def __init__():
        pass