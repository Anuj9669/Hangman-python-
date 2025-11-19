import random
import time
while True:
 print("Welcome To Hangman!")
 name = input(("Enter your username:"))
 while True:
  difficulty = int(input("Choose your difficulty(1-3)"))
  if difficulty == 1:
     words = ["About",	"Alert", "Beach", "Break",	"Chain", "Crowd", "Breed",	"Chair", "Crown"]
     hints = 1
     break
  elif difficulty == 2:
     words = ["Ability"	,"Backing",	"Cabinet", "Enhance" ,"Divided"	,"Compete", "Essence" ,"Drawing" ,"Complex"]
     hints = 1
     break
  elif difficulty == 3:
     words = ["ABHORRENT", "ABILITIES", "ABRASIONS", "ACQUITTED", "ADULTHOOD", "BASEBOARDS", "BLEACHERS", "DRIZZLING", "EMBEZZLES", "EXPERTISE"]
     hints = 3
     break
  else:
     print("Invalid choice!")

 score = 0
 word = random.choice(words)
 word = word.lower()
 hangman_stages = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\ |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\ |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\ |
    / \\ |
         |
    =========
    """
]



 blanks = ["_"] * len(word)
 attempts = 6
 wrong = []
 wrong_guess = 0


 print(blanks)
 start_time = time.time()
 while True:
    guess = input("Enter your guess: ")
    print(f"Hints left: {hints}")
    

    

    if not guess.isalpha():
        print("Choose from (a-z)!")
        continue

   
    if len(guess) != 1:
        print("Only choose 1 letter at a time!")
        continue

    if guess in blanks or guess in wrong:
        print("You already guessed that!")
        continue

    
    found = False

   
    for i, ch in enumerate(word):
        if guess == ch:
            blanks[i] = guess
            found = True
            print(f"Wrong letters:{wrong}")

    
    if found:
        print("Correct!")
        print(blanks)
    else:
        wrong.append(guess)
        attempts -= 1
        print("Wrong!")
        print("Attempts left:", attempts)
        print(blanks)
        print(f"Wrong letters:{wrong}")
        wrong_guess += 1
        print(hangman_stages[wrong_guess])
         
        if hints != 0 and attempts < 5:
            hints -= 1
            
            print("Here's a hint for you!")
            hin = random.randint(0,len(word)-1)
            if word[hin] not in blanks:
                blanks[hin] = word[hin]
                print(blanks)
         
    if "_" not in blanks:
        end_time = time.time()
        total_time = end_time - start_time
        total_time = round(total_time)
        if difficulty == 1:
            score = 200 + 10*attempts - 4*total_time
        elif difficulty == 2:
            score = 400 + 20*attempts - 2*total_time
        elif difficulty == 3:
            score = 600 + 30*attempts - total_time
            
        f = open("scores.txt","a")
        f.write(f"{name}, {score}, {total_time}, {difficulty}\n")
        f.close()
        print(f"You win! The word was:{word} and your score is {score}")
        break
    

    
    if attempts == 0:
        end_time = time.time()
        print("Game Over! The word was:", word)
        break
 play = input("Play again(y/n)?")
 play = play.lower()
 if play != "y":
    break
print("Leaderboard")
try:
   f = open("scores.txt","r")
   lines = f.readlines()
   f.close()
except FileNotFoundError:
   print("No leaderboard yet!")
   lines = []
scores = []
for line in lines:
   name, score, total_time, difficulty = line.strip().split(",")
   scores.append({
      "Name": name,
      "Score": int(score),
      "Time": int(float(total_time)),
      "Difficulty": int(difficulty)})
                 
scores = sorted(scores, key=lambda x:x["Score"],reverse=True)
rank = 1
for s in scores:
   print(f"{rank}.{s['Name']} {s['Score']} {s['Time']}s {s['Difficulty']}")
   rank += 1
   
   