import random

def generate_attack():

    attacks=[
    {"ip":"10.10.10.10","protocol":"MODBUS","register":1,"value":900},
    {"ip":"192.168.3.45","protocol":"MODBUS","register":2,"value":70},
    {"ip":"192.168.5.20","protocol":"IEC61850","register":3,"value":2}
    ]

    return random.choice(attacks)