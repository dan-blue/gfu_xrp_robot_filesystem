#This program implements a simple state machine that flashes an LED
# in order to communicate a message in morse code. It is used to ensure
# programs that should include only non-blocking function calls, are not
# also making blocking calls, else the morse is interrupted.

import time 

############################
MORSE_CODE = {
    'A': '.-',   'B': '-...', 'C': '-.-.', 'D': '-..',
    'E': '.',    'F': '..-.', 'G': '--.',  'H': '....',
    'I': '..',   'J': '.---', 'K': '-.-',  'L': '.-..',
    'M': '--',   'N': '-.',   'O': '---',  'P': '.--.',
    'Q': '--.-', 'R': '.-.',  'S': '...',  'T': '-',
    'U': '..-',  'V': '...-', 'W': '.--',  'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '0': '-----','1': '.----','2': '..---','3': '...--',
    '4': '....-','5': '.....','6': '-....','7': '--...',
    '8': '---..','9': '----.', 'BK': '-...-.-'
}

class MorseSender:
    def __init__(self, led_on, led_off, wpm=15):
        self.led_on = led_on
        self.led_off = led_off
        self.wpm = wpm
        self.dot_time = 1.2 / wpm  # in seconds
        self.queue = []
        self.state = 'idle'
        self.symbols = ''
        self.index = 0
        self.last_time = time.ticks_ms()

    def send(self, text):
        self.queue.append(MORSE_CODE['BK'])
        for ch in text.upper():
            if ch == ' ':
                self.queue.append(' ')
            elif ch in MORSE_CODE:
                self.queue.append(MORSE_CODE[ch])
        self.queue.append(MORSE_CODE['7'])
        self.queue.append(MORSE_CODE['3'])
        self.queue.append(MORSE_CODE['E'])
        self.queue.append(MORSE_CODE['E'])
        self.queue.append(' ')
        self.queue.append(' ')
        self.the_message_encoded = list(self.queue)
        self.state = 'idle'

    def update(self):
        now = time.ticks_ms()

        if self.state == 'idle':
            if not self.queue:
                self.queue = list(self.the_message_encoded)
            item = self.queue.pop(0)
            if item == ' ':
                self.state = 'wait'
                self.last_time = now
                self.wait_time = int(self.dot_time * 7 * 1000)  # Inter-word gap
            else:
                self.symbols = item
                self.index = 0
                self.state = 'sending'
        elif self.state == 'sending':
            if self.index >= len(self.symbols):
                self.state = 'wait'
                self.last_time = now
                self.wait_time = int(self.dot_time * 3 * 1000)  # Inter-character gap
                return
            sym = self.symbols[self.index]
            self.led_on()
            self.last_time = now
            self.duration = int(self.dot_time * 1000 * (1 if sym == '.' else 3))
            self.state = 'on'
        elif self.state == 'on':
            if time.ticks_diff(now, self.last_time) >= self.duration:
                self.led_off()
                self.last_time = now
                self.wait_time = int(self.dot_time * 1000)  # Intra-character space
                self.state = 'pause'
        elif self.state == 'pause':
            if time.ticks_diff(now, self.last_time) >= self.wait_time:
                self.index += 1
                self.state = 'sending'
        elif self.state == 'wait':
            if time.ticks_diff(now, self.last_time) >= self.wait_time:
                self.state = 'idle'

#m = MorseSender(led_on, led_off)
#m.send("abc")

#while True:
#    m.update()

