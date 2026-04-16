import os
import sys
import pygame
from random import randint, random

if getattr(sys, "frozen", False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(os.path.abspath(__file__))

# Support both packaged exe and running from the source or dist folder
possible_assets = [
    os.path.join(base_path, "assets"),
    os.path.join(base_path, "dist", "assets"),
]
for path in possible_assets:
    if os.path.isdir(path):
        assets_path = path
        break
else:
    raise FileNotFoundError(f"Assets folder not found. Checked: {possible_assets}")

alphabet = 'abcdefghijklmnopqrstuvwxyz'
random_number = randint(0, 25)
letter = alphabet[random_number]

pygame.init()
pygame.mixer.init()  # pastikan sound aktif
pygame.mixer.music.set_volume(1.0)  # atur volume (0.0 - 1.0)

window = pygame.display.set_mode((800, 700))
pygame.display.set_caption("Vocals")
clock = pygame.time.Clock()

background = pygame.image.load(os.path.join(assets_path, "background", "background.png")).convert_alpha()
background = pygame.transform.scale(background, (800, 700))

voicalist_mouth_closed = pygame.image.load(os.path.join(assets_path, "sprite", "vocalsmouthclose.png")).convert_alpha()
vocalist_mouth_closed = pygame.transform.scale(voicalist_mouth_closed, (150, 200))
vocalist_mouth_open = pygame.image.load(os.path.join(assets_path, "sprite", "vocalsmouthopen.png")).convert_alpha()
vocalist_mouth_open = pygame.transform.scale(vocalist_mouth_open, (150, 200))
vocnow = vocalist_mouth_closed
timer = 0
is_open = False
active = True  # 🔥 status huruf aktii
sound1 = pygame.mixer.Sound(os.path.join(assets_path, "sound", "s1.wav"))
sound2 = pygame.mixer.Sound(os.path.join(assets_path, "sound", "s2.wav"))
sound3 = pygame.mixer.Sound(os.path.join(assets_path, "sound", "s3.wav"))
sound4 = pygame.mixer.Sound(os.path.join(assets_path, "sound", "s4.wav"))
sound5 = pygame.mixer.Sound(os.path.join(assets_path, "sound", "s5.wav"))
bubsize = 75
# load hurui
a = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_a.png")).convert_alpha(), (bubsize, bubsize))
b = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_b.png")).convert_alpha(), (bubsize, bubsize))
c = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_c.png")).convert_alpha(), (bubsize, bubsize))
d = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_d.png")).convert_alpha(), (bubsize, bubsize))
e = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_e.png")).convert_alpha(), (bubsize, bubsize))
f = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_f.png")).convert_alpha(), (bubsize, bubsize))
g = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_g.png")).convert_alpha(), (bubsize, bubsize))
h = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_h.png")).convert_alpha(), (bubsize, bubsize))
i = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_i.png")).convert_alpha(), (bubsize, bubsize))
j = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_j.png")).convert_alpha(), (bubsize, bubsize))
k = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_k.png")).convert_alpha(), (bubsize, bubsize))
l = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_l.png")).convert_alpha(), (bubsize, bubsize))
m = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_m.png")).convert_alpha(), (bubsize, bubsize))
n = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_n.png")).convert_alpha(), (bubsize, bubsize))
o = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_o.png")).convert_alpha(), (bubsize, bubsize))
p = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_p.png")).convert_alpha(), (bubsize, bubsize))
q = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_q.png")).convert_alpha(), (bubsize, bubsize))
r = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_r.png")).convert_alpha(), (bubsize, bubsize))
s = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_s.png")).convert_alpha(), (bubsize, bubsize))
t = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_t.png")).convert_alpha(), (bubsize, bubsize))
u = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_u.png")).convert_alpha(), (bubsize, bubsize))
v = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_v.png")).convert_alpha(), (bubsize, bubsize))
w = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_w.png")).convert_alpha(), (bubsize, bubsize))
x = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_x.png")).convert_alpha(), (bubsize, bubsize))
y = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_y.png")).convert_alpha(), (bubsize, bubsize))
z = pygame.transform.scale(pygame.image.load(os.path.join(assets_path, "buble", "buble_z.png")).convert_alpha(), (bubsize, bubsize))


def play_random_sound():
    sounds = [sound1, sound2, sound3, sound4, sound5]
    sounds[randint(0, 4)].play()

# print(f"press {letter}")
angka = random_number
if angka == 0: current_image = a
if angka == 1: current_image = b
if angka == 2: current_image = c
if angka == 3: current_image = d
if angka == 4: current_image = e
if angka == 5: current_image = f
if angka == 6: current_image = g
if angka == 7: current_image = h
if angka == 8: current_image = i
if angka == 9: current_image = j
if angka == 10: current_image = k
if angka == 11: current_image = l
if angka == 12: current_image = m
if angka == 13: current_image = n
if angka == 14: current_image = o
if angka == 15: current_image = p
if angka == 16: current_image = q
if angka == 17: current_image = r
if angka == 18: current_image = s
if angka == 19: current_image = t
if angka == 20: current_image = u
if angka == 21: current_image = v
if angka == 22: current_image = w
if angka == 23: current_image = x
if angka == 24: current_image = y
if angka == 25: current_image = z

xpos = 0
ypos = 0
spawn_time = 0
delay = 3000 # 3 detik

show_buble = True

score = 0

fortimer = 0
fornote = 0
forwait = 0

xm = randint(0, 800 - 23)
ym = randint(0, 600)

running = True
while running:
    dt = clock.tick(60) / 1000
    timer += dt
    fortimer += dt
    ft = pygame.font.SysFont(None, 50)

    timer_text = ft.render(f"Timer: {int(fortimer)}s", True, (255, 255, 255))  # convert ke milidetik
    score_text = ft.render(f"Score: {score}", True, (255, 255, 255))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            print(f"your score is {score}\nyou play this game for {fortimer} second")

        if event.type == pygame.KEYDOWN:
            if active:
                if event.key == getattr(pygame, f"K_{alphabet[random_number]}"):
                    fornote += dt
                    vocnow = vocalist_mouth_open
                    timer = 0
                    is_open = True
                    play_random_sound()
                    active = False
                    score += 1
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                    print(f"your score is {score}\nyou play this game for {fortimer} second")

    if is_open and timer > 0.5:
        vocnow = vocalist_mouth_closed
        is_open = False


    if active == False:  # spawn new letter
        # 🔥 RANDOM DULU
        random_number = randint(0, 25)
        letter = alphabet[random_number]
        # print(f"press {letter}")
        active = True

        angka = random_number

        if angka == 0: current_image = a
        if angka == 1: current_image = b
        if angka == 2: current_image = c
        if angka == 3: current_image = d
        if angka == 4: current_image = e
        if angka == 5: current_image = f
        if angka == 6: current_image = g
        if angka == 7: current_image = h
        if angka == 8: current_image = i
        if angka == 9: current_image = j
        if angka == 10: current_image = k
        if angka == 11: current_image = l
        if angka == 12: current_image = m
        if angka == 13: current_image = n
        if angka == 14: current_image = o
        if angka == 15: current_image = p
        if angka == 16: current_image = q
        if angka == 17: current_image = r
        if angka == 18: current_image = s
        if angka == 19: current_image = t
        if angka == 20: current_image = u
        if angka == 21: current_image = v
        if angka == 22: current_image = w
        if angka == 23: current_image = x
        if angka == 24: current_image = y
        if angka == 25: current_image = z

        xpos = randint(0, 800 - 23)
        ypos = randint(0, 600)
    window.blit(background, (0, 0))
    window.blit(timer_text, (10, 30))
    window.blit(score_text, (10, 60))
    window.blit(vocnow, (330, 300))
    window.blit(current_image, (xpos, ypos))
    pygame.display.flip()

pygame.quit()