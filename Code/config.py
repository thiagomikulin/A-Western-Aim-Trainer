import pygame
import json
import time

fps = 60
screen_size = (700,700)

colors = {
    "black":(0,0,0),
    "white":(255,255,255),
    "red":(255,0,0)
}

def apply_config(configfile, fps, screen_size):
    configs = {
        "fps":fps,
        "screen_size":[screen_size[0],screen_size[1]]
    }
    with open(configfile) as configfile:
        content = json.dump(configs)
