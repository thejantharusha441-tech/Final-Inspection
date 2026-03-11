import mariadb
import random

# CONNECT TO DATABASE
conn = mariadb.connect(
    user="root",
    password="1234",   # change if needed
    host="127.0.0.1",
    port=3306,
    database="airport_game"
)

cursor = conn.cursor()


def get_passenger():
    cursor.execute("SELECT * FROM passengers ORDER BY RAND() LIMIT 1")
    row = cursor.fetchone()

    passenger = {
        "name": row[1],
        "nationality": row[2],
        "passport": row[3],
        "visa": row[4],
        "suspicious": row[5],
        "terrorist": row[6]
    }

    return passenger


print("===== AIRPORT SENTINEL =====")
player = input("Enter your name: ")

score = 0
rounds = 5

for i in range(rounds):

    print("\n----- New Passenger -----")

    p = get_passenger()

    print("Name:", p["name"])
    print("Nationality:", p["nationality"])
    print("Passport valid:", bool(p["passport"]))
    print("Visa valid:", bool(p["visa"]))
    print("Suspicious behavior:", bool(p["suspicious"]))

    print("\n1 Approve")
    print("2 Reject")
    print("3 Detain")

    choice = input("Your decision: ")

    if choice == "1":

        if p["terrorist"] == 1:
            print("❌ Terrorist entered the country!")
            score -= 50
            break
        else:
            print("✅ Passenger allowed")
            score += 10

    elif choice == "2":

        if p["passport"] == 0 or p["visa"] == 0:
            print("✅ Good decision")
            score += 10
        else:
            print("❌ Innocent passenger rejected")
            score -= 10

    elif choice == "3":

        if p["terrorist"] == 1:
            print("🚔 Terrorist captured!")
            score += 20
        else:
            print("❌ Innocent passenger detained")
            score -= 15

    else:
        print("Invalid decision")

print("\nGame Over")
print("Final score:", score)