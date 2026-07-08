import random 
'''
1 for snake
-1 for water 
0 for gun 

'''


computer = random.choice([-1, 0, 1])
youstr = input ("Enter your choice: ")
youDict = { "s":  1 , "w": -1, "g": 0}
reverseDict = { 1: "sanke", -1: "water" , 0: "gun" }


you = youDict[youstr]


print(f"you chose {reverseDict[you]}\n computer chose {reverseDict[computer]}")

if(computer == you ):
    print("it's a drow !:")
    
    
elif(computer == -1 and you ==1 ):
    print("you win !")
    
elif(computer == -1 and you == 0):
    print("you loss ! ")


elif(computer == 1 and you == -1):
    print("you loss! ")
    
    

elif(computer == 1 and you == 0):
    print("you win ! ")
    

elif(computer == 0 and you == -1):
    print("you win! ")
    
    
elif(computer == 0 and you == 1):
    print("you loss  ! ")
    
    
    
else:
    print ("somthing went wrong ! :")
    
    
    
    
    