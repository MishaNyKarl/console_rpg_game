import os
from random import choice, randint

SIZE = 10

COMPLEXITY_VARIANTS = [1, 2, 3, 4, 5]

HEAD_ARMOR_NAMES = [
    'Straw hat', 'Hat with earflaps', 'Jewish hat', 'Cap',
    'Wool beanie', 'Leather hood', 'Rusty helmet', 'Bike helmet',
    'Iron helmet', 'Steel helmet', 'Spiked helmet', 'Samurai kabuto',
    'Knight visor', 'Gas mask', 'Military helmet', 'Tactical balaclava',
    'Golden crown', 'Bone mask', 'Pirate hat', 'Viking helmet',
    'Wizard hat', 'Hood of shadows', 'Demonic horns', 'Dragon skull helm'
]
BODY_ARMOR_NAMES = [
    'Fabric shirt', 'Sweater', 'T-shirt', 'Leather jacket',
    'Rusty breastplate', 'Chainmail', 'Iron cuirass', 'Steel chestplate',
    'Samurai armor', 'Kevlar vest', 'Tactical vest', 'Bone armor',
    'Golden cuirass', 'Dragon scale mail', 'Demonic chestguard',
    'Robe of the archmage', 'Pirate coat', 'Viking tunic', 'Camouflage jacket',
    'Fireproof suit', 'Radiation suit', 'Cybernetic torso plating'
]
LEGS_ARMOR_NAMES = [
    'Tight pants', 'Linen trousers', 'Leather pants', 'Rusty greaves',
    'Iron leggings', 'Steel greaves', 'Chain leggings', 'Samurai hakama',
    'Kevlar pants', 'Tactical cargo pants', 'Bone leggings', 'Golden greaves',
    'Dragon scale leggings', 'Demonic leggings', 'Pirate trousers',
    'Viking breeches', 'Mage silk pants', 'Cybernetic leg plating'
]
FEET_ARMOR_NAMES = [
    'Jordans', 'Cloth sandals', 'Leather boots', 'Rusty sabatons',
    'Iron boots', 'Steel boots', 'Bone greaves', 'Golden boots',
    'Dragon scale boots', 'Demonic boots', 'Tactical boots', 'Kevlar boots',
    'Samurai waraji', 'Pirate boots', 'Viking boots', 'Mage slippers',
    'Cybernetic foot plating', 'Camouflage sneakers', 'Worker boots'
]
WEAPON_NAMES = [
    'Rusty dagger', 'Kitchen knife', 'Wooden club', 'Rusty sword',
    'Stone axe', 'Iron sword', 'Steel sword', 'Katana', 'Warhammer',
    'Spear', 'Halberd', 'Crossbow', 'Longbow', 'Pistol', 'Revolver',
    'Shotgun', 'Assault rifle', 'Sniper rifle', 'Flamethrower',
    'Magic staff', 'Lightning wand', 'Fireball scepter', 'Bone scythe',
    'Golden sword', 'Dragon fang blade', 'Demonic greatsword',
    'Chainsaw', 'Energy blade', 'Plasma rifle'
]

CLOTHES_NAMES = {'head': HEAD_ARMOR_NAMES, 'body': BODY_ARMOR_NAMES, 'legs': LEGS_ARMOR_NAMES, 'feet': FEET_ARMOR_NAMES}

TREASURE_CATEGORY_VARIANTS = ['head', 'body', 'legs', 'feet', 'weapon', 'health']

table_of_stats = {'armor_for_clothes': {str(i): [i * 10, i * 10 + 15] for i in range(10)}}

player = {
    'name': 'Player',
    'level': 1,
    'clothes': {
        'head': {'name': 'empty', 'armor': 0},
        'body': {'name': 'empty', 'armor': 0},
        'legs': {'name': 'empty', 'armor': 0},
        'feet': {'name': 'empty', 'armor': 0},
    },
    'weapon': {'name': 'stick', 'damage': 10},
    'damage': 0,
    'armor': 0,
    'health': 100,
}

# Generating parts
def gen_enemies(complexity=1):
    start_entities = []
    for i in range(complexity * 5):
        coord = randint(0, SIZE - 1), randint(0, SIZE - 1)
        if coord != (0, 0):
            start_entities.append({'name': 'enemy', 'coord': coord})
    return start_entities

def gen_treasure(complexity=1):
    start_treasure = []
    for i in range(4 * (6 - complexity)):
        coord = randint(0, SIZE - 1), randint(0, SIZE - 1)
        if coord != (0, 0):
            start_treasure.append({'name': 'treasure', 'coord': coord})
    return start_treasure

# Counting stats
def count_damage(weapon):
    sum_damage = weapon['damage']
    return sum_damage

def count_armor(clothes):
    sum_armor = 0
    for i in clothes:
        sum_armor += clothes.get(i)['armor']
    return sum_armor

def update_entity_stats(entity):
    entity['armor'] = count_armor(entity['clothes'])
    entity['damage'] = count_damage(entity['weapon'])
    return entity



# Printing
def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\n" * 100)

def print_entity(entity):
    size_of_name = len(entity['name'])
    print(f"==== {entity['name']} lvl-{entity.get('level')} INFO ====")
    print(f"Health: {entity.get('health', 0)}")
    print(f"Armor: {entity.get('armor', 0)}")
    print(f"Damage: {entity.get('damage', 0)}")
    print("\n--- Weapon ---")
    weapon = entity.get('weapon', {})
    print(f"Name: {weapon.get('name', 'arm')}")
    print(f"Damage: {weapon.get('damage', 'empty')}")
    print("\n--- Clothes ---")
    for part, item in entity.get('clothes', {}).items():
        print(f"{part.capitalize()}: {item['name']} (Armor: {item['armor']})")
    print('=' * (5 + size_of_name + 5 + 5))

def get_entity_lines(entity):
    lines = []
    lines.append(f"==== {entity['name']} lvl-{entity.get('level', 0)} INFO ====")
    lines.append(f"Health: {entity.get('health', 0)}")
    lines.append(f"Armor: {entity.get('armor', 0)}")
    lines.append(f"Damage: {entity.get('damage', 0)}")
    lines.append("")
    lines.append("--- Weapon ---")
    weapon = entity.get('weapon', {})
    lines.append(f"Name: {weapon.get('name', 'empty')}")
    lines.append(f"Damage: {weapon.get('damage', 0)}")
    lines.append("")
    lines.append("--- Clothes ---")
    for part, item in entity.get('clothes', {}).items():
        lines.append(f"{part.capitalize()}: {item['name']} (Armor: {item['armor']})")
    lines.append("=" * 25)
    return lines

def print_entities_side_by_side(entity1, entity2, padding=5):
    lines1 = get_entity_lines(entity1)
    lines2 = get_entity_lines(entity2)

    max_lines = max(len(lines1), len(lines2))
    lines1 += [""] * (max_lines - len(lines1))
    lines2 += [""] * (max_lines - len(lines2))

    for l1, l2 in zip(lines1, lines2):
        print(f"{l1:<40}{' ' * padding}{l2}")

def print_field(field):
    print('__________________________________________________')
    for i in field:
        print(i)
    print('__________________________________________________')


# Some entities
def create_enemy(level):
    possible_level = randint(level - 2 if level - 2 > 0 else 1, level + 2)
    possible_armor_for_clothes = table_of_stats['armor_for_clothes'][str(possible_level)]
    enemy = {
        'name': 'Enemy',
        'level': possible_level,
        'clothes': {
            'head': {'name': choice(HEAD_ARMOR_NAMES), 'armor': randint(possible_armor_for_clothes[0], possible_armor_for_clothes[1])},
            'body': {'name': choice(BODY_ARMOR_NAMES), 'armor': randint(possible_armor_for_clothes[0], possible_armor_for_clothes[1])},
            'legs': {'name': choice(LEGS_ARMOR_NAMES), 'armor': randint(possible_armor_for_clothes[0], possible_armor_for_clothes[1])},
            'feet': {'name': choice(FEET_ARMOR_NAMES), 'armor': randint(possible_armor_for_clothes[0], possible_armor_for_clothes[1])},
        },
        'weapon': {'name': choice(WEAPON_NAMES), 'damage': randint(possible_armor_for_clothes[0], possible_armor_for_clothes[1])},

        'health': randint(30, 80),
    }
    enemy = update_entity_stats(enemy)
    return enemy

def create_treasure(level, treasure_type):
    possible_level = randint(level - 2 if level - 2 > 0 else 1, level + 2)
    possible_armor_for_clothes = table_of_stats['armor_for_clothes'][str(possible_level)]
    match treasure_type:
        case 'health':
            treasure = {'name': 'Healing potion', 'health': randint(10, possible_level * 10)}
        case 'weapon':
            treasure = {'name': choice(WEAPON_NAMES), 'damage': randint(possible_armor_for_clothes[0], possible_armor_for_clothes[1])}
        case _:
            treasure = {'name': choice(CLOTHES_NAMES[treasure_type]), 'armor': randint(possible_armor_for_clothes[0], possible_armor_for_clothes[1])}
    return treasure








def find_player_coord(field):
    for i in range(SIZE):
        for j in range(SIZE):
            if field[i][j] == 'P':
                return i, j


def clean_last_pos(field, position):
    field[position[0]][position[1]] = '_'
    return field

def hit_entity(who, whom):
    who_health = who.get('health')
    who_armor = who.get('armor')
    who_damage = who.get('damage')

    whom_health = whom.get('health')
    whom_armor = whom.get('armor')
    whom_damage = whom.get('damage')

    attack_damage = max(0, who_damage - whom_armor // 10)
    whom['health'] -= attack_damage
    clear_console()
    print(f"{who.get('name')} attacked {whom.get('name')} for {attack_damage} damage!")
    if whom['health'] < 0:
        print(f"{who.get('name')} won {whom.get('name')}!")
        return True
    return False


def fight(player):
    clear_console()
    player = update_entity_stats(player)
    print('Fight is starting...\n')
    enemy = create_enemy(player.get('level'))
    chance_to_escape = ['fail' for i in range(enemy.get('level'))] + ['luck' for i in range(player.get('level'))]
    fight_going = True

    while fight_going:
        print_entities_side_by_side(player, enemy)
        print('1. Hit enemy\n2. Escape the battle')
        player_choice = input('What do you want to do: ')
        match player_choice:
            case '1':
                killed = hit_entity(player, enemy)
                if killed:
                    player['level'] += 1
                    getting_treasure(player)
                    fight_going = False
            case '2':
                result = choice(chance_to_escape)
                if result == 'luck':
                    print('Luck!!! You escaped Enemy!')
                    return True
                else:
                    print('Oh no( You can\'t escape Enemy')
        player_killed = hit_entity(enemy, player)
        if player_killed:
            return False
    return True


def getting_treasure(player):
    print_entity(player)
    print('You found a treasure!\n')

    treasure_type = choice(TREASURE_CATEGORY_VARIANTS)
    treasure = create_treasure(player.get('level', 1), treasure_type)

    message = f"You got {treasure.get('name')} for {treasure_type}!"
    if treasure_type == 'weapon':
        message += f" It has {treasure.get('damage')} damage."
    elif treasure_type == 'health':
        message += f" It healed you for {treasure.get('health')} points!"
    else:
        message += f" It has {treasure.get('armor')} armor."

    print(message)
    print('1. Get it\n2. Throw away')
    players_choice = input("Do you want to take it up?: ")
    print()
    match players_choice:
        case '1':
            if treasure_type == 'weapon':
                player['weapon'] = treasure
            elif treasure_type == 'health':
                player['health'] += treasure['health']
            else:
                player['clothes'][treasure_type] = treasure
            player = update_entity_stats(player)
            print_entity(player)
        case '2':
            print('Nothing changed')
    input('Press Enter to continue: ')


def try_to_move_player(field, way, player):
    directions = {
        'left': (0, -1),
        'right': (0, 1),
        'up': (-1, 0),
        'down': (1, 0)
    }
    if way not in directions:
        return field, False

    player_x, player_y = find_player_coord(field)
    dx, dy = directions[way]
    target_x, target_y = player_x + dx, player_y + dy

    env = find_env(field)
    target = env.get(way)

    if not target:
        return field, False

    if target == 'E':
        if not fight(player):
            return field, 'dead'

    if target == 'T':
        clear_console()
        getting_treasure(player)

    field[target_x][target_y] = 'P'
    clean_last_pos(field, (player_x, player_y))
    return field, True


def gen_field(size, enemies, treasures):
    field = [['_' for j in range(size)] for i in range(size)]
    field[0][0] = 'P'
    for treasure in treasures:
        if treasure['name'] == 'treasure':
            entity_coord = treasure['coord']
            field[entity_coord[0]][entity_coord[1]] = 'T'

    for enemy in enemies:
        if enemy['name'] == 'enemy':
            entity_coord = enemy['coord']
            field[entity_coord[0]][entity_coord[1]] = 'E'

    return field


def find_env(field):
    player_coord = find_player_coord(field)

    left_from_player = field[player_coord[0]][player_coord[1] - 1] if player_coord[1] != 0 else False
    right_from_player = field[player_coord[0]][player_coord[1] + 1] if player_coord[1] != len(field) - 1 else False
    down_from_player = field[player_coord[0] + 1][player_coord[1]] if player_coord[0] != len(field) - 1 else False
    up_from_player = field[player_coord[0] - 1][player_coord[1]] if player_coord[0] != 0 else False

    env = {'left': left_from_player, 'right': right_from_player, 'down': down_from_player, 'up': up_from_player}
    return env


def interact_with_smth(env):
    return



def start():
    print('Hello, It is a simple console game)')

    complexity = 0
    while complexity not in COMPLEXITY_VARIANTS:
        complexity = int(input('Choose complexity of a game from 1 to 5: '))

    FIELD = gen_field(SIZE, gen_enemies(complexity), gen_treasure(complexity))

    playing = True
    moved = True
    while playing:
        moving_options = {'1': 'up', '2': 'right', '3': 'down', '4': 'left'}
        clear_console()
        if not moved:
            print("\nYou can't move there!")
        print_field(FIELD)
        options = """1. Move up\n2. Move right\n3. Move down\n4. Move left"""
        print(options)
        player_choice = input('Choose, what do you want to do: ')
        if player_choice in moving_options:
            moved = try_to_move_player(FIELD, moving_options[player_choice], player)[1]
        if moved == 'dead':
            print("Oh, no! You are dead(")
            playing = False

start()