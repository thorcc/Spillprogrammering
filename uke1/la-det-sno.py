import pyxel
import random

pyxel.init(400, 400)

fnugg_x = [random.randint(0, pyxel.width) for _ in range(100)]
fnugg_y = [random.randint(-300, 0) for _ in range(100)]
fnugg_fart = [1 for _ in range(100)]
fnugg_radius = [random.randint(2, 4) for _ in range(100)]

def update():
    global fnugg_x, fnugg_y, fnugg_fart, fnugg_radius
    for i in range(len(fnugg_y)):
        if fnugg_y[i] < pyxel.height:
            fnugg_y[i] += fnugg_fart[i]
            
def draw():
    global fnugg_x, fnugg_y, fnugg_fart, fnugg_radius
    pyxel.cls(0)
    for i in range(len(fnugg_y)):
        pyxel.circ(fnugg_x[i], fnugg_y[i], fnugg_radius[i], 7)


pyxel.run(update, draw)
