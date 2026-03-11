from parser import parse_packet
from rule_engine import check_rules
from grid_router import resolve_grid
from protocol_validator import validate_protocol
from grid_network import grids

def process_packet(packet):

    grid_name=resolve_grid(packet.get("ip",""))

    if grid_name is None:
        return packet,"CRITICAL: UNKNOWN GRID"

    grid=grids[grid_name]

    protocol_ok,msg=validate_protocol(packet,grid["protocol"])

    if not protocol_ok:
        return packet,msg

    parsed=parse_packet(packet)

    result=check_rules(parsed)

    return parsed,result,grid_name