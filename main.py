# Vltava (B. Smetana) – micro:bit
# Tóny v Hz: E Fis G A H H C C H A A G Fis Fis E
moll = [330, 370, 392, 440, 494, 494, 523, 523, 494, 440, 440, 392, 370, 370, 330]
delky = [2, 1, 2, 1, 3, 3, 3, 3, 6, 3, 3, 6, 3, 3, 6]  # v osminách
DOBA = 130  # ms na jednu osminu

# Dur = stejná melodie, jen G -> Gis (415) a C -> Cis (554)
dur: List[number] = []
for t in moll:
    if t == 392:
        dur.append(415)
    elif t == 523:
        dur.append(554)
    else:
        dur.append(t)

hraje = False

def reka(posun: number, most: bool):
    basic.clear_screen()
    for x in range(5):
        # dva řádky vln, jasnější každá třetí tečka
        led.plot_brightness(x, 3, 255 if (x - posun) % 3 == 0 else 40)
        led.plot_brightness(x, 4, 255 if (x + 1 - posun) % 3 == 0 else 20)
        # Karlův most
        if most:
            led.plot_brightness(x, 0, 180)
            if x % 2 == 0:
                led.plot_brightness(x, 1, 180)
                led.plot_brightness(x, 2, 180)

def zahraj(melodie: List[number], most: bool):
    for i in range(len(melodie)):
        reka(i, most)
        music.play_tone(melodie[i], delky[i] * DOBA - 30)
        basic.pause(30)  # mezera mezi stejnými tóny

def on_button_pressed_a():
    global hraje
    if hraje:
        return
    hraje = True
    # Pramen
    for k in range(15):
        basic.clear_screen()
        led.plot_brightness(1, k % 5, 255)
        led.plot_brightness(3, (k + 2) % 5, 255)
        basic.pause(120)
    # Melodie: 2x moll, pak dur s mostem
    zahraj(moll, False)
    zahraj(moll, False)
    zahraj(dur, True)
    basic.show_icon(IconNames.HEART)
    basic.pause(1500)
    basic.clear_screen()
    hraje = False
input.on_button_pressed(Button.A, on_button_pressed_a)

# Po zapnutí hned hraj (stejné jako stisk A)
on_button_pressed_a()