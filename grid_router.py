from grid_network import grids

def resolve_grid(ip):

    for grid_name,grid in grids.items():

        if ip.startswith(grid["ip_range"]):
            return grid_name

    return None