#Play the George Fox University Alma Mater, using the Motor as the speaker
# By Kevin Stanton, with help from ChatGPT. 2025-03-05
from machine import *

MAX_PWM = 65534 # Motor holds when actually at full power

dirPin = Pin(14, Pin.OUT)
speedPin = PWM(Pin(15, Pin.OUT))
speedPin.freq(50)
effort = 0.1 
speedPin.duty_u16(int(effort*MAX_PWM))

def set_pitch(freq):
    if freq < 50:
        freq = 50
    speedPin.freq(int(freq+0.5))

from time import sleep

# Set BPM (beats per minute)
BPM = 180  
EIGHTH_NOTE_DURATION = (60 / BPM) / 2  # Duration of an eighth note in seconds

# Define note frequencies (A4 = 440Hz reference)
NOTE_FREQUENCIES = {
    "C3": 130.81, "C#3": 138.59, "D3": 146.83, "D#3": 155.56, "E3": 164.81, "F3": 174.61, 
    "F#3": 185.00, "G3": 196.00, "G#3": 207.65, "A3": 220.00, "A#3": 233.08, "B3": 246.94,
    "C4": 261.63, "C#4": 277.18, "D4": 293.66, "D#4": 311.13, "E4": 329.63, "F4": 349.23,
    "F#4": 369.99, "G4": 392.00, "G#4": 415.30, "A4": 440.00, "A#4": 466.16, "B4": 493.88,
    "C5": 523.25, "D5": 587.33, "E5": 659.25, "F5": 698.46, "G5": 783.99, "A5": 880.00,
    "REST": 0  # Silence for rests
}

def play_song(notes):
    """Plays a song where notes are given as ('NOTE', duration_in_eighth_notes)."""
    for note, duration in notes:
        freq = NOTE_FREQUENCIES.get(note.upper(), 0)  # Get frequency, default to 0 if note is invalid
        set_pitch(freq)  
        sleep(duration * EIGHTH_NOTE_DURATION)  
    set_pitch(0)  # Ensure silence at the end

# Example song using note names
song = [
    ("D4", 3),
    ("C#4", 1),
    ("D4", 3),
    ("C#4", 1),
    ("D4", 2),
    ("A#3", 2),
    ("F3", 2),
    ("A#3", 2),
    ("C4", 2),
    ("B3", 2),
    ("C4", 2),
    ("F4", 2),
    ("D4", 3),
    ("C4", 1),
    ("A#3", 4),
    ("D4", 3),
    ("C#4", 1),
    ("D4", 3),
    ("C#4", 1),
    ("D4", 2),
    ("A#3", 2),
    ("F3", 2),
    ("A#3", 2),
    ("A3", 2),
    ("D4", 2),
    ("C4", 3),
    ("A#3", 1),
    ("A3", 2),
    ("G3", 2),
    ("F3", 4)
]

while True:
    print("SING ALONG!!")
    try:
        play_song(song)
    except:
        #reset the pin (so the PWM stops)
        none = Pin(15, Pin.OUT)
        print("\n\n\nStopping the music. Sad... :-(")
        break
