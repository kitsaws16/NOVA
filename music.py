import subprocess
import ctypes
import keyboard
import time


def play_music(song, artist):

    print("Verity: Opening Spotify for", song)

    subprocess.Popen(["start", "spotify:"], shell=True)
    time.sleep(3)
    keyboard.press_and_release("ctrl", "l")
    keyboard.write(song + " by " + artist, interval=0.1)
    keyboard.press_and_release("enter")



def pause_music():

        print("Verity: Pausing/Resuming...")
        ctypes.windll.user32.keybd_event(0xB3, 0, 0, 0)
        ctypes.windll.user32.keybd_event(0xB3, 0, 2, 0)
        isPlaying = False

def next_song():
    print("Verity: Skipping to the next song...")
    ctypes.windll.user32.keybd_event(0xB0, 0, 0, 0)
    ctypes.windll.user32.keybd_event(0xB0, 0, 2, 0)