import getpass
from resources.lib import pynput

keyboard = pynput.keyboard
mouse = pynput.mouse

# Asking for Key
chosenKey = input("CHOOSE A KEY FOR TOGGLING AUTO-MINE: ")[:1]

# Mining process
controller = mouse.Controller()
m1 = mouse.Button.left

def mineFunc(mining):
    if mining == True:
        controller.press(m1)
    else:
        controller.release(m1)
    return mining

# Mining check
mining = False
def on_press(key):
    global mining
    try:
        if key.char == chosenKey.lower() or key.char == chosenKey.upper():
            mining = not mining
            mineFunc(mining)

    except AttributeError:
        pass


listener = keyboard.Listener(on_press=on_press)
listener.start()

# INTRO TEXT
print(f"""
    AUTO-MINER V0.1
    THIS PROGRAM RUNS IN THE BACKGROUND.
    USE KEY {chosenKey.upper()} TO TOGGLE AUTO-MINE ON OR OFF.
    AUTO MINE HOLDS LEFT MOUSE BUTTON.

    HIT ENTER TO END PROGRAM.
    -----------------------------------------------------------------------------------
    """)
getpass.getpass(prompt="Press enter to close program: ")