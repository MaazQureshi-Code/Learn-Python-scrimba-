import random
import time

answer = []
user_Answer = []
start = time.time()
while True:
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)

    print(f"{num1} x {num2} = ?")
    user_input = int(input("Enter the answer (0 to quit): "))

    if user_input == 0:
        break

    answer.append(num1 * num2)
    user_Answer.append(user_input)

correct_answer = [(x, y) for x, y in zip(answer, user_Answer) if x == y]

print("Thanks for playing the game")
print("Total questions:", len(answer))
print("Correct answers:", len(correct_answer))
print("The time you solve the question",int(time.time() - start),"s")