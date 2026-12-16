# Vltava – dur, A = start, B = stop
# A: play, B:stop

def on_button_pressed_a():
    global hraje, i
    if hraje:
        return
    hraje = True
    while i < 15 and hraje:
        led.plot(i % 5, Math.idiv(i, 5))
        # ukazatel postupu
        music.play_tone(dur[i], delky[i] * 150) # delky[i] * 130 - 30
        basic.pause(30)
        i += 1
    hraje = False
    basic.clear_screen()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global hraje
    hraje = False
    music.stop_all_sounds()
input.on_button_pressed(Button.B, on_button_pressed_b)

i = 0
hraje = False
delky: List[number] = []
dur: List[number] = []

dur = [330,
    370,
    415,
    440,
    494,
    494,
    554,
    554,
    494,
    440,
    440,
    415,
    370,
    370,
    330]
delky = [2, 1, 2, 1, 3, 3, 3, 3, 6, 3, 3, 6, 3, 3, 6]