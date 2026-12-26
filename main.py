import random

# Game variables
days_passed = 0
alive = True


# Get cleaned uppercase input
def get_choice(prompt):
    return input(prompt + "\n> ").strip().upper()


# Reusable material selection
def choose_materials():
    global days_passed
    print("\nBefore starting your journey you need materials.")
    materials = get_choice(
        "Would you like:\n"
        "(A) Gun, Coat, Bottle and a Horse\n"
        "(B) Ox & Carriage, Food and a Bow & Arrow\n"
        "(C) Food, Bottle, Knife and a Donkey"
    )

    if materials == "A":
        print("\nHmm.. A common but good choice. Proceed and follow the stone path to start your journey!")
        days_passed += 1
        return "A"
    elif materials == "B":
        print("\nAhh.. You prefer comfort and classic tools. Proceed to the brick path and start your journey!")
        days_passed += 1
        return "B"
    elif materials == "C":
        print("\nOdd.. You chose a donkey YIKES. Well, you must follow the yellow path. Good luck adventurer!")
        days_passed += 1
        return "C"
    else:
        print("\nYou didn't pick A, B, or C! You must go empty-handed into the wilderness...")
        days_passed += 1
        return "NONE"


# Intro and agent setup
print("Welcome to Stealth!!!")
name = input("What is your name? ").strip()
number = random.randint(1000, 9999)
agent_name = "Agent " + name + " " + str(number)

print(f"\nWelcome newcomer, I will refer to you as: {agent_name}")
print("As you are new to this realm, I will let you choose your first mission:")
mission1 = get_choice(
    "Would you like to (A) Steal back the missing diamond or (B) Find the missing Princess of Shadows?"
)

# Mission A: Steal the diamond
if mission1 == "A":
    print("\nInteresting... many do not dare to try to steal back the diamond, but as you wish...")
    gear = choose_materials()

    # Decision 1: Bandit ambush
    print("\n--- Stage 1: The Bandit Ambush ---")
    print("Halfway to the Obsidian Vault, masked bandits block the road.")
    days_passed += 1
    d1 = get_choice("Do you:\n(A) Outrun them on your mount\n(B) Bribe them with supplies\n(C) Stand and fight")

    if d1 == "A":
        if gear in ["A", "C"]:
            print("\nYou gallop away safely—even the donkey surprises you with its speed!")
        else:
            print("\nYour ox and carriage are way too slow! The bandits loot everything and leave you stranded.")
            alive = False
    elif d1 == "B":
        if gear in ["B", "C"]:
            print("\nYou toss them some food and they let you pass without trouble.")
        else:
            print("\nYou have no food to offer! Angered, the bandits attack and overwhelm you.")
            alive = False
    elif d1 == "C":
        if gear in ["A", "B"]:
            print("\nYour ranged weapon scatters the bandits before they can get close!")
        else:
            print("\nTrying to fight a gang of bandits with no ranged weapon ends poorly.")
            alive = False
    else:
        print("\nYou hesitated too long and were ambushed!")
        alive = False

    # Decision 2: Vault entry
    if alive:
        print("\n--- Stage 2: Infiltrating the Obsidian Vault ---")
        print("You arrive at the heavily guarded vault under cover of night.")
        days_passed += 2
        d2 = get_choice(
            "How do you get inside?\n(A) Sneak through the roof vents\n(B) Disguise yourself as a merchant\n(C) Create a distraction at the front gate"
        )

        if d2 == "A":
            if gear in ["A", "C"]:
                print("\nLight on your feet, you drop silently into the inner corridor.")
            else:
                print("\nYour bulky carriage gear clatters loudly on the tiles. Guards spot you immediately!")
                alive = False
        elif d2 == "B":
            if gear in ["B", "C"]:
                print("\nWith a pack animal and supplies, the guards wave you right into the courtyard.")
            else:
                print("\nRiding up with a gun and no cargo looks suspicious—the guards arrest you on sight.")
                alive = False
        elif d2 == "C":
            print("\nYou start a small fire near the stables. While guards rush to put it out, you slip inside!")
        else:
            print("\nYou froze outside the walls until a patrol spotted you.")
            alive = False

    # Decision 3: Diamond chamber
    if alive:
        print("\n--- Stage 3: The Diamond Chamber ---")
        print("The diamond rests on a pedestal surrounded by pressure-sensitive floor tiles.")
        days_passed += 1
        d3 = get_choice(
            "How do you claim the diamond?\n(A) Carefully step across the dark tiles\n(B) Use your bottle/items to swap the weight\n(C) Grab it and sprint for the exit"
        )

        if d3 == "A":
            print(f"\nYour patience pays off! You reach the pedestal, pocket the diamond, and vanish into the shadows. Mission Accomplished, {agent_name}!")
        elif d3 == "B":
            if gear in ["A", "C"]:
                print(f"\nYou fill your bottle with sand and swap it cleanly for the diamond—no alarms triggered! Mission Accomplished, {agent_name}!")
            else:
                print("\nYou didn't bring a bottle! Triggering the pressure plate seals the room forever.")
                alive = False
        elif d3 == "C":
            if gear == "A":
                print(f"\nAlarms blare, but you leap onto your waiting horse and outride every guard! Mission Accomplished, {agent_name}!")
            else:
                print("\nAlarms blare and without a fast horse, the gates lock before you can escape.")
                alive = False
        else:
            print("\nYou stood in the chamber until the night shift arrived!")
            alive = False

# Mission B: Find the Princess of Shadows
elif mission1 == "B":
    print("\nHmm.. you are very predictable...")
    gear = choose_materials()

    # Decision 1: Whispering Swamp
    print("\n--- Stage 1: The Whispering Swamp ---")
    print("Thick fog covers the swamp, hiding deep quicksand pits.")
    days_passed += 1
    d1 = get_choice(
        "How do you navigate the swamp?\n(A) Let your animal sense the safe path\n(B) Follow the glowing swamp lanterns\n(C) Cut straight through the brush"
    )

    if d1 == "A":
        if gear in ["A", "B", "C"]:
            print("\nYour animal's instincts guide you safely around every sinkhole.")
        else:
            print("\nYou have no animal! Stepping blindly into the fog, you sink into quicksand.")
            alive = False
    elif d1 == "B":
        print("\nThe lanterns belong to a friendly hermit who points you toward the Dark Tower.")
    elif d1 == "C":
        if gear == "C":
            print("\nUsing your knife to clear vines and mark trees, you carve a safe trail.")
        else:
            print("\nWithout a knife to clear the thick brush, you lose your way and run out of energy.")
            alive = False
    else:
        print("\nWandering aimlessly in the fog, you never find your way out.")
        alive = False

    # Decision 2: Bridge troll
    if alive:
        print("\n--- Stage 2: The Bridge Troll ---")
        print("A massive troll guards the only bridge to the Dark Tower.")
        days_passed += 2
        d2 = get_choice(
            "What is your move?\n(A) Offer food to pass\n(B) Attack from a distance\n(C) Challenge the troll to a riddle"
        )

        if d2 == "A":
            if gear in ["B", "C"]:
                print("\nThe troll devours your food and happily lowers the drawbridge.")
            else:
                print("\nYou didn't pack any food! The furious troll throws you into the river.")
                alive = False
        elif d2 == "B":
            if gear in ["A", "B"]:
                print("\nYour ranged weapon hits true, forcing the troll to retreat into the swamp.")
            else:
                print("\nYou have no ranged weapon—getting close to a troll is a fatal mistake.")
                alive = False
        elif d2 == "C":
            riddle = input("\nTroll asks: 'What has keys but can't open locks?' ").strip().lower()
            if "piano" in riddle or "keyboard" in riddle:
                print("\nThe troll scratches his head, laughs, and steps aside!")
            else:
                print("\n'WRONG!' roars the troll, ending your quest on the spot.")
                alive = False
        else:
            print("\nYour silence annoys the troll, who knocks you off the bridge.")
            alive = False

    # Decision 3: Tower rescue
    if alive:
        print("\n--- Stage 3: The Top of the Dark Tower ---")
        print("You find the Princess of Shadows locked behind an enchanted iron door.")
        days_passed += 1
        d3 = get_choice(
            "How do you rescue her?\n(A) Pick the lock with a blade\n(B) Blast or pry the hinges open\n(C) Search the guard room for the key"
        )

        if d3 == "A":
            if gear == "C":
                print(f"\nWith steady hands and your knife, the lock clicks open! You escort the Princess safely home. Mission Accomplished, {agent_name}!")
            else:
                print("\nYou don't have a knife to pick the lock, and the tower guards corner you on the stairs.")
                alive = False
        elif d3 == "B":
            if gear in ["A", "B"]:
                print(f"\nYou shatter the rusted hinges and free the Princess before reinforcements arrive! Mission Accomplished, {agent_name}!")
            else:
                print("\nWithout heavy tools or a firearm, the iron door won't budge before guards arrive.")
                alive = False
        elif d3 == "C":
            print(f"\nYou find the master key hanging by a sleeping guard, unlock the cell, and escape together! Mission Accomplished, {agent_name}!")
        else:
            print("\nYou waited too long in the hallway and were captured by shadow guards.")
            alive = False

# Invalid mission input
else:
    print(f"\nUmmm {agent_name}, there was an error, please try again!")
    alive = False

# End stats
print("\n--- Stealth Stats ---")
print(f"Agent: {agent_name}")
print(f"Status: {'Survived' if alive else 'Mission Failed'}")
print(f"Total Days Alive: {days_passed} days!")