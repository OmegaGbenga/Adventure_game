name = input("what is your name?")
print("Welcome to the great adventure", name, "May the forces guide you")

answer=input("You are at a crossroads, to turn back is in impossible, would you go to the left or to the right?").lower()

if answer=="left":
    q2=input("You have picked the road less traveled, you find a BRIDGE and an UNDERPASS which do you take?").lower()
    if q2=="bridge":
        q3=input("You come across a sphinx and you get asked: 'What works on four legs in the morning'").lower()
        if q3=="man":
            print("You win, you are free to go!!")
        else:
            print("You lose, the sphinx eats you")
    elif q2 =="underpass":
        q4= input("you find an underground stream, do you swim across or drink from it").lower()
        if q4=="swim":
            print("The stream is a portal, you are free to go!!")
        elif q4 == "drink":
            print("The stream is poisoned, you die!!")
        else:
            print("The Leviathan catches up to you and eats you")
    else:
        print("This is not an option",name, "you die a gruesome death by a thousand tiny cuts!!!")
elif answer =="right":
    qa= input("You have taken the road to your right, a point of no return that leads to a stairwell and an overpass, which do you take?").lower()
    if qa=="stairwell":
        print("Here lies the corpse of a blue dragon, imbued with the power to create an escape, you are saved", name)
    elif qa=="overpass":
        print("It is slippery",name, "you fell on your head and died!!")
else:
    print("The Leviathan catches up to you", name, "and Eats you. You lose!!!")