import pygame
import time
from datetime import datetime

pygame.mixer.init()
pygame.mixer.music.load("/home/kayode-david-odunayo/Desktop/PYTHON/10 Alarm_Clock/alarm.mp3")
pygame.mixer.music.play()

time.sleep(10)

now = datetime.now()
print(now.strftime("%H:%M:%S"))