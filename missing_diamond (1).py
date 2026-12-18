# ============================================================
#   T H E   M I S S I N G   D I A M O N D
#   A Text-Based Detective Game
#   Pure Python — No Modules — No Imports
# ============================================================



def show_title():
    print()
    print(" ============================================")
    print("       THE MISSING DIAMOND")
    print("       A Text-Based Detective Game")
    print(" ============================================")
    print(" You are Detective Sharma.")
    print(" The Royal Diamond has been stolen from the")
    print(" City Museum last night.")
    print(" Find clues. Interrogate suspects. Solve it.")
    print(" ============================================")
    print()



def show_status(player):
    print(" --------------------------------------------")
    print(" Location    : " + player["location"])
    print(" Confidence : " + str(player["confidence"]) + "%")
    print(" Clues       : " + str(len(player["clues"])) + " / 5")
    if player["clues"]:
        for i in range(len(player["clues"])):
            print("    " + str(i + 1) + ". " + player["clues"][i])
    print(" --------------------------------------------")
    print()



def add_clue(player, clue):
    found = False
    for c in player["clues"]:
        if c == clue:
            found = True
            break
    if not found:
        player["clues"].append(clue)
        print(" [*] CLUE FOUND: " + clue)
        print(" [*] Total clues: " + str(len(player["clues"])) + " / 5")
        print()
    else:
        print(" [~] Already found: " + clue)
        print()



def lose_confidence(player, amount, reason):
    player["confidence"] = player["confidence"] - amount
    if player["confidence"] < 0:
        player["confidence"] = 0
    print(" [!] " + reason)
    print(" [!] Confidence -" + str(amount) + "% (now " + str(player["confidence"]) + "%)")
    print()



def get_choice(options):
    for key in options:
        print("    " + key + ". " + options[key])
    print()
    while True:
        choice = input(" Your choice: ").strip()
        for key in options:
            if choice == key:
                return choice
        print(" [!] Invalid choice. Try again.")



# ===================== ROOM 1: MUSEUM LOBBY =====================

def museum_lobby(player):



    print("   === MUSEUM LOBBY ===")
    print("   The main hall is quiet. The diamond display")
    print("   case is shattered. A security guard stands")
    print("   near the entrance, looking nervous.")
    print()

    options = {
        "1": "Examine the broken display case",
        "2": "Talk to the security guard",
        "3": "Go to the Security Room",
        "4": "Go to the Curator's Office",
        "5": "Go to the Garden",
        "6": "Make an accusation",
    }

    choice = get_choice(options)

    if choice == "1":
        print(" You kneel down and examine the glass carefully.")
        print(" The glass was cut from the INSIDE.")
        print(" This means someone with inside access did it.")
        print(" The lock was not forced — it was opened with a key.")
        add_clue(player, "Broken Glass (cut from inside, opened with key)")

    elif choice == "2":
        print(" You approach the guard.")
        print(' Guard: "I was on duty last night..."')
        print(' Guard: "I heard a noise around 11 PM."')
        print(' Guard: "But I... didn\'t see anyone clearly."')
        print(" You notice he avoids eye contact.")
        print(' Guard: "The curator was here late too, by the way."')
        add_clue(player, "Guard's Statement (nervous, mentions curator)")

    elif choice == "3":
        player["location"] = "Security Room"

    elif choice == "4":
        player["location"] = "Curator's Office"

    elif choice == "5":
        player["location"] = "Garden"

    elif choice == "6":
        handle_accusation(player)



# ===================== ROOM 2: SECURITY ROOM =====================

def security_room(player):
    print(" === SECURITY ROOM ===")
    print(" Monitors line the walls showing camera feeds.")
    print(" A logbook sits on the desk. A cabinet with")
    print(" recorded tapes is in the corner.")
    print()

    options = {
        "1": "Check camera recordings from last night",
        "2": "Check the entry logbook",
        "3": "Go back to Museum Lobby",
    }

    choice = get_choice(options)

    if choice == "1":
        print(" You rewind the footage to last night, 10 PM onwards.")
        print(" 10:45 PM — Curator enters using personal key.")
        print(" 11:03 PM — Curator walks to the diamond display.")
        print(" 11:12 PM — Curator cuts the glass from inside.")
        print(" 11:15 PM — Curator leaves carrying something.")
        print(" 11:16 PM — Alarm triggered.")
        print(" This is solid evidence.")
        add_clue(player, "Camera Recording (curator steals diamond at 11 PM)")

    elif choice == "2":
        print(" The logbook shows entries:")
        print(" - 10:45 PM : Curator entered (personal key)")
        print(" - 11:20 PM : Curator exited")




        print(" - 11:16 PM : Alarm triggered by display case")
        print(" No other entries after 6 PM.")
        has_camera = False
        for c in player["clues"]:
            if "Camera Recording" in c:
                has_camera = True
                break
        if not has_camera:
            add_clue(player, "Entry Log (curator used personal key after hours)")
        else:
            print(" The logbook confirms what the camera already showed.")

    elif choice == "3":
        player["location"] = "Museum Lobby"



# ===================== ROOM 3: CURATOR'S OFFICE =====================

def curators_office(player):
    print(" === CURATOR'S OFFICE ===")
    print(" A tidy office with bookshelves and a large desk.")
    print(" The Curator sits behind the desk, calm but")
    print(" watching your every move.")
    print()

    options = {
        "1": "Search the desk drawers",
        "2": "Talk to the Curator",
        "3": "Go back to Museum Lobby",
    }

    choice = get_choice(options)

    if choice == "1":
        print(" The curator starts to protest but you ignore him.")
        print(" In the bottom drawer, hidden under files, you")
        print(" find a crumpled letter:")
        print()
        print(' "You will deliver the diamond by Friday')
        print('   or we will expose your gambling debts.')
        print('   You have no choice. — M"')
        print()
        print(" This reveals a motive — the curator is being blackmailed.")
        add_clue(player, "Debt Letter (blackmail from someone named M)")

    elif choice == "2":
        print(' You: "Where were you last night at 11 PM?"')
        print(' Curator: "I left at 9 PM. I was at home."')
        print()
        has_camera = False
        for c in player["clues"]:
            if "Camera Recording" in c:
                has_camera = True
                break
        if has_camera:
            print(' You: "The camera shows you here at 11 PM."')
            print(" The curator's face goes pale.")
            print(' Curator: "I... that can\'t be right..."')
            print(" He is shaken but still won't fully confess.")
            print(" You need the diamond as final proof.")
        else:
            print(" He seems confident and relaxed.")
            print(" Without evidence, you can't break his story.")
            lose_confidence(player, 5, "Curator denies everything. You need evidence first.")

    elif choice == "3":
        player["location"] = "Museum Lobby"



# ===================== ROOM 4: GARDEN =====================

def garden(player):
    print(" === MUSEUM GARDEN ===")
    print(" A small garden behind the museum with hedges,")
    print(" a stone path, and a wooden bench. The back")
    print(" gate leads to the street. Something might be")
    print(" hidden out here.")
    print()





    options = {
        "1": "Search behind the hedges",
        "2": "Check under the bench",
        "3": "Examine the flower bed",
        "4": "Go back to Museum Lobby",
    }

    choice = get_choice(options)

    if choice == "1":
        print(" You push through the tall hedges.")
        print(" Behind them, tucked into a gap in the wall,")
        print(" you find a small black box.")
        print(" Inside — THE ROYAL DIAMOND!")
        print(" It is wrapped in a cloth with fingerprints on it.")
        print(" This is the final piece of evidence.")
        add_clue(player, "Diamond Recovered (hidden in hedge, has fingerprints)")

    elif choice == "2":
        print(" You check under the bench.")
        print(" Nothing but dirt and dead leaves.")
        lose_confidence(player, 5, "Wasted time searching the wrong spot.")

    elif choice == "3":
        print(" You examine the flower bed carefully.")
        print(" You find fresh footprints in the soft soil.")
        print(" They match a large shoe size.")
        has_diamond = False
        for c in player["clues"]:
            if "Diamond Recovered" in c:
                has_diamond = True
                break
        if not has_diamond:
            add_clue(player, "Footprints in garden (large shoe size)")
        else:
            print(" The footprints confirm someone came through here recently.")

    elif choice == "4":
        player["location"] = "Museum Lobby"



# ===================== ACCUSATION SYSTEM =====================

def handle_accusation(player):
    print(" === MAKE YOUR ACCUSATION ===")
    print(" Based on your investigation, who stole")
    print(" the Royal Diamond?")
    print()

    options = {
        "1": "The Security Guard",
        "2": "The Curator",
        "3": "A Visitor (no suspect info found)",
        "4": "Cancel — I need more clues",
    }

    choice = get_choice(options)

    if choice == "4":
        return

    clue_count = len(player["clues"])

    if choice == "2" and clue_count >= 4:
        print()
        print(" ============================================")
        print("          C A S E   S O L V E D")
        print(" ============================================")
        print(" You present all your evidence to the Curator:")
        for clue in player["clues"]:
            print("    - " + clue)
        print()
        print(" The Curator's confident expression crumbles.")
        print(' Curator: "Fine... I did it."')
        print(' Curator: "A man named Marcus threatened me."')
        print(' Curator: "He knew about my gambling debts."')
        print(' Curator: "I had no choice. I\'m sorry."')




        print()
        print(" The diamond is returned safely.")
        print(" The Curator is arrested. Marcus is investigated.")
        print(" ============================================")
        print(" Final Confidence : " + str(player["confidence"]) + "%")
        print(" Clues Collected : " + str(clue_count) + " / 5")
        if clue_count == 5:
            print(" Rating           : PERFECT DETECTIVE")
        elif clue_count == 4:
            print(" Rating           : EXCELLENT DETECTIVE")
        else:
            print(" Rating           : GOOD DETECTIVE")
        print(" ============================================")
        player["game_over"] = True

    elif choice == "2" and clue_count < 4:
        print(" You point at the Curator and accuse him.")
        print(" But you don't have enough solid evidence.")
        print(' Curator: "This is absurd! Call my lawyer."')
        print(" Without proof, the accusation falls apart.")
        lose_confidence(player, 30, "Accusation failed — not enough evidence!")

    elif choice == "1":
        print(" You accuse the Security Guard.")
        print(" But the evidence does not support this at all.")
        print(" The Guard's union files a complaint against you.")
        print(" Your boss is not happy.")
        lose_confidence(player, 40, "Wrong accusation! The evidence points elsewhere.")

    elif choice == "3":
        print(" You accuse an unknown Visitor.")
        print(" You have zero evidence for this.")
        print(" Everyone in the room stares at you.")
        print(" This is deeply unprofessional.")
        lose_confidence(player, 50, "Baseless accusation with zero evidence!")



# ===================== MAIN GAME LOOP =====================

def main():
    show_title()
    input(" Press ENTER to start your investigation...")

    player = {
        "location": "Museum Lobby",
        "confidence": 100,
        "clues": [],
        "game_over": False,
    }

    while not player["game_over"]:

        # Check lose condition
        if player["confidence"] <= 0:
            print()
            print(" ============================================")
            print("           C A S E  F A I L E D")
            print(" ============================================")
            print(" Your confidence dropped to zero.")
            print(" Your boss pulls you off the case.")
            print(" The real thief got away with the diamond.")
            print(" Clues found: " + str(len(player["clues"])) + " / 5")
            print(" ============================================")
            break

        # Clear screen effect
        print()
        print()

        # Show current status
        show_status(player)

        # Go to current room
        location = player["location"]

        if location == "Museum Lobby":
            museum_lobby(player)
        elif location == "Security Room":




            security_room(player)
        elif location == "Curator's Office":
            curators_office(player)
        elif location == "Garden":
            garden(player)

    print()
    print("   Thank you for playing THE MISSING DIAMOND.")
    print()



# ===================== RUN THE GAME =====================
main()
