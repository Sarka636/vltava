//  Vltava – dur, A = start, B = stop
//  A: play, B:stop
input.onButtonPressed(Button.A, function on_button_pressed_a() {
    
    if (hraje) {
        return
    }
    
    hraje = true
    while (i < 15 && hraje) {
        led.plot(i % 5, Math.idiv(i, 5))
        //  ukazatel postupu
        music.playTone(dur[i], delky[i] * 150)
        //  delky[i] * 130 - 30
        basic.pause(30)
        i += 1
    }
    hraje = false
    basic.clearScreen()
})
input.onButtonPressed(Button.B, function on_button_pressed_b() {
    
    hraje = false
    music.stopAllSounds()
})
let i = 0
let hraje = false
let delky : number[] = []
let dur : number[] = []
dur = [330, 370, 415, 440, 494, 494, 554, 554, 494, 440, 440, 415, 370, 370, 330]
delky = [2, 1, 2, 1, 3, 3, 3, 3, 6, 3, 3, 6, 3, 3, 6]
