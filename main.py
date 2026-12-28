# Simple ToDo List
from sys import argv, exit
import json

TODO_VERSION = "0.1.0"
args = argv

if len(args) < 2:
    print("No arguments specified\nUsage: main.py [COMMAND] [optional, second arg]")
    exit()

match args[1].lower():
    case "add":
        if len(args) < 3:
            print("Not enough arguments specified\nUsage: main.py add [task, in quotations]")
            exit()
        
    
    case _:
        print("Unrecognized command\nUsage: main.py [COMMAND] [optional, second arg]")
        exit()
