from grid_network import grids

def update_grid(grid_name,register,value):

    grid=grids[grid_name]

    if register==1:
        grid["state"]["voltage"]=value

    elif register==2:
        grid["state"]["frequency"]=value

    elif register==3:
        grid["state"]["breaker"]=value

    return grid["state"]