def parse_packet(packet):

    parsed={
    "source_ip":packet.get("ip","unknown"),
    "protocol":packet.get("protocol"),
    "register":packet.get("register"),
    "value":packet.get("value"),
    "payload":packet.get("payload")
    }

    return parsed