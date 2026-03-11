def validate_protocol(packet,grid_protocol):

    if packet["protocol"]!=grid_protocol:
        return False,"CRITICAL: PROTOCOL MISMATCH"

    return True,"PROTOCOL VALID"