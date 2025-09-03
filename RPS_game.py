import sys
import random #imports the random module
from enum import Enum  #imports Enum from enum because we don't want all the enum packages

print("")

class RPS(Enum): #appends the enum class
  ROCK = 1
  PAPER = 2
  SCISSORS = 3 
  
  #welcome note
playerchoice = input("Welcome to the RPS GAME!! \n\nEnter... \n1 for Rock\n2 for Paper, or \n3 for Scissors:\n\n")

player = int(playerchoice) #turns the inputed value into an integer

if player < 1 or player > 3:
  sys.exit("You must enter 1, 2, or 3.") #kills the value if statement here
  
computerchoice = random.choice("123")
computer = int(computerchoice)

#printed value
print("")
print("You chose " + str(RPS(player)).replace("RPS.", "") + ".")
print("Python chose " + str(RPS(computer)).replace("RPS.", "") + ".")
print("")

#conditions/rules for the game
if player == 1 and computer == 3:
  print("🥳You won, Python lose")
elif player == 2 and computer == 1:
  print("🥳You won, Python lose")
elif player == 3 and computer == 2:
  print("🥳You won, Python lose")
elif player == computer:
  print("😮It's a tie")
else:
  print("🐍Python Wins")