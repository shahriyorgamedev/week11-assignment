# Format: {Spell: {"base_cost": int, "type": str}}
spells = {
    "Fireball": {"base_cost": 10, "type": "Mage"},
    "Heal":     {"base_cost": 5,  "type": "Cleric"}
}

# Format: {Name: {"mana": float, "class": str}}
players = {
    "Gandalf": {"mana": 50.0, "class": "Mage"},  # Half cost for Mage spells
    "Aragorn": {"mana": 20.0, "class": "Warrior"} # Full cost
}

actions = [
    ("Gandalf", "Fireball", 4), # Valid. Cost: (4*10)/2 = 20. Rem: 30.
    ("Aragorn", "Heal", 5),     # Error: Cost 25 > 20. (Full cost because Warrior != Cleric)
    ("Legolas", "Arrow", 1),    # Error: Player not found.
    ("Gandalf", "IceBeam", 1),  # Error: Unknown spell.
    ("Gandalf", "Fireball", -1) # Error: Power level must be positive integer.
]



def cast_spell(players_db, spellbook, player_name, spell_name, power_level):
    if player_name not in players_db:
        raise KeyError ('Player not found')
    
    if spell_name not in spellbook:
        raise KeyError ('Unknown spell')
    
    if type(power_level) != int or power_level < 1:
        raise ValueError ('Power level must be positive integer')  
    
    player_class = players_db[player_name]['class']
    base_cost = spellbook[spell_name]["base_cost"]
    mana_cost = power_level * base_cost
    player_mana = players_db[player_name]['mana']
    spell_type = spellbook[spell_name]['type']

    if player_class == spell_type:
        mana_cost /= 2
    
    if player_mana < mana_cost:
        raise ValueError ('Not enough mana')
    else:
        players_db[player_name]["mana"] -= mana_cost
    return mana_cost



def process_combat_turn(players_db, spellbook, action_list):

    total_mana_consumed = 0
    fizzled_spells = 0

    for player_name, spell_name, power_level in action_list:
        try:
            mana_cost = cast_spell(players_db,spellbook,player_name,spell_name,power_level)         
            total_mana_consumed += mana_cost
        except KeyError as er:
            print(f'Cast failed for {player_name}: {er}')
            fizzled_spells += 1
        except ValueError as er:
            print(f'Cast failed for {player_name}: {er}')
            fizzled_spells += 1

    return {'total_mana_consumed': total_mana_consumed, 'fizzled_spells': fizzled_spells}

print(process_combat_turn(players,spells,actions))