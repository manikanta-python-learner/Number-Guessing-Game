import random
while True:
    print("❤️" * 35)
    print("❤️ Welcome To Number Guessing Game ❤️")
    print("=" * 35)
    number = random.randint(1,100)
    
    for i in range (1,8):
        print("\nAttempt",i)
        
        try:
            print("🔥Game Started🔥")
            guess = int(input("Please Enter Your Number: "))
            
            if guess > number:
                print("Too High")
                
            elif guess < number:
                print("Too Low")
                
            else:
                print("🎉Correct You Guessed Number🎉")
                break
            
        except:
            print("Please Enter Numbers Only")
            
    else:
        print("Game Over")
        print("Correct NUmber is ",number)
        
    again = input("Do You want To Play again (Y/N): ")
    if again =="y"or again == "Y":
        continue
    elif again == "n" or again == "N":
        print("Thank You For Playing")
        break
        
        
        
    