from pygame import mixer
import time,sys
mixer.init()
#.init() para poder usar as funcoes dentro da pasta
mixer.music.load('melhormusicadomundo.mp3')
mixer.music.play(-1)
time.sleep(180)
