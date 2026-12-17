import pyxel

pyxel.init(160, 120) # oppretter et vindu på 160x120 piksler

def update():
    # en funksjon for å oppdatere spillogikk
    # f.eks. oppdatere posisjonen til en ball
    pass

def draw():
    # en funksjon for å tegne figurer på skjermen
    
    pyxel.rect(10, 10, 20, 20, 11)


pyxel.run(update, draw)
