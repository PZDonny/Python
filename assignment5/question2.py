"""
Program: Server Activity Summary
Author: Jaylen Neely

In this script, an array is used to read the server names from a file into an array.
The array is then iterated through, and each server name is split by its "-" delimiter, creating another array. 
The delimeter separates the server name from its type (production or development).
"""

def getServerNames(fileName):
    serverNames = []
    with open(fileName, 'r') as f:
        for line in f:
            serverNames.append(line.strip())
    return serverNames

def printServerNames(serverNames):
    print("---SERVER INVENTORY REPORT---")
    for name in serverNames:
        split = name.split('-')
        type = "Production" if split[1].strip() == 'prod' else "Development"
        print(f"Server: {name:<15} | Type: {type}")
    print("------------------------------")
        

def main():
    filename = (input("Enter the filename containing server names: "))
    server_names = getServerNames(filename)
    printServerNames(server_names)


if __name__ == "__main__":
    main()