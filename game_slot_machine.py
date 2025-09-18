import random


print("☆"*54)
print("====== 🃏 🎰 ♠️ 🏛️  Welcome to TOLOL69  🏛️ ♠️ 🎰 🃏 ======")
print("☆"*54)
total_nominal = 0
total_player_profit = 0
base_object = ['💎','🎴','💵','🍁','🍀','🌸','🧨','💥','🎇','🌊']
count = len(base_object)

while True:
    nominal = int(input("Enter money to play 💳💸 (multiple IDR 10.000): "))
    total_nominal += nominal
    trying = int(nominal / 10000)
    random_number = random.randint(1, 36)

    for _ in range(trying+1):
        slot1 = random.choice(base_object)
        slot2 = random.choice(base_object)
        slot3 = random.choice(base_object)
        print('='*54)
        print("|{0:^48}|".format("🔄🎰 Spinning 🎰🔄"))
        print("-"*54)
        print("|{0:^15}|{1:^16}|{2:^16}|".format(slot1, slot2, slot3))

        if slot1 == slot2 and slot2 == slot3:
            profit_player = nominal * random_number * (1 / count)
            total_player_profit += profit_player

            print("-"*54)
            print("|{0:^50}|".format(f"♦️💰🎉🪙🪙🪙  JACKPOT  🪙🪙🪙🎉💰♦️"))
            print("-"*54)
            print("|{0:^51}|".format(f"Your Jackpot: IDR{int(profit_player)} 💰"))
            print("="*54)

            choice = input("Play again to be a winner 🏆⚡? (Y/N): ").strip().lower()
            if choice in  ["y", "yes", "Yes", "Y", "YES"]:
                break
            else:
                choice in ["n", "no", "No", "N", "NO"]
                profit_admin = total_nominal - total_player_profit
                print("🎲 Thanks for playing! 🎲 We will be waiting for you, King! 👑")
                print("="*50)
                print(f"Player profit = IDR{(total_player_profit - total_nominal)}")
                print(f"Admin profit = IDR{(profit_admin)}")
                print("☆"*50)
                exit()

        elif slot1 == slot2 or slot1 == slot3 or slot2 == slot3:
            print("-"*54)
            print("|{0:^50}|".format("✨ Nice Try! ✨"))
            print("="*54)
        else:
            print("-"*54)
            print("|{0:^50}|".format("💫 Still can't get it. Keep trying, King! 👑"))
            print("="*54)

    choice = input("Play again to be a winner 🏆⚡? (Y/N): ").strip().lower()
    if choice in ["n", "no", "No", "N", "NO"]:
        profit_admin = total_nominal - total_player_profit
        print("🎲 Thanks for playing! 🎲 We will be waiting for you, King! 👑")
        print("="*70)
        print(f"Player profit = IDR{(total_player_profit - total_nominal)}")
        print(f"Admin profit = IDR{(profit_admin)}")
        print("☆"*70)
        break
