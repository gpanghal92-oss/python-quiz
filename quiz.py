print("====================================")
print("      PYTHON MCQ QUIZ GAME")
print("====================================")

name = input("enter your name -->")
score = 0
print("""\nQ1. Python was created by ?
      
A. James Gosling
B. Guido van Rossum
C. Dennis Ritchie
D. Bjarne Stroustrup """)

ans = input("Enter your answer --> ")
if ans == "B":
    print(" Correct")
    score += 1
else:
    print(" Wrong")

 # Question 2
print("""\nQ2. Which keyword is used for conditions ?
A. loop
B. when
C. if
D. else  """)

ans = input("Enter your answe--> ")

if ans == "C":
    print(" Correct")
    score += 1
else:
    print(" Wrong ")


print("""\nQ3. Which function is used to display output ?
A. input()
B. print()
C. show()
D. output  """)

ans = input("Enter your answer--> ")

if ans == "B":
    print(" Correct")
    score += 1
else:
    print(" Wrong ")

 # Question 4
print("""\nQ4. Which loop is available in Python ?
A. for
B. while
C. Both A and B
D. repeat  """)

ans = input("Enter your answer--> ").upper()

if ans == "C":
    print("Correct")
    score += 1
else:
    print(" Wrong ")


# Question 5
print("""\nQ5. Which symbol is used for comments ?
A. //
B. <!-- -->
C. #
D. **
      
ans = input("Enter your answer--> """)

if ans == "C":
    print(" Correct")
    score += 1
else:
    print(" Wrong ")


print("Quiz Finished!")
print("name-->",name,)
print("**** final score ******")

print("Your Score:" ,score, )

if score == 5:
    print("Excellent ")

elif score >= 4:
    print(" Very Good")

elif score >= 3:
    print(" Good Job")

else:
    print(" Keep Practicing")
