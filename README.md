# Medal-Clip-Him
Medal-Clip-Him is a python script that clips your gameplay when saying "Medal clip him". It listenes for sentences from your microphone and if the picked up sentence is in a list of sentences, it will press a key that the user sets for cliping with Medal.

## Python version
The script was built using Python  `3.13.17`.

## Modules
The modules needed for this scripts are:
-speech_recognition
- pyttsx3
- ctypes
- time
- subprocess

## Settings
There are different settings you can tweek to your liking. Everything is explained using hastags in [main.py](main.py)

## Building the exe
To build the exe, use this command: `pyinstaller main.py --name "Medal-Clip-Him" -i "images/medal.ico"`

## Note
Yes this readme isn't very apealing, but in the future it will be upgraded.
