import time
import random
import threading

from scada_simulator import generate_command
from attack_simulator import generate_attack
from firewall_engine import process_packet
from grid_model import update_grid
from dashboard import add_log, run_dashboard
from grid_network import grids


def process_event(packet):

    result = process_packet(packet)

    if len(result) == 3:

        parsed, status, grid = result

        if "CRITICAL" in status:
            command_state = "BLOCKED BY GRIDSHIELD"
            state = {}

        else:
            command_state = "EXECUTED"
            state = update_grid(grid, parsed["register"], parsed["value"])

    else:

        parsed, status = result
        grid = "UNKNOWN"
        command_state = "BLOCKED BY GRIDSHIELD"
        state = {}

    log = {
        "ip": packet.get("ip", "attacker"),
        "grid": grid,
        "protocol": packet.get("protocol"),
        "device": parsed.get("register"),
        "value": parsed.get("value"),
        "status": status,
        "command_state": command_state,
        "grid_state": state
    }

    print("\n========== GRIDSHIELD EVENT ==========")
    print("IP Address:", log["ip"])
    print("Grid:", log["grid"])
    print("Protocol:", log["protocol"])
    print("Device Register:", log["device"])
    print("Value:", log["value"])
    print("Security Status:", log["status"])
    print("Command State:", log["command_state"])
    print("Updated Grid State:", log["grid_state"])

    add_log(log)


def automatic_mode():

    print("\nStarting Automatic Grid Simulation...\n")

    while True:

        if random.random() < 0.3:
            packet = generate_attack()
        else:
            packet = generate_command()

        process_event(packet)

        time.sleep(2)


def manual_mode():

    print("\nManual Control Mode\n")

    grid_names = list(grids.keys())

    while True:

        print("\nAvailable Grids:")
        for i, g in enumerate(grid_names):
            print(f"{i+1}. {g}")

        src = int(input("Select Source Grid: ")) - 1
        protocol = input("Protocol (MODBUS / IEC61850 / DNP3): ")

        register = int(input("Device Register (1-3): "))
        value = int(input("Sensor Value: "))

        src_ip = grids[grid_names[src]]["ip_range"] + "10"

        packet = {
            "ip": src_ip,
            "protocol": protocol,
            "register": register,
            "value": value
        }

        process_event(packet)


def start_dashboard():

    dashboard_thread = threading.Thread(target=run_dashboard)
    dashboard_thread.daemon = True
    dashboard_thread.start()


def menu():

    print("\n========== GRIDSHIELD CONTROL ==========\n")
    print("1. Automatic Simulation Mode")
    print("2. Manual Control Mode")
    print("3. Exit\n")

    choice = input("Select option: ")

    return choice


def main():

    start_dashboard()

    while True:

        choice = menu()

        if choice == "1":
            automatic_mode()

        elif choice == "2":
            manual_mode()

        elif choice == "3":
            print("Exiting GridShield...")
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()