import time
import random

# СТРОКИ
GREETING_MSG = """
                                  |>>>
                                  |
                    |>>>      _  |  _         |>>>   КНЯЖЕСТВО БАН
                    |        |;| |;| |;|        |      ДЕМОНЫ ПРАВЯТ ЗДЕСЬ
                _  |  _    \\.    .  /    _  |  _   где тьма стала законом
               |;||;||;|    \\:. ,  /    |;||;||;|  и земля помнит кровь
               \\..      /    ||;   . |    \\.    .  /   леса шепчут имена мёртвых
                \\.  ,  /     ||:  .  |     \\:  .  /    под гнилым небом
                 ||:   |_   _ ||_ . _ | _   _||:   |     восходит династия БАН
                 ||:  .||||;||;||;||;|_|;||:.  |     из пепла и костей
                 ||:   ||.    .     .      . ||:  .|     запечатанная страхом веков
                 ||: . || .     . .   .  ,   ||:   |       \,/
                 ||:   ||:  ,  ___   .   ||: , |            /`\\
                 ||:   || .   /+++++++\    . ||:   |     ХРАМ СОЛНЦА ДАЛЕКО ВО ТЬМЕ
                 ||:   ||.    |+++++++| .    ||: . |     ЛЮДИ МОЛЯТСЯ — НО ИХ НЕ СЛЫШАТ
              _ ||: . ||: ,  |+++++++|.  . _||   |      ПЕЩЕРЫ ДЫШАТ ПОД МИРОМ
     __--~    '--~~__|.    |+++++__|----~    ~---,    КАТАКОМБЫ ПОМНЯТ ТВОЁ ИМЯ      ___
---                   ---__|,--'                  ~----___-'   `----~

=================             
1. НАЧАТЬ ИГРУ
2. ВЫЙТИ
================="""

CLASS_SELECTION_MSG = """
Выберите класс с которым хотите начать игру:
1. Рыцарь
2. Маг
3. Лучник
4. Нищий
"""

KNIGHT_SELECTION_MSG = """
[ РЫЦАРЬ ]
Когда-то ты был щитом пограничного ордена Бан. Ты видел, как крепости падали не от мечей, 
а от шёпота демонов. Теперь твой долг — либо искупить предательство командования, либо 
утонуть в крови вместе с этим княжеством.
"""

MAGE_SELECTION_MSG = """
[ МАГ ]
Тебя обучали в запретной башне, где книги шепчут в темноте. Однажды ты прочёл заклинание, 
которое не должен был понимать человек — и башня перестала отвечать на твои вопросы. 
С тех пор магия отвечает тебе… но уже не как союзник.
"""

ARCHER_SELECTION_MSG = """
[ ЛУЧНИК ]
Ты вырос в лесах, где стрелы не возвращаются. Говорят, там охотятся не звери, а то, 
что умеет носить их шкуру. Ты никогда не промахиваешься — потому что промах означает 
смерть в ответ.
"""

BEGGAR_SELECTION_MSG = """
[ НИЩИЙ ]
Ты - нищий. Тебя даже демоны не считают угрозой — пока.
"""


player = {
    "hp": 0,
    "dmg": 0,
    "def": 0,
    "weapon": {
        "name": "",
        "dmg": 0,
    },
    "equipment": {
        "name": "",
        "def": 0,

    },
    "item": "",
    "balance": 0,
    "current_location": ""
}

LOCATIONS = {
    "castle": "Замок",
    "dark_forest": "Тёмный лес",
    "caves": "Пещеры",
    "catacombs": "Катакомбы",
    "village": "Деревня",
    "shrine": "Храм"
}

CLASSES = {
    "knight": "Рыцарь",
    "mage": "Маг",
    "archer": "Лучник",
    "beggar": "Нищий"
}

ENEMIES = {
    "Замок": [
        {"name": "Крыса", "dmg": 5, "def": 0, "hp": 15, "coins": (0, 3)},
        {"name": "Вор", "dmg": 15, "def": 7, "hp": 45, "coins": (0, 20)},
        {"name": "Гневный Рыцарь", "dmg": 25, "def": 14, "hp": 70, "coins": (15, 30)},
    ],
    "Темный лес": [
        {"name": "Гоблин", "dmg": 10, "def": 3, "hp": 25, "coins": (0, 10)},
        {"name": "Разбойник", "dmg": 17, "def": 10, "hp": 55, "coins": (10, 25)},
        {"name": "Медведь", "dmg": 32, "def": 24, "hp": 85, "coins": (30, 60)},
    ],
    "Пещеры": [
        {"name": "Летучая мышь", "dmg": 3, "def": 0, "hp": 10, "coins": (0, 3)},
        {"name": "Скелет-воин", "dmg": 17, "def": 5, "hp": 35, "coins": (0, 8)},
        {"name": "Скелет-лучник", "dmg": 22, "def": 0, "hp": 35, "coins": (0, 10)},
        {"name": "Гигантский скелет", "dmg": 32, "def": 15, "hp": 85, "coins": (0, 15)},
    ],
    "Катакомбы": [
        {"name": "Чёрт", "dmg": 8, "def": 4, "hp": 20, "coins": (0, 16)},
        {"name": "Низший Демон", "dmg": 17, "def": 10, "hp": 35, "coins": (5, 35)},
        {"name": "Архидемон", "dmg": 25, "def": 20, "hp": 50, "coins": (20, 65)},
        {"name": "Вельзевул", "dmg": 66, "def": 66, "hp": 666, "coins": (6666)},
    ],
    "Деревня": [
        {"name": "Зомби", "dmg": 10, "def": 3, "hp": 25, "coins": (0, 10)},
        {"name": "Зомби-мясник", "dmg": 22, "def": 20, "hp": 45, "coins": (0, 15)},
        {"name": "Ведьма", "dmg": 32, "def": 6, "hp": 85, "coins": (0, 30)},
    ],
    "Храм": [
        {"name": "Одержимый служитель", "dmg": 20, "def": 0, "hp": 30, "coins": (0, 8)},
        {"name": "Святой отец", "dmg": 35, "def": 25, "hp": 55, "coins": (0, 14)},
        {"name": "Инквизитор", "dmg": 59, "def": 30, "hp": 85, "coins": (0, 60)},
    ],
}

while True:
    print(GREETING_MSG)

    menu_choice = int(input(">>> "))
    if menu_choice == 1:
        print("\033[H\033[2J", end="", flush=True) # Очищает консоль

        print(CLASS_SELECTION_MSG)
        class_choice = int(input(">>> "))

        if class_choice == 1:
            player["hp"] = 100
            player["dmg"] = 30
            player["def"] = 10
            player["itrm"] = "hp_poiton"
            player["weapon"] = {
                "name": "Ржавый меч",
                "dmg": 1.1
            }
            player["equipment"] = {
                "name": "Старая кольчуга",
                "def": 1.05
            }

            print("\033[H\033[2J", end="", flush=True) # Очищает консоль
            print(KNIGHT_SELECTION_MSG)

        elif class_choice == 2:
            player["hp"] = 75
            player["dmg"] = 40
            player["def"] = 6
            player["itrm"] = "hp_poiton"
            player["weapon"] = {
                "name": "Посох",
                "dmg": 1.4
            }
            player["equipment"] = {
                "name": "Маньтия",
                "def": 1.02
            }

            print("\033[H\033[2J", end="", flush=True) # Очищает консоль
            print(MAGE_SELECTION_MSG)

        elif class_choice == 3:
            player["hp"] = 85
            player["dmg"] = 28
            player["def"] = 15
            player["itrm"] = "hp_poiton"
            player["weapon"] = {
                "name": "Лук",
                "dmg": 1.2
            }
            player["equipment"] = {
                "name": "Кожанная броня",
                "def": 1.03
            }

            print("\033[H\033[2J", end="", flush=True) # Очищает консоль
            print(ARCHER_SELECTION_MSG)

        elif class_choice == 4:
            player["hp"] = 50
            player["dmg"] = 20
            player["def"] = 3
            player["itrm"] = "hp_poiton"
            player["weapon"] = {
                "name": "Дубина(Просто палка)",
                "dmg": 0.5
            }
            player["equipment"] = {
                "name": "Обноски",
                "def": 0
            }

            print("\033[H\033[2J", end="", flush=True) # Очищает консоль
            print(BEGGAR_SELECTION_MSG)

        should_continue = int(input("Продолжить?\n1. Да\n2. Нет\n>>>"))

        if should_continue == 1:
            while True:
                print("\033[H\033[2J", end="", flush=True) # Очищает консоль

                locations_list = list(LOCATIONS.values())

                if player["current_location"] != "":
                    locations_list.remove(player["current_location"])
                    print(f"Вы находитесь в локации === {player["current_location"]} ===\n")
                else:
                    print("Вы только начали свой путь...")

                print("Вы можете переместится: ")

                for value in locations_list:
                        print(value)

                location = input(">>> ").lower().capitalize()

                time.sleep(1)
                print(".")
                time.sleep(1)
                print("..")
                time.sleep(1)
                print("...")
                time.sleep(1)
                if (player["current_location"] == "Замок" and location == "Храм") \
                    or (player["current_location"] == "Храм" and location == "Замок") \
                    or (player["current_location"] == "Темный лес" and location == "Деревня") \
                    or (player["current_location"] == "Деревня" and location == "Темный лес"):
                    print("Вы проделали долгий путь. Он у вас занял несколько дней. Вы питались ягодами и речной водой")
                elif (player["current_location"] == "Пещеры" and location == "Катакомбы") \
                    or (player["current_location"] == "Катакомбы" and location == "Пещеры") \
                    or (player["current_location"] == "Деревня" and location == "Храм") \
                    or (player["current_location"] == "Храм" and location == "Деревня") \
                    or (player["current_location"] == "Катакомбы" and location == "Замок") \
                    or (player["current_location"] == "Замок" and location == "Катакомбы"):
                    print("Вы проделали быстрый путь!")
                else:
                    print("Вы проделали умеренный путь. По дороге вы пару раз выпили воды и плюнули.")
                time.sleep(2)

                if location == "Замок":
                    print("Вы оказались в Замке Бан")
                elif location == "Темный лес":
                    print("Вы оказались в Тёмном лесу")
                elif location == "Пещеры":
                    print("Вы оказались в Пещерах")
                elif location == "Катакомбы":
                    print("Вы оказались в Катакомбах")
                elif location == "Деревня":
                    print("Вы оказались в Деревне")
                elif location == "Храм":
                    print("Вы оказались в Храме")
                else:
                    print("Такой локации нет")
                    
                if location in locations_list:
                    player["current_location"] = location
                else:
                    player["current_location"] = ""

                # БОЕВАЯ СИСТЕМА
                time.sleep(1)

                fight_encounter_chance = random.randint(1, 10)
                if fight_encounter_chance >= 1 and fight_encounter_chance <= 7:
                    print("Вы чувствуйте чьё-то присутсвие. . .")
                    time.sleep(1)

                    location_enemies = ENEMIES[player["current_location"]]
                    random_enemy = random.choice(location_enemies).copy()

                    print(f"На вас напал {random_enemy['name']}")

                    while True:
                        print("\033[H\033[2J", end="", flush=True)
                        print(f"Игрок -> HP: {player['hp']}")
                        print(f"{random_enemy['name']} HP: {random_enemy['hp']}, УРОН: {random_enemy['dmg']}, ЗАЩИТА: {random_enemy['def']}")

                        print("Ваши действия: ")
                        print("1. Атака")
                        print("2. Уклонение")
                        print("3. Побег")
                        fight_action = int(input(">>> "))

                        if fight_action == 1:
                            print(f"Вы атакуйте {random_enemy['name']} с помощью {player['weapon']['name']}")

                            # считаем общий урон игрока
                            crit_chance1 = random.randint(1,6)
                            crit_chance2 = random.randint(1,6)
                            final_dmg = (player["dmg"] * player["weapon"]["dmg"])

                            if crit_chance1 == crit_chance2:
                                final_dmg *= random.choice(1, 1.1, 1.3, 1.5, 1.8, 2, 2.2)
                            
                            final_dmg = final_dmg * (1 - (random_enemy["def"] // 100))

                            # Наносимый урон
                            random_enemy["hp"] -= final_dmg

                            print(f"Вы нанесли {final_dmg} урона")
                        
                        elif fight_action == 2:
                            pass
                        elif fight_action == 3:
                            pass
                        else:
                            pass

                        # атака врага
                        time.sleep(1)
                        print(f"{random_enemy['name']}, атакует вас")

                        # считаем общий урон игрока
                        enemy_crit_chance1 = random.randint(1,6)
                        enemy_crit_chance2 = random.randint(1,6)
                        final_dmg = random_enemy["dmg"]

                        if enemy_crit_chance1 == enemy_crit_chance2:
                            final_dmg *= random.choice(1, 1.1, 1.3, 1.5, 1.8, 2, 2.2)
                        
                        final_dmg = final_dmg * (1 - (player["equipment"]["def"] // 100))

                        # Наносим урон игроку
                        player['hp'] -= final_dmg
                        # ENDREG


                        print('.')
                        time.sleep(1)
                        print('..')
                        time.sleep(1)
                        print('...')
                        time.sleep(1)

                        if player["hp"] <= 0:
                            print("Вы погибли. . .")
                            exit()
                        elif random_enemy["hp"] <= 0:
                            gained_coins = random.randint(random_enemy['coins'][0], random_enemy['coins'][1])
                            player["balance"] += gained_coins
                            print("Вы победили врага!")
                            print(f"Вы заработали {gained_coins}. Ваш баланс: {player['balance']} золотых")
                            time.sleep(5)
                            break




                else:
                    print("")



            

        elif should_continue == 2:
            pass
        else:
            print("ИГРА ЗАКРЫВАЕТСЯ")
            exit()

    elif menu_choice == 2:
        exit()
    else:
        continue


