import speech_recognition as sr
import pyttsx3
import ctypes
import time
import subprocess

# For opening medal add your file path to the medal exe or link
pathToMedal = r"C:\Users\Korisnik\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Medal.lnk"

# For key press
user32 = ctypes.windll.user32

# Mouse keys is 0 while keyboard keys is 1. Chnage if needed.
clipKeyChoice = 0

if clipKeyChoice == 0:
    # Mouse button 4 functionality
    INPUT_MOUSE = 0
    MOUSEEVENTF_XDOWN = 0x0080
    MOUSEEVENTF_XUP = 0x0100

    # Mouse button 5 is 0x001 while mouse button 4 is 0x002. Change if needed.
    XBUTTON = 0x0002

    ULONG_PTR = ctypes.c_ulonglong if ctypes.sizeof(ctypes.c_void_p) == 8 else ctypes.c_ulong

    class MOUSEINPUT(ctypes.Structure):
        _fields_ = [
            ("dx", ctypes.c_long),
            ("dy", ctypes.c_long),
            ("mouseData", ctypes.c_long),
            ("dwFlags", ctypes.c_long),
            ("time", ctypes.c_long),
            ("dwExtraInfo", ULONG_PTR)
        ]

    class INPUT(ctypes.Structure):
        _fields_ = [
            ("type", ctypes.c_long),
            ("mi", MOUSEINPUT)
        ]

    def click_xbutton(button = XBUTTON, hold = 0.05):
        down = INPUT(
            type = INPUT_MOUSE,
            mi = MOUSEINPUT(0, 0, button, MOUSEEVENTF_XDOWN, 0, 0)
        )
        up = INPUT(
            type = INPUT_MOUSE,
            mi = MOUSEINPUT(0, 0, button, MOUSEEVENTF_XUP, 0, 0)
        )

        user32.SendInput(1, ctypes.byref(down), ctypes.sizeof(INPUT))
        time.sleep(hold)
        user32.SendInput(1, ctypes.byref(up), ctypes.sizeof(INPUT))

else:
    # Keyboard keys
    INPUT_KEYBOARD = 1
    KEYEVENTF_KEYUP = 0x0002

    VK_CONTROL = 0x11
    VK_SHIFT = 0x10
    VK_F8 = 0x77
    VK_F12 = 0x7B

    ULONG_PTR = ctypes.c_ulonglong if ctypes.sizeof(ctypes.c_void_p) == 8 else ctypes.c_ulong

    ULONG_PTR = ctypes.c_ulonglong if ctypes.sizeof(ctypes.c_void_p) == 8 else ctypes.c_ulong


    class KEYBDINPUT(ctypes.Structure):
        _fields_ = [
            ("wVk", ctypes.c_ushort),
            ("wScan", ctypes.c_ushort),
            ("dwFlags", ctypes.c_ulong),
            ("time", ctypes.c_ulong),
            ("dwExtraInfo", ULONG_PTR),
        ]


    class INPUT_UNION(ctypes.Union):
        _fields_ = [
            ("ki", KEYBDINPUT),
            ("padding", ctypes.c_ubyte * 32),
        ]


    class INPUT(ctypes.Structure):
        _fields_ = [
            ("type", ctypes.c_ulong),
            ("u", INPUT_UNION),
        ]


    def send_key_down(vk):
        inp = INPUT(type=INPUT_KEYBOARD, u=INPUT_UNION(ki=KEYBDINPUT(vk, 0, 0, 0, 0)))
        user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


    def send_key_up(vk):
        inp = INPUT(type=INPUT_KEYBOARD, u=INPUT_UNION(ki=KEYBDINPUT(vk, 0, KEYEVENTF_KEYUP, 0, 0)))
        user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


    def tap_key(vk, hold=0.05):
        send_key_down(vk)
        time.sleep(hold)
        send_key_up(vk)


    def tap_combo(vks, hold=0.05):
        for vk in vks:
            send_key_down(vk)
        time.sleep(hold)
        for vk in reversed(vks):
            send_key_up(vk)


# Say something
def speak(message):
    engine = pyttsx3.init()

    engine.setProperty('rate', 125)

    voices = engine.getProperty('voices')
    engine.setProperty('volume', 1.0)

    # voices[0] is male voice while voices[1] is female voice. Change if needed.
    engine.setProperty('voice', voices[0].id)
    
    engine.say(message)
    engine.runAndWait()
    engine.stop()


# Main function
def main():
    # Opens Medal
    try:
        subprocess.Popen(["cmd", "/c", "start", "", pathToMedal], shell=False)
    except:
        choice = input("There was an error with opening Medal. Do you wan to procede (y/n)?\n> ").lower()
        if choice == "n":
            return
        
    # Setting up the recognizer
    recognizer = sr.Recognizer()
    recognizer.pause_treshold = 0.6
    recognizer.dynamic_energy_treshold = True


    # Key words
    # Medal clip him
    commandsHim = ["medal clip him", "medal clip", "metal clip him", "metal clip",
                "metal cl", "metal cl him", "meadow cliff him", "meadow cliff",
                "meadow clip him", "metal cliff", "mega clip", "mega clip him",
                "mega cliff", "mega cliff him", "metal clifton", "metal clifton him",
                "metal collection", "metal collection him", "medal cliff", "metal cliff hymn",
                "model clip him", "motel club him", "normative clip him", "metal clif", "him", "clip him"]

    # Medal clip that
    commandsThat = ["medal clip that", "metal clip that", "meadow cliff that", "meadow clip that",
                    "mega clip that", "mega cliff that", "motel club dad", "motoclub", "moto club",
                    "normative clip that", "miracle of that", "motor clip", "metal clipping",
                    "metal club dot", "no clip that", "them", "clip them"]

    # Medal clip him again
    commandsHimAgain = ["medal clip him again", "medal clip again", "metal clip him again", "metal clip again",
                "metal cl again", "metal cl him again", "meadow cliff him again", "meadow cliff again",
                "meadow clip him again", "metal cliff again", "mega clip again", "mega clip him again",
                "mega cliff again", "mega cliff him again", "metal clifton again", "metal clifton him again",
                "metal collection again", "metal collection him again", "medal cliff again", "metal cliff hymn again",
                "model clip him again", "motel club him again", "normative clip him again", "metal clif again", "him again", "clip him again"]

    # Medal clip that again
    commandsThatAgain = ["medal clip that again", "metal clip that again", "meadow cliff that again", "meadow clip that again",
                    "mega clip that again", "mega cliff that again", "motel club dad again", "motoclub again", "moto club again",
                    "normative clip that again", "miracle of that again", "motor clip again", "metal clipping again",
                    "metal club dot again", "no clip that again", "that again", "clip that again", "metal cliff him again", "meadow clifton again"]

    print("The program ran")
    # Runs voice engine
    with sr.Microphone() as mic:
        # Calibrates microphone
        print("Calibrating microphone... stay quiet for a second.")
        recognizer.adjust_for_ambient_noise(mic, duration=0.7)
        print("Ready.")

        while True:
            # Listens for key words 
            try:  
                audio = recognizer.listen(mic)

                text = recognizer.recognize_google(audio, language="en-US").lower()
                text = text.lower()

                # Small check
                print(f"Recognized: {text}")

                # If key word/words said, click mouse button 4
                if text in commandsHim or text in commandsHimAgain:
                    if clipKeyChoice == 0:
                        click_xbutton(XBUTTON)
                    else:
                        tap_key(VK_F8)
                        # For key combinations. Change if needed
                        # tap_combo([VK_CONTROL, VK_SHIFT, VK_F12])
                    speak("Cliped him")
                    print("Cliped him")
                elif text in commandsThat or text in commandsThatAgain:
                    if clipKeyChoice == 0:
                        click_xbutton(XBUTTON)
                    else:
                        tap_key(VK_F8)
                        # For key combinations. Change if needed
                        # tap_combo([VK_CONTROL, VK_SHIFT, VK_F12])
                    speak("Cliped that")
                    print("Cliped that")

            # Error handeling
            except sr.UnknownValueError:
                recognizer = sr.Recognizer()
                continue
    # Stops voice engine
    # engine.stop()

if __name__ == "__main__":
    main()