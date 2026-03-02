"""
Program: Log Storage Calculator
Author: Jaylen Neely

This program calculates the storage required for log messages based on user input.
"""

import math

CONVERSION_FACTOR = 1024

log_message = input("Enter the log message: ")
num_messages = int(input("Enter the number of log messages: "))

message_length = len(log_message)

total_bytes = message_length * num_messages
total_kb = total_bytes / CONVERSION_FACTOR

print("=" * 3 + " LOG STORAGE CALCULATOR " + "=" * 3)
print()
print("Log message: " + log_message)
print("Message length: " + str(message_length) + " characters")
print()
print("Storage for " + str(num_messages) + " messages:")
print("Exact kilobytes: " + str(total_kb))
print("Rounded UP (ceil): " + str(math.ceil(total_kb)) + " KB")
print("Rounded DOWN (floor): " + str(math.floor(total_kb)) + " KB")