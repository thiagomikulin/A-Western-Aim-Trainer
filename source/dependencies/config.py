import pygame
import json
import time
import datetime
from random import randint

fps = 60
screen_size = (700,700)

colors = {
    "black":(0,0,0),
    "white":(255,255,255),
    "red":(255,0,0),
    "orange":(252,186,3),
    "dark_orange":(196,152,31),
    "gray":(211,211,211)
}

def apply_config(configfile, fps, screen_size):
    configs = {
        "fps":fps,
        "screen_size":[screen_size[0],screen_size[1]]
    }
    with open(configfile) as configfile:
        content = json.dump(configs)

def load_json(filename):
    with open(filename) as file:
        return json.load(file)