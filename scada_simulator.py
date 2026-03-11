import random
from protocol_simulator import choose_protocol,protocol_payload

grid_ips=[
"192.168.1.",
"192.168.2.",
"192.168.3.",
"192.168.4.",
"192.168.5.",
"192.168.6.",
"192.168.7.",
"192.168.8.",
"192.168.9."
]

def generate_command():

    protocol=choose_protocol()

    packet={
    "ip":random.choice(grid_ips)+str(random.randint(1,50)),
    "protocol":protocol,
    "command":"write_register",
    "register":random.randint(1,3),
    "value":random.randint(10,1000),
    "payload":protocol_payload(protocol)
    }

    return packet