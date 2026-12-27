# Simple ToDo List
from sys import argv, exit
import json

args = argv

TODO_VERSION = "0.1.0"

if len(args) < 2:
    print("not enough args")
    exit()

match args[1].lower():
    case _:
        print("Unrecognized command\nUsage: main.py [COMMAND] [optional, second arg]")
        exit()
