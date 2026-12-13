
choice =input(" do you have a cow (yes) or (no)")
while  choice.lower()=="yes":
            name =input("What's your name")
            milk =int(input(" how many liters does it produce a day"))
            price=int(input("  what's the price ?"))
            days=int(input (" How many days do you sell it?"))
            total=milk*price*days 
            print (f"  that's ksh {total} a month nice {name} money💰")
if choice.lower()=="no":
     name=input ("  what's your name")
     print (f"  Have a great day 🌄 {name}")
    