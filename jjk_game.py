import random

players = ["Satoru Gojo", "Megumi Fushiguro", "Yuji Itadori", "Ryomen Sukuna"]

players_powers = {
    "Satoru Gojo": ["Infinity", "Blue", "Red"],
    "Megumi Fushiguro": ["Divine Dogs", "Nue", "Shadow manipulation"],
    "Yuji Itadori": ["Divergent Fist", "Black Flash", "Blood Manipulation"],
    "Ryomen Sukuna": ["Dismantle", "Cleave", "Malevolent Shrine"]
}

power_damage = {
    "Infinity": random.randint(20, 80),
    "Blue": random.randint(20, 80),
    "Red": random.randint(20, 80),
    "Divine Dogs": random.randint(20, 80),
    "Nue": random.randint(20, 80),
    "Shadow manipulation": random.randint(20, 80),
    "Divergent Fist": random.randint(20, 80),
    "Black Flash": random.randint(20, 80),
    "Blood Manipulation": random.randint(20, 80),
    "Dismantle": random.randint(20, 80),
    "Cleave": random.randint(20, 80),
    "Malevolent Shrine": random.randint(20, 80)
}

def main():
    print("=== Welcome to JJK Battle! ===\n")
    user = user_player_choice()
    comp = comp_player_choice(user)
    print(f"\nYou chose: {user}")
    print(f"Opponent: {comp}\n")

    user_wins = 0
    comp_wins = 0
    rounds = 3

    for round_num in range(1, rounds + 1):
        print(f"\n--- Round {round_num} ---")
        user_power = user_power_choice(user)
        comp_power = comp_power_choice(comp)

        result = battle(user, comp, user_power, comp_power)
        if result == "user":
            user_wins += 1
        elif result == "comp":
            comp_wins += 1

        print(f"Score → You: {user_wins} | {comp}: {comp_wins}")

    print("\n=== FINAL RESULT ===")
    if user_wins > comp_wins:
        print(f"You win! {user} defeats {comp}!")
    elif comp_wins > user_wins:
        print(f"You lose! {comp} defeats {user}!")
    else:
        print("It's a draw!")

def user_player_choice():
    print("Choose your player:")
    for i, player in enumerate(players, 1):
        print(f"{i}. {player}")
    choice = int(input("Enter player number: "))
    return players[choice - 1]  

def comp_player_choice(user_choice):
    comp_choices = players.copy()
    comp_choices.remove(user_choice)
    return random.choice(comp_choices)

def user_power_choice(player):
    print(f"Choose power for {player}:")
    for i, power in enumerate(players_powers[player], 1):
        print(f"{i}. {power}")
    choice = int(input("Enter power number: "))
    return players_powers[player][choice - 1]

def comp_power_choice(player):
    return random.choice(players_powers[player])

def battle(user, comp, user_power, comp_power):
    user_dmg = power_damage[user_power]
    comp_dmg = power_damage[comp_power]

    print(f"\n{user} uses {user_power}! Deals {user_dmg} damage!")
    print(f"{comp} uses {comp_power}! Deals {comp_dmg} damage!")

    if user_dmg > comp_dmg:
        print(f"\n{user} wins the round!")
        return "user"
    elif comp_dmg > user_dmg:
        print(f"\n{comp} wins the round!")
        return "comp"
    else:
        print("\nIt's a tie!")
        return "tie"

main()