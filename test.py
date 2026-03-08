#HistorianBotStarter Code
ColdWarEnd = 1989

#Greets user
print("Hello! I'm Historian Bot!")
userName = input("What is your name? \n")
print ("Nice to meet you " + userName)

#Recoint year of breach
todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - ColdWarEnd
print("Wow! That means it has been " + str(timePassed) + " uears since the end of the Cold War through the fall of the Berlin Wall")
