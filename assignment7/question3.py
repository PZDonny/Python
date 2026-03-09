"""
SYSADMIN TASK: Server Management Console 

This script simulates a simple server management console for a system administrator. It allows the admin to:
 1) View the status of all servers,
 2) Update the status of a specific server, and
 3) Add new servers to the system.

It uses a event-driven design, where the user interacts with a menu to trigger different functions. 
"""

# 1. Module-Level Variable (Global Scope)
SERVERS = {
    "Web_Alpha": "Online",
    "DB_Storage": "Offline",
    "Mail_Relay": "Online"
}

def run_command(command):
    action = JUMP_TABLE.get(command)
    if action: action()

def display_menu():
    """
    Function solely responsible for showing the UI.
    This separates the 'View' from the 'Logic'.
    """
    print("\n" + "="*25)
    print(">>> SYSADMIN MENU <<<")
    print("1. View All Servers")
    print("2. Change Server Status")
    print("3. Add New Server")
    print("4. Exit")
    print("="*25)

def show_status():
    print("\n--- CURRENT SERVER STATUS ---")
    for name, status in SERVERS.items():
        print(f"[{name}]: {status}")

def update_server():
    server_name = input("Which server name?: ")
    status = input("Enter new status: ")
    '''This function is designed on purpose to take parameters, so that it can be reused in different contexts
    The named parameter use a default value, and this type of parameter is placed after the required parameters.'''
    msg = f"Task: Setting {server_name} to {status}..."
    print(msg)
    SERVERS[server_name] = status

def add_server():
    name = input("Enter new server name: ")
    state = input("Enter initial state: ")
    SERVERS[name] = state


QUIT = '4'
JUMP_TABLE = {}
JUMP_TABLE['1'] = show_status
JUMP_TABLE['2'] = update_server
JUMP_TABLE['3'] = add_server
JUMP_TABLE['4'] = None

def main():
    # Using 'while True' to keep the program alive
    while True:
        display_menu()
        choice = input("Select an option (1-4): ")
        run_command(choice)
        if choice == QUIT:
            print("Exiting System. Goodbye!")
            break

# Entry point of the script
if __name__ == "__main__":
    main()