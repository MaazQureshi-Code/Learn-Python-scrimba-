# 🏆 Raffle Prize Picker — Challenge Steps
#
# 1. Ask how many people are entering the raffle (at least 3 names).
# 2. Use a loop to collect their names into a list.
# 3. Ask for exactly 3 prize names (in order) and store them in a list.
# 4. Randomly pick 3 different winners from the participant list.
# 5. Print out who wins which prize and make sure the final one
#    is clearly marked as the Grand Prize. 🏆
#
# Hint: Use loops, lists, and a tool that picks random items without repeats.
import random

number = int(input("How many people are entering the raffle: "))

if number < 3 :
  print("It should be at least 3 users ")
  number = int(input("How many people are entering the raffle: "))

while True:
  try:
     number = int(input("How many people are entering the raffle: "))
     if number >= 3:
       break
     else:
            print("It should be at least 3 user")
  except:
    print("Please enter a valid number")
    
participants = []
prizes = []

# Collect names
for i in range(number):
    name = input("Enter your name: ")
    participants.append(name)

# Collect exactly 3 prizes
for i in range(3):
    prize_name = input("Enter prize name: ")
    prizes.append(prize_name)

# Pick 3 unique winners
winners = random.sample(participants, 3)

# Print results
for i in range(3):
    if i == 2:
        print(winners[i], "wins", prizes[i], "(Grand Prize 🏆)")
    else:
        print(winners[i], "wins", prizes[i])
