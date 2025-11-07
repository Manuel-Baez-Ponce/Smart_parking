from machine import Pin, PWM, Timer

entrada = Pin(26, Pin.IN, Pin.PULL_DOWN)
salida = Pin(0, Pin.IN, Pin.PULL_DOWN)

ledAccesoOK = Pin(22, Pin.OUT)
ledSinEspacio = Pin(21, Pin.OUT)

puerta = PWM(Pin(20))
puerta.freq(50)
delay = Timer()

espacios = [
    Pin(1, Pin.IN, Pin.PULL_DOWN),
    Pin(2, Pin.IN, Pin.PULL_DOWN),
    Pin(3, Pin.IN, Pin.PULL_DOWN),
    Pin(4, Pin.IN, Pin.PULL_DOWN),
    Pin(5, Pin.IN, Pin.PULL_DOWN),
    Pin(6, Pin.IN, Pin.PULL_DOWN)
]

segmentos = [
    Pin(17, Pin.OUT),   # a
    Pin(16, Pin.OUT),   # b
    Pin(15, Pin.OUT),   # c
    Pin(14, Pin.OUT),   # d
    Pin(13, Pin.OUT),   # e
    Pin(18, Pin.OUT),   # f
    Pin(19, Pin.OUT)    # g
]

indicadores = [
    Pin(12, Pin.OUT),
    Pin(11, Pin.OUT),
    Pin(10, Pin.OUT),
    Pin(9, Pin.OUT),
    Pin(8, Pin.OUT),
    Pin(7, Pin.OUT),
]

digitos = [
    [0, 0, 0, 0, 0, 0, 1],  # 0
    [1, 0, 0, 1, 1, 1, 1],  # 1
    [0, 0, 1, 0, 0, 1, 0],  # 2
    [0, 0, 0, 0, 1, 1, 0],  # 3
    [1, 0, 0, 1, 1, 0, 0],  # 4
    [0, 1, 0, 0, 1, 0, 0],  # 5
    [0, 1, 0, 0, 0, 0, 0],  # 6
    [0, 0, 0, 1, 1, 1, 1],  # 7
    [0, 0, 0, 0, 0, 0, 0],  # 8
    [0, 0, 0, 0, 1, 0, 0]   # 9
    #a, b, c, d, e, f, g#
]

ledAccesoOK.value(0)
ledSinEspacio.value(0)
for i in range(7):
    segmentos[i].value(1)

def setDigito(digit):
    for i in range(7):
        segmentos[i].value(digitos[digit][i])

def getEspacios() -> int:
    contador = 6
    for i in range(6):
        contador -= espacios[i].value()
        indicadores[i].value(espacios[i].value())
    return contador

def openPuerta():
    puerta.duty_ns(500000)
    delay.init(period=2500, mode=Timer.ONE_SHOT, callback=lambda t:puerta.duty_ns(1500000))

def main():
    setDigito(6)
    while True:
        espaciosVacios = getEspacios()
        if salida.value():
            setDigito(espaciosVacios)
        if espaciosVacios > 0:
            ledAccesoOK.on()
            ledSinEspacio.off()
c                openPuerta()
                setDigito(espaciosVacios - 1)
        else:
            ledAccesoOK.off()
            ledSinEspacio.on()

if __name__=='__main__':
    main()