import random


print("☆"*54)
print("====== 🃏 🎰 ♠️ 🏛️  Welcome to TOLOL69  🏛️ ♠️ 🎰 🃏 ======")
print("☆"*54)
total_nominal = 0
total_player_profit = 0
list_object = ['💎','🪙','🎴','💵','☘️','🍁','🍀','🌸','🧨','💥','🎇','🌊']
count = len(list_object)
random_number = random.randint(count, 25)
random_list = random.randint(8, 10)

while True:
    nominal = int(input("Enter money to play 💳💸 (multiple IDR 10.000): "))
    total_nominal += nominal
    trying = int(nominal / 10000)

    if 10000 <= nominal <= 50000:
        list_object = list_object
    elif 50000 < nominal <= 100000:
        list_object = random.sample(list_object, random_list)
    elif 100000 < nominal <= 500000:
        list_object = random.sample(list_object, random_list)
    elif 500000 < nominal < 1000000:
        list_object = random.sample(list_object, random_list)
    elif nominal >= 1000000:
        list_object = list_object

    print("\n 🔄🎰===== Spinning =====🎰🔄 \n")
    for _ in range(trying+1):
        slot1 = random.choice(list_object)
        slot2 = random.choice(list_object)
        slot3 = random.choice(list_object)
        print('='*20)
        print(f"|| {slot1} || {slot2} || {slot3} ||")
        print('='*20)

        if slot1 == slot2 and slot2 == slot3:
            profit_player = nominal * random_number * (1 / count)
            total_player_profit += profit_player
            print("♦️💰🎉 JACKPOT 🎉💰♦️")
            print(f"Your Jackpot: Rp{int(profit_player)} 💰")
            choice = input("Play again to be a winner 🏆⚡? (Y/N): ").strip().lower()
            if choice in  ["y", "yes", "Yes", "Y", "YES"]:
                break
            else:
                choice in ["n", "no", "No", "N", "NO"]
                profit_admin = total_nominal - total_player_profit
                print("🎲 Thanks for playing! 🎲 We will be waiting for you, King! 👑")
                print("="*50)
                print(f"Player profit = Rp{(total_player_profit - total_nominal)}")
                print(f"Admin profit = Rp{(profit_admin)}")
                print("☆"*54)
                exit()

        elif slot1 == slot2 or slot1 == slot3 or slot2 == slot3:
            print("✨ Nice Try! ✨")
        else:
            print("💫 Still can't get it. Keep trying, King! 👑")

    choice = input("Play again to be a winner 🏆⚡? (Y/N): ").strip().lower()
    if choice in ["n", "no", "No", "N", "NO"]:
        profit_admin = total_nominal - total_player_profit
        print("🎲 Thanks for playing! 🎲 We will be waiting for you, King! 👑")
        print("="*50)
        print(f"Player profit = Rp{(total_player_profit - total_nominal)}")
        print(f"Admin profit = Rp{(profit_admin)}")
        print("☆"*54)
        break