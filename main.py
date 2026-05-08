######################### IMPORTING MODULES/PACKAGES ###############################
import random, time, sys, os, pygame, threading
pygame.init()                      #initialize pygame

from inventory_manager import InventoryManager
player = InventoryManager()

########################## SOUND STUFF##############################################
pygame.mixer.pre_init(44100, -16, 2, 2048) # setup mixer to avoid sound lag

try:
    folder = "media"
    pygame.mixer.music.load(os.path.join(folder, 'an-turr.ogg'))#load music
    gain = pygame.mixer.Sound(os.path.join(folder,'jump.wav'))  #load sound
    fail = pygame.mixer.Sound(os.path.join(folder,'gain.mp3'))  #load sound
    uLose = pygame.mixer.Sound(os.path.join(folder,'uLoseSound.mp3'))  #load sound
    winSound = pygame.mixer.Sound(os.path.join(folder,'winSound.mp3'))
    introMusic = pygame.mixer.Sound(os.path.join(folder,'intro_music.mp3'))
    bgMusic = pygame.mixer.Sound(os.path.join(folder,'bgMusic.mp3'))
    suspense = pygame.mixer.Sound(os.path.join(folder,'suspense.mp3'))
except:
    raise(UserWarning, "could not load or play soundfiles in 'media' folder :-(")


###################### DEFINITIONS OF REUSABLE FUNCTIONS ###########p#################

def timed_input(prompt, timeout):
    result = [None]

    def get_input():
        result[0] = input(prompt)

    thread = threading.Thread(target=get_input)
    thread.daemon = True
    thread.start()

    thread.join(timeout)
    if thread.is_alive():
        return None  # Timed out
    return result[0]

# chooseOption function to force user to select 1 of ? options
def print_typewriter(str_to_print, speed_time, color=34):
    # for loop and sys.stdout to print one character of joke
    # at a time (with a small delay in between)

    for character in str_to_print:
        sys.stdout.write(f"\u001b[{color}m%s\u001b[0m" % character)  # Blue
        # Blue)
        sys.stdout.flush()
        time.sleep(speed_time)


def set_black_background_white_text():
    print("\033[0;97;40m", end="")


def reset_colors():
    print("\033[0m", end="")


def chooseOption(numberOfOptions):
    choice = 0
    while choice < 1 or choice > numberOfOptions:
        print('1 to ' + str(numberOfOptions) + '> ', end='')
        choice = input()
        if choice != '1' and choice != '2' and choice != '3' and choice != '4' and choice != '5':
            choice = 0
        if choice == '1' or choice == '2' or choice == '3' or choice == '4' or choice == '5':
            choice = int(choice)
        print('\n\n')
    return choice


def display_trust_bar(player):
    trust = player.get_trust()
    max_trust = 10
    filled = max(0, min(trust, max_trust))
    empty = max_trust - filled

    bar = "[" + "█" * filled + "-" * empty + "]"
    print("Mila's Trust: " + str(bar) + str(trust))


# pauses game until user presses enter
def pause():
    input('Press enter to continue.\n')


# colors mila's text
def print_mila(text):
    print("\u001b[38;5;114mMILA: " + text + "\u001b[0m")


# username funct
def getPlayerName():
    username = input("What's your name, survivor? ")
    print("Welcome to the apocalypse, " + username + "...\n")
    return username


name = getPlayerName()


###################### DEFINITIONS OF YOUR FUNCTIONS ############################
def skipIntro():
    skipOrCont = input("\nBefore we start, type '1' to skip the intro. If you want to see the intro, type '2'")
    if skipOrCont == '1':
        os.system("cls")
        wakeUp()
    elif skipOrCont == '2':
        start()
    else:
        print('error')


# function to introduce concept of text-based Python choose your own adventure game;
# then call the start() function to actually begin your game
def game_explanation():
    bgMusic.play()
    pygame.mixer.music.play(-1)
    print('\n')
    print_typewriter(f'Read carefully, {name}. The adventure changes each time you play depending on your choices.\n',
                     0.05)
    print_typewriter(
        'You will need to choose what to do in each situation. Choose wisely!\n', 0.05
    )
    print_typewriter(
        "For context, you have just moved to Smallville, California, and are currently in the middle of the best nap ever \n",
        0.05)
    print_typewriter('Try your best to survive!', 0.05)
    print_typewriter('Ready?\n\n', 0.05)
    skipIntro()


# start the game by setting up the location/scene
def start():
    # https://repl.it/@mrwatsonsst/ANSI-Escape-Colour-Codes-Python-Workaround for basic colourd text
    print('\u001b[31m<<<<<<<<<<<<<<<<<<<<<<<>>>>>>>>>>>>>>>>>>>>>>\u001b[0m')
    print(
        '\u001b[33m\u001b[51m Good morning, sleepy-head! \u001b[0m'
    )
    print('\u001b[31m<<<<<<<<<<<<<<<<<<<<<<<>>>>>>>>>>>>>>>>>>>>>>\u001b[0m\n')
    time.sleep(1)

    print(
        'You blink the sleep away, wiping away the drool on your face.'
    )
    print('...wait. This isnt YOUR drool...')
    print('Your eyes adjust to the light and you see...')
    print()
    time.sleep(2)

    wakeUp()


# a location/scene function
def wakeUp():
    print('You see a ZOMBIE drooling over you! His jaw and right eyeball hang \n dangerlously low')
    time.sleep(1)
    print(ASCII_ZMBI1)  # print scream ASCII art # replace this image tho
    time.sleep(1)
    print("Somehow, the zombie doesn't notice you've woken up ")
    time.sleep(1)
    print('Confused and groggy, you look around. This dream is VERY realistic')
    time.sleep(1)
    print(
        '**might aswell have some fun in my own dream** you think to yourself\n'
    )
    pause()

    print()
    print('What will you do?')
    print('  1 Throw a heavy object across the room')
    print('  2 Punch the zombie in the face')
    print('  3 Ask where he got his shirt from.')
    print('  4 Go back to sleep.')
    print('  5 Carefully sneak away...')

    choice = chooseOption(5)
    if choice == 1:
        throwBottle()
    elif choice == 2:
        violenceIsAnswer()
    elif 3 == choice:
        shirt()
    elif 4 == choice:
        takeANap()
    elif 5 == choice:
        sneakAway()
    else:
        print("Error!")


def takeANap():
    luck = random.choice(["not good luck", "bad luck", "horrible luck"])
    if luck == 'horrible luck':
        print('Sorry, you were eaten alive...')
        # You've lost... return to the start
        return
    elif luck == 'not good luck' or luck == 'bad luck':
        print('You try to sleep but a stray eyeball hits you in the face... \n')
        print('You just contracted the zombie virus...Better luck next time! ')
    else:
        print("error with luck code")
        return


def throwBottle():
    print('Looking around, you grab a waterbottle off the nightstand \n')
    pause()
    print('with all your strength, you throw the bottle so that it hits the wall with a thud')
    print('The zombie blinks at you and groans.\n')
    time.sleep(0.7)
    print('He seems almost pensive, deciding what to do...\n')
    time.sleep(1)
    print('After a century... he follows the sound, giving you a moment to yourself.\n')
    time.sleep(0.7)
    print('You jump up and run out of your house.\n')
    print('You decide to run to the only other place you know in this new town...school\n')

    atSchool()


# another location/scene/action function
def shirt():
    print("the zombie's messed up jaw shifts to... smile?")
    time.sleep(0.7)
    print("since when are the undead smart?...")
    time.sleep(0.7)
    print("You reach out, grabbing it's tattered shirt while an idea forms...")
    # opp for leveled choice
    time.sleep(1)
    print('What will you do?')
    print("  1 Pull it's shirt over it's head")
    print('  2 Ask if the material is cashmere.')
    print('  3 Fight it with your bare hands.')
    print('  4 RUUUUUUUUUUUNNNNNNNNNNNNNNNNN!!!!!!!!!!!!')

    choice = chooseOption(4)
    if 1 == choice:
        pullShirt()
    elif 2 == choice:
        cashmere()
    elif 3 == choice:
        violenceIsAnswer()
    elif 4 == choice:
        sneakAway()
    else:
        print("Error... goodbye")
def uLost():
    print('You made a bad choice!\n')
    time.sleep(1)
    print('Try to make better choices the next time you play!')
    return
# another location/scene/action function
def violenceIsAnswer():
    pygame.mixer.music.stop()
    suspense.play()
    print('Okay... On 5 we go for it...')
    i = 1
    for i in range(1, 6):
        print(i, '...')
        i += 1
        time.sleep(1)
    print('You launch yourself forward and your fist connects with a unwelcome, squishy, cold face.\n')
    time.sleep(0.5)
    print('WOW! OKAY! NOT A DREAM! \n')
    print('American Ninja Warrior taught you to run right now, and you sure did... \n')
    time.sleep(0.5)
    print('Giving Usain a run for his money, you sprint to the only place you know in this new town...School\n')

    atSchool()


# another location/scene/action function
def sneakAway():
    pygame.mixer.music.stop()
    suspense.play()
    print("Stuck in a panicked confusion, you wonder if \
    you should talk to your thearpist about this dream \n")
    time.sleep(0.5)
    print("Suddenly, another drop of drool hits your forehead...\n")
    print('WOW! OKAY! NOT A DREAM! \n')
    print('American Ninja Warrior taught you to run right now, and you sure did... \n')
    time.sleep(0.5)
    print('Giving Usain a run for his money, you sprint to the only place you know in this new town...School\n')

    atSchool()


# another location/scene function
def cashmere():
    uLost()


# another location/scene/action function
def pullShirt():
    pygame.mixer.music.stop()
    suspense.play()
    print("Thinking fast, you pull the end of the zombie's shirt over it's head!\n")
    time.sleep(0.5)
    print('WOW! OKAY! NOT A DREAM! \n')
    time.sleep(0.5)
    print("While it flops and flails, you get up and run out the door\n")
    time.sleep(0.5)
    print("In a sprint, you run to the only other place you know in town; your school\n")

    atSchool()


# another location/scene function
def takeANap():
    luck = random.choice(["good luck", "bad luck"])
    if 'bad luck' == luck:
        print('Sorry, you were eaten while you were napping.\n')
        print("Next time, don't sleep when there's a zombie in front of you ...\n")
    else:
        print('You were just dreaming! You woke up in your own bed.\n')
        print('Bye bye\n')
        return  # go back to while loop code block to play again or not


def atSchool():
    pygame.mixer.music.stop()
    pygame.mixer.music.load(os.path.join(folder, 'bgMusic.mp3'))
    pygame.mixer.music.play(-1)
    pause()
    print("Running into the corridor, you look around at the school\
crawling with undead in school uniforms \n")
    time.sleep(1)
    print(ASCII_ZOMBIES)
    time.sleep(1)
    print("Distracted, you run into a tall figure...\n")
    time.sleep(1)
    print("Expecting the worst, you are shocked when you meet Mila's \
dark, tired eyes \n")
    time.sleep(1)
    # make Mila's dialauge a diff color
    print_mila(f"O.M.G! What are you doing here {name}?\n")  # Greenish
    time.sleep(1)
    print("YOU: RUNNING? HELLO? ZOMBIES??? \n")
    time.sleep(1)
    print_mila("OH RIGHT! \n")
    time.sleep(1)
    print(" Mila's cold hand grabs yours and you run into the kitchen,\
locking the door\n")
    time.sleep(1)
    print("After catching your breath, you follow Mila to the stove,\
where she insists on making breakfast.\n")
    time.sleep(1)
    print("You and Mila sat together in history class, and are \
trauma bonded after surviving that class\n")
    time.sleep(1)
    print("Naturally, she is your first and only friend at this new school \
even if she seems a little strange...\n")
    time.sleep(1)
    print("Mila interuppts your thoughts and slides a plate in front of you.\n")
    print("The scrambled eggs look fine,but the bacon… it's practically raw. \n")
    time.sleep(1)
    print_mila('You like it crispy, right?" she asks,\
already biting into a bloody strip.\n')
    time.sleep(1)
    print("You hesitate. Mila always seemed a little weird, but this?\n")
    time.sleep(1.2)

    print('What will you do?')
    print("  1 Eat it (+ gain her trust)")
    print('  2 Refuse (& loose her trust')
    print('  3 Play a game and make it less awkward (and observe her)')
    print('  4 Distract her (& arm yourself)')

    # need to add 1 and 2
    choice = chooseOption(4)
    if 1 == choice:
        eatBreakfast(player)
    elif 2 == choice:
        refuseFood(player)
    elif 3 == choice:
        observeMila(player)
    elif 4 == choice:
        grabKnife(player)
    else:
        print("Error... goodbye")


# another location/scene function
def eatBreakfast(player):
    print("You pick up your fork and try the bacon. \n")
    time.sleep(0.8)
    time.sleep(0.8)
    print("You feel your stomach churn \U0001F92E")
    player.increase_strength()
    print("You feel stronger after eating, even if it is nasty.")
    print("It's cold, slimy, and makes your stomach churn.\n\
but Mila nods approvingly.")
    time.sleep(0.8)
    player.add_trust(4)
    display_trust_bar(player)
    gain.play()
    time.sleep(0.8)
    time.sleep(1)
    print('Suddenly, you are interrupted by a scream in the hallway')
    mazeGame(player)


# another location/scene function
def refuseFood(player):
    print("You push the plate away, feeling uneasy. \n")
    time.sleep(0.8)
    print("Mila shrugs and continues eating,\
but her eyes linger on you for too long...\n")
    player.add_trust(-2)
    display_trust_bar(player)
    fail.play()
    time.sleep(0.8)
    print('Suddenly, the tension is broken by a scream in the hallway')
    time.sleep(0.8)
    mazeGame(player)


# another location/scene function
def observeMila(player):
    print('You take the smallest bite possible of the eggs.\n')
    time.sleep(1.3)
    print('Desperatley thinking of a way to make this less awkward, you say... \n')
    time.sleep(0.7)
    print("YOU: So Mila, do you know how to play rock paper scissors?")
    print_mila("OBVI! Let's play! \n")  # Greenish
    player.add_trust(4)
    display_trust_bar(player)
    gain.play()
    time.sleep(0.8)
    print_mila('\n OK, ready?')
    time.sleep(0.8)
    ## the rock paper sissors game
    options = ["rock", "paper", "scissors"]
    player_score = 0
    mila_score = 0

    while player_score < 2 and mila_score < 2:
        player_choice = input("Choose rock, paper, or scissors: ").lower()
        if player_choice not in options:
            print("That's not a valid choice. Read the instructions & try again.")
            continue
        # chek if f thing right
        mila_choice = random.choice(options)
        print(f"Mila chooses {mila_choice}.")

        if player_choice == mila_choice:
            print("It's a tie!")
        elif (player_choice == "rock" and mila_choice == "scissors") or \
                (player_choice == "paper" and mila_choice == "rock") or \
                (player_choice == "scissors" and mila_choice == "paper"):
            print("You win this round.")
            player_score += 1
        else:
            print("Mila wins this round.")
            mila_score += 1

        print(f"Score — You: {player_score}, Mila: {mila_score}\n")

    if player_score == 2:
        winSound.play()
        print('"Oh..." Mila says with a reluctant smile.\n')
        print('You take this quiet moment to observe her...')
        time.sleep(1)
        print('You notice that her nails are longer than usual,\
    her eyes slightly sunken, and her lips are cracked and bloody.')
        time.sleep(0.8)
        print('You feel like you are staring too long, and try to say something...')
        time.sleep(0.8)
        print('Suddenly, you are interrupted by a scream in the hallway')
        time.sleep(0.8)
        mazeGame(player)
    else:
        fail.play()
        print_mila("YESS!!! I WIN I WIN I WIN")
        print("While watching her gloat and run around, you take a moment to observe her...\n")
        print('You notice that her nails are longer than usual,\
her eyes slightly sunken, and her lips are cracked and bloody.\n\n')
        time.sleep(1)
        print('You feel like you are staring too long, and try to say something...\n')
        time.sleep(1)
        print('Suddenly, you are interupted by a scream in the hallway\n')
        time.sleep(1)
        mazeGame(player)


# another location/scene function
# global var knife: either have it or dont
# changed for module inventory
def grabKnife(player):
    print('You look around the kitchen, an idea forming... \n')
    time.sleep(0.8)
    print('YOU: Mila, could you please grab me some pepper from the pantry?\n')
    time.sleep(0.8)
    print_mila("Sure, no problem")  # Greenish
    time.sleep(0.8)
    print('When she is out of sight, you jump up and grab the sharpest knife you see... \n')
    time.sleep(0.8)
    print("You wrap it in paper towel and hide it in your sock. \n")
    time.sleep(0.8)
    # knife is had now
    player.give_knife()
    print("With a racing heart, you try to sit down and wait for Mila\n")
    time.sleep(0.8)
    print("However, she walks in, seeing you beside the open knife drawer...\n")
    print_mila("Uh hey... What are you doing there?")
    print('"YOU: Uh, um..." \n You say as you stumble through a bad excuse.')
    fail.play()
    player.add_trust(-5)
    display_trust_bar(player)
    time.sleep(0.8)
    print('Suddenly, the tension is broken by a scream in the hallway\n')
    time.sleep(0.8)
    mazeGame(player)

# another location/scene function
def mazeGame(player):
    pause()

    print('\n\n\n')
    os.system("clear")
    set_black_background_white_text()  # makes dark mode on
    print('Following the scream, you guys wander the halls\n')
    time.sleep(1)
    print('Out of nowhere, the lights go out and you feel the ground shift\n')
    time.sleep(1)
    print('The now setting sun illuminates the halls, and you see the hallways twist and shift into a dark maze\n')
    time.sleep(1)
    print('Mila grabs your wrist, whispering: "We have to go. Now."\n')
    time.sleep(1)

    print('Hurry, you only have 10 seconds to make this choice')
    pause()
    print('Do you trust Mila?')
    print("  1 Follow Mila (& gain trust) ")
    print('  2 Run in the opposite direction (& lose trust)')
    print('  3 Demand answers')
    print('  4 Hide away from Mila & the maze')

    # Start the timer

    time_limit = 10  # 10 seconds time limit
    choice = timed_input("Choose (1-4): ", time_limit)

    if choice is None:
        print("\nToo slow! You took longer than 10 seconds. You lose.")
        uLost()  # You can define this function as you like
    else:
        try:
            choice = int(choice)
            if choice == 1:
                followMila(player)
            elif choice == 2:
                runAway(player)
            elif choice == 3:
                answers(player)
            elif choice == 4:
                hide(player)
            else:
                print("Invalid choice. Goodbye.")
        except ValueError:
            print("Invalid input. Not a number.")





def followMila(player):
    reset_colors()
    print("You made the choice in time\n")
    print("Conflicted, you decide to follow Mila\n")
    time.sleep(0.7)
    print('She shows the slightest smile, before grabbing your wrist')
    time.sleep(1)
    player.add_trust(3)
    display_trust_bar(player)
    time.sleep(0.7)
    print('Her bony hands dig into you, as she runs impossibly fast\n')
    time.sleep(0.7)
    print('You are so confused!! Why is she in such a rush? There are no zombies around us!\n')
    print('Suddenly, Mila starts to limp, slowing you down')
    time.sleep(2)
    print('She eventually falls onto her knees, writhing in pain...')

    # call transformation function here
    transformation(player)


def runAway(player):
    # USE CTRL C EXIT THING HERE.
    print("You made the choice in time\n")
    pause()
    print('Conflicted, you think back to this morning...\n')
    time.sleep(1)
    print("You remember the bloody breakfast Mila made you this morning\n")
    time.sleep(1)
    print("Looking at her, her cold, empty eyes, you make your desicion\n")
    time.sleep(1)
    print('Yep, not happening!')
    time.sleep(1)
    print("You turn on your heels and sprint down the opposite way, ignoring Mila's screams")
    fail.play()
    player.add_trust(-2)
    display_trust_bar(player)
    # maybe put trust mesages in diff color
    time.sleep(1)
    print('\n You sprint towards an exit up, grabbing the handle...')
    time.sleep(1)
    print('Your blood runs cold as you hear footsteps behind you')

    print('What will you do')
    print("  1 Leave the school & Mila")
    print('  2 Turn around and wander back into school')

    choice = chooseOption(2)
    if 1 == choice:
        interruptLeave()
    elif 2 == choice:
        goBackIn()
    else:
        print("Error... goodbye")
        return


def answers(player):
    print("You made the choice in time\n")
    pause()
    print("You made the choice in time\n")
    print('You take a moment to think...')
    time.sleep(1)
    print('YOU: Mila what is going on?')
    time.sleep(1)
    print_mila('THERE IS NO TIME FOR THI-')
    time.sleep(1)
    print('Suddenly, Mila start to limp, slowing you down')
    time.sleep(2)
    print('She eventully falls onto her knees, writhing in pain...')
    # call transformation funct here
    transformation(player)


def hide(player):
    print("You made the choice in time\n")
    pause()
    print('Conflicted, you think back to this morning...\n')
    time.sleep(0.7)
    print("You remember the bloody breakfast Mila made you this morning\n")
    time.sleep(0.7)
    print("Looking at her, her cold, empty eyes, you make your descion\n")
    time.sleep(1)
    print('Yep, not happening!')
    print('You turn and try to yourself into a supply closet')
    print('However, Mila is too quick, jumping in and cornering you... ')
    time.sleep(1)
    print('Suddenly, Mila start to limp, slowing you down')
    time.sleep(2)
    print('She eventully falls onto her knees, writhing in pain...')
    # call transformation funct here
    transformation(player)

    # This may have to be Cmd-C on a Mac.



def interruptLeave():
    try:
        input("Press Ctrl-C to push and LEAVE!\n")
    except KeyboardInterrupt:
        suspense.play()
        print("'\n\nI see you're trying to interrupt things...', says Mila behind you")
        pause()
        print("Internally, you scream in frustration!\
    \n It's bad enough that there are zombies, but they have to be dramatic too?")
        time.sleep(1)
        print("Let's just get this over with...")
        pushAndRun()
        # break
    else:
        print("Read the instructions...\n")

def goBackIn():
    print("You turn around, walking to see where the sounds are coming from...")
    pause()
    print('You turn around to see Mila running at you, looking scared\n')
    time.sleep(1)
    print('You try to run but your legs betray your instincts')
    pause()
    print('Suddenly, Mila start to limp, slowing down')
    time.sleep(2)
    print('She eventully falls onto her knees, writhing in pain...')
    # call transformation funct here

    transformation(player)


def transformation(player):
    print('Mila stumbles, clutching her head.\n\n')
    time.sleep(0.7)
    print('Her breath becomes ragged, her eyes bloodshot.\n')
    time.sleep(0.7)
    print('She grabs your arm, but her grip is too tight.\n')
    time.sleep(0.7)
    print('YOU: "Mila… are you okay?"\n')
    time.sleep(0.7)
    print_mila('(Shaking, muttering to herself)...So… hungry…\n ')
    time.sleep(0.7)
    print('Her teeth sharpen before your eyes.')
    print('Fantastic, the only other alive person in this town is also a zombie')
    time.sleep(1)
    print('Not to mention that she wants to eat you...')
    time.sleep(1)

    print('What do you do now?')
    print("  1 Try to talk her down ")
    print('  2 Push her away and run!!')
    print('  3 Fight her')
    print('  4 Let her bite you...')

    choice = chooseOption(4)
    if 1 == choice:
        talkHerDown(player)
    elif 2 == choice:
        pushAndRun()
    elif 3 == choice:
        fightHer(player)
    elif 4 == choice:
        letHerBiteYou()
    else:
        print("Error... goodbye")
        return


def talkHerDown(player):
    print("You hold up your hands. 'Mila, listen to me!'")
    time.sleep(1)
    pygame.mixer.music.stop()
    suspense.play()
    print("She freezes, her body trembling, eyes glowing red with hunger\n.")
    print("'This isn't you,' you plead, stepping forward...\n")
    print("'You're stronger than this. I know you can fight it.'\n")
    print("Her snarls fade, replaced by confusion.\n")

    if player.get_trust() > 1:
        print("Mila gasps, her eyes returning into normal. 'I... I remember now.'")
        time.sleep(1)
        print("'You're right. I'm still human', her voice fragile.")
        time.sleep(1)
        print("Tears roll down her cheeks, and she collapses into the floor human once more.")
        time.sleep(1)
        pygame.mixer.music.stop()
        winSound.play()
        print("GOOD ENDING \U0001F3C6: You saved Mila.")
    else:
        print("Her eyes flicker, then sharpen again, full of rage.")
        time.sleep(1)
        print("'I can't... fight it,' she growls, lunging at you.")
        time.sleep(1)
        print("Her claws tear through the air.")
        time.sleep(1)
        pygame.mixer.music.stop()
        uLose.play()
        print("BAD ENDING \U0001F9DF: Mila loses control. Should have gained her trust!!")
        time.sleep(1)
    time.sleep(3)
    thanks()


def pushAndRun():
    print("You shove Mila with all your strength.")
    time.sleep(1)
    print("She stumbles back, snarling, but you don't wait to see what happens.")
    time.sleep(1)
    print("You turn and sprint down the dark hallway, feet pounding the ground.")
    time.sleep(1)

    escape = random.choice(["escape", "caught"])

    if escape == "escape":
        print("You manage to break out of the maze, gasping for breath under the moonlit sky.")
        time.sleep(1)
        print("Safe... for now.")
        time.sleep(1)
        pygame.mixer.music.stop()
        pygame.mixer.music.load(os.path.join(folder, 'winSound.mp3'))
        winSound.play()
        print("GOOD ENDING: You escaped. \U0001F3C6")
    else:
        print("You hear footsteps gaining on you. Too late, you realize she's faster.")
        time.sleep(1)
        print("Her claws grab your shoulder, pulling you back into darkness.")
        time.sleep(1)
        pygame.mixer.music.stop()
        pygame.mixer.music.load(os.path.join(folder, 'uLoseSound.mp3'))
        uLose.play()
        print("BAD ENDING: Mila caught you \U0001F9DF.")
        thanks()



def fightHer(player):
    print("You reach for your ankle and prepare for a fight.")
    time.sleep(1)
    print("'I don't want to do this, Mila!' you shout, but she only growls.")
    time.sleep(1)
    print("Her claws slash through the air as you duck and dodge.")
    time.sleep(1)
    print("You take the knife out, holding it in front of yourself\
, but she's much stronger now.")
    time.sleep(1)

    if player.has_the_knife():
        print('Good thing you have a knife!')
        time.sleep(1)
        print("With all your energy, you knock Mila to the ground.")
        time.sleep(1)
        print("She lies there, panting, her eyes slowly fading back to normal.")
        time.sleep(1)
        print("'It's... over,' she whispers, regaining control.")
        time.sleep(1)
        pygame.mixer.music.stop()
        pygame.mixer.music.load(os.path.join(folder, 'winSound.mp3'))
        winSound.play()
        print("GOOD ENDING: You fought and won \U0001F3C6.")
    else:
        print("You misjudge her next move, and her claws rip into you.")
        time.sleep(1)
        print("Pain shoots through your body as you collapse to the ground.")
        time.sleep(1)
        print("Her snarls are the last thing you hear.")
        time.sleep(1)
        pygame.mixer.music.stop()
        pygame.mixer.music.load(os.path.join(folder, 'uLoseSound.mp3'))
        uLose.play()
        print("BAD ENDING \U0001F9DF: Mila overpowered you. Should have armed yourself!!")

    thanks()


def letHerBiteYou():
    print("You take a deep breath. 'Do it,' you say, holding your arm out.")
    time.sleep(1)
    print("Mila hesitates, her fangs bared, but your calmness seems to confuse her.")
    time.sleep(1)
    print("'What?' she snarls, but you remain still.")
    time.sleep(1)
    print("She lunges forward, sinking her teeth into your arm.")
    time.sleep(1)
    print("Pain burns through your veins, but you don't scream.")
    time.sleep(1)
    pygame.mixer.music.stop()
    pygame.mixer.music.load(os.path.join(folder, 'suspense.mp3'))
    suspense.play()
    bite_result = random.choice(["transformation", "death"])

    if bite_result == "transformation":
        print("The world spins, and darkness swallows you whole.")
        time.sleep(1)
        print("When you wake up, everything is sharper, clearer. Mila is by your side.")
        time.sleep(1)
        print("'Welcome to the other side,' she says with a grin.")
        time.sleep(1)
        pygame.mixer.music.stop()
        pygame.mixer.music.load(os.path.join(folder, 'winSound.mp3'))
        winSound.play()
        print("GOOD ENDING \U0001F3C6: You joined her, happy zombie life!.")
    else:
        print("The infection spreads too quickly, your body wracked with agony.")
        time.sleep(1)
        print("You collapse to the ground, unable to move as your vision fades.")
        time.sleep(1)
        pygame.mixer.music.stop()
        pygame.mixer.music.load(os.path.join(folder, 'uLoseSound.mp3'))
        uLose.play()
        print("BAD ENDING: The infection killed you. \U0001F9DF")

    thanks()


def thanks():
    print('\n\n\n Thanks for playing!!:)')
    pause()
    return


###################### SOME ASCII ART ############################

# ascii art source --> Jym Dyer (link unknown)
ASCII_ZMBI1 = r"""
                      @@@@%%%%%@  @                    
           @@@%####%%%%%%#%%%%@   @              
            @@@%%@@@@@@@@@@@@@@@@@@              
           @%#@%#*%@@%%#@@@@@@@@@@@@@@           
      @@@ @*#++++++*@*+*#####*++%@@%@@@@@        
     %++@@@#+++++++++++++++++*%@@%#%%@@@@@@@@    
    @#***%*=%@%*+++++++++++++++++++++*%@@@@@@@@  
    @#@*#*    .%@*++++++++++++++++++++*%%%@@@@@@@
   @#%%*%.   .. .@@*+++++++++++++++++###%%@@@@@  
   %#@*%+  .%@.   #@*++++++++++++++++*###@%@@%%@ 
  @*%*+@*  .-.   *%#+++++++++*++++++++*##%##@ @%@
@#+%**##@=      %*+++++++++#%#+++++++++###+*@    
@**+*#++*%@#***#+++++++++*@@@@@@#++++++*##+*@    
@#+*###*++++++++++++++++*#@-    -@@#+++*##+#@    
 @**#+**###**+++++++++++*+%. .=    #@%+*#*+@     
 @**#++++++++++++++++++*%*%  +=     #@###*#@     
 @**#*+++++*#*++++++++*%#+#+      .#@####*@      
 @**##++++++#@@#**+*+*%%+++#@%++*%@@######*+*%@  
 @*+*#*++++++*####%%%###++*++#@@@@%####%%%#+++%@ 
 @#+*#*++++++++++*@@###*+++#*++++*###%@@#+*+*#@@ 
 @#+*#*+%##****+++++++++++++*##*####@%*%@@@@@    
 @%+*#*+-: ==+%#%@%*++++++++++**#*#%#*@          
 @%+*#*@@@%..=*  @.-%*++++*#########++@          
  %+*##@@@@@@@@%*#-.@ -++*#######*+*#*@          
  %+*##@@@@@@@@@@@@@@@#+*###*%@ @@@@             
  @+*#*@@@@@@@@@@@@@@@#+#*+%@                    
  @+*#*#@@@@@@@@@@@@@@%**++%                     
  @**##%@@@@@@@@@@@@@@%+*++%                     
   %###@@@@@@@@@@@@@@@@++++%                     
   @%#@@@@@@@@@@@@@@@@@++**@                     
   @#*#==:#.@@*-%-@*--=++**@                     
   @#++#*#**#%%#**#*#*@+**#@                     
    @+++**+++++++++++*##*+@                      
    @*+*#***+**********+*#@                      
       @@@%#******#@@@                                                                                                               
"""


ASCII_ZOMBIES = r"""
                                            @@@@@            @                   
                @@@          @@@@@           @@@@                
              @@@@@         @@@@@@          @@@@@                
               @@@@@@          @@@         @@@@@                 
               @@@@            @@@@        @@@@@        @        
              @@@              @@@@@      @@@@        @@@@@@     
             @@@@     @@@@@@    @@@@    @@@@@          @@@@@     
             @@@@@   @@@@@@@@   @@@@   @@@@@@        @@@@@@@     
             @@@@@@  @@@@@@@@  @@@@@  @@@@@@     @      @@@@     
               @@@@@@  @@@@@@@@@@@@  @@@@@@  @@@@@@@@    @@@@    
                 @@@@@@@@@@@@@@@@@@  @@@@@@@ @@@@@@@@    @@@@    
            @@@@   @@@@@@@@@@@@@@@   @@@@@@@@@@@@@@@@    @@@@    
           @@@@@     @@@@@@@@@@@@@   @@@@@@@@@@@@@@@@  @@@@@@    
           @@@@@     @@@@@@@@@@@@@@  @ @@@@@@@@@@@@@@@@@@@@@@    
          @@@@@@@     @@@@@@@@@@@@@      @@@@@@@@@@@@@@@@@@@     
             @@@@@@    @@@@@@@@@@@@     @@@@@@@@@@@@@@@@@@@      
              @@@@@@    @@@@@@@@@@     @@@@@@@@@@@@@@@@@@@       
               @@@@@     @@@@@@@@@     @@@@@@@@@@@@@@            
                @@@@@    @@@@@@@@@@   @@@@@@@@@@@@@@             
                @@@@     @@@@@@@@@@@   @@@@@@@@@@@@@             
        @@@@@@@@@@@@   @@@@@@@@@@@@@  @@@@@@@@@@@@@              
        @@@@@@@@@@@@  @@@@@@@@@@@@@@  @@@@@@@@@@@@@@@            
       @@@@@@@@@@@@  @@@@@@@@ @@@@@@   @@@@@@@@@@@@@@@@          
      @@@@@@@@@@@@@ @@@@@@@@  @@@@@@    @@@@@@  @@@@@@@          
     @@@@@@@@@@@@@@@ @@@@@@@   @@@@@@   @@@@@@   @@@@@@          
     @@@@@@@@@@@@@@@@ @@@@@@   @@@@@@   @@@@@@@   @@@@           
       @@@@@@@@@@@@@@  @@@@@    @@@@@   @@@@@@   @@@@@           
       @@@@@@@@@@@@@   @@@@@@   @@@@@    @@@@@@ @@@@@            
       @@@@@@@@@@@@@@@ @@@@@@   @@@@@@   @@@@@ @@@@@@@           
       @@@@@@@@@@@@@@@@@@@@@    @@@@@@   @@@@@ @@@@@@            
       @@@@@@@@@@@@@@@@@@@@     @@@@@@@  @@@@@ @@@@@@@           
           @@@@@@@@   @@@       @@@@@@@  @@@@@    @@@@           
              @@@@@@@            @@@@@@  @@@@@@@                 
             @@ @@@@@            @@@@@@  @@@@@@@@                
                  @                @@@@      @@@@                
"""

###################### THE MAIN GAME LOOP ############################
# --------------------------- Game Loop -------------------------------
# Don't mess with this unless you really know what you are doing!!
while True:

    # Start the game
    game_explanation()
    player.reset()
    # "Play again" user option
    print('\nWould you like to play again? Y/N')
    playAgain = input()
    if playAgain == 'Y' or playAgain == 'y':
        continue  # continue loop
    elif playAgain == 'N' or playAgain == 'n':
        break  # leave while loop
    break

# You've exited the loop, so end the game...
# snd.quitScript()
print("Quitting...")
sys.exit(0)
quit()