import pyxel

pyxel.init(400, 400)

ball_x = 20
ball_y = 190

def update():
    global ball_x, ball_y
    if pyxel.btnp(pyxel.KEY_LEFT, hold=1, repeat=1):
        ball_x -= 5
    if pyxel.btnp(pyxel.KEY_RIGHT, hold=1, repeat=1):
        ball_x += 5

def draw():
    global ball_x, ball_y
    pyxel.cls(3)
    pyxel.circ(ball_x, ball_y, 20, 10)

pyxel.run(update, draw)
