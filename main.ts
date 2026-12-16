// Vltava – dur, A = start, B = stop
// A: play, B:stop
let dur = [330, 370, 415, 440, 494, 494, 554, 554, 494, 440, 440, 415, 370, 370, 330]
let delky = [2, 1, 2, 1, 3, 3, 3, 3, 6, 3, 3, 6, 3, 3, 6]
let hraje = false

input.onButtonPressed(Button.A, function () {
    if (hraje) return
    hraje = true
    for (let i = 0; i < 15 && hraje; i++) {
        led.plot(i % 5, Math.idiv(i, 5))  // ukazatel postupu
        music.playTone(dur[i], delky[i] * 130 - 30)
        basic.pause(30)
    }
    hraje = false
    basic.clearScreen()
})

input.onButtonPressed(Button.B, function () {
    hraje = false
    music.stopAllSounds()
})