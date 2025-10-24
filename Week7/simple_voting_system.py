def adventure_story(choice1: str, choice2: bool, choice3: int):
    # Decision Point 1
    if choice1 == "forest":
        path = "You enter the dark forest."
        # Decision Point 2
        if choice2:
            path += " You follow the sound of water and find a river."
            # Decision Point 3
            if choice3 > 5:
                outcome = "You build a raft and escape safely."
            else:
                outcome = "You try to swim but the current is too strong. You need help."
        else:
            path += " You ignore the sound and get lost among the trees."
            if choice3 < 3:
                outcome = "You find berries and survive."
            else:
                outcome = "You wander for hours and finally find your way out."
    elif choice1 == "mountain":
        path = "You climb the steep mountain."
        if choice2:
            path += " You spot a cave and decide to explore."
            if choice3 == 7:
                outcome = "You discover hidden treasure."
            else:
                outcome = "You find shelter from a storm."
        else:
            path += " You keep climbing and reach the summit."
            if choice3 > 10:
                outcome = "You enjoy a breathtaking view."
            else:
                outcome = "You slip and have to turn back."
    else:
        path = "You stay at home."
        outcome = "You have a peaceful day."

    return path + " " + outcome

# Example usage:
result = adventure_story(3,"forest", True)
# The function expects a string for the first choice, a boolean for the second, and a
print(result)  # Output: You enter the dark forest. You follow the sound of water and find a river. You build a raft and escape safely.