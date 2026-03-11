import random

protocols=["MODBUS","IEC61850","DNP3"]

def choose_protocol():
    return random.choice(protocols)

def protocol_payload(protocol):

    if protocol=="MODBUS":
        return {"function_code":random.randint(1,6)}

    elif protocol=="IEC61850":
        return {"mms_command":random.choice(["operate","select"])}

    elif protocol=="DNP3":
        return {"control_code":random.randint(1,5)}