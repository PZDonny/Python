import os

input_file_name = input('Enter input file name: ')
if not os.path.exists(f'./{input_file_name}'):
    print('File does not exist. Exiting.')
    exit()

output_file_name = input('Enter output file name: ')
usage_limit = ''

while not usage_limit.isdigit():
    usage_limit = input('Enter usage limit (MB): ')
    if usage_limit.isdigit():
        usage_limit = int(usage_limit)
        break
    else:
        print('Invalid input. Please enter a valid integer for usage limit.')

input_file = open(input_file_name, 'r')
output_file = open(output_file_name, 'w')

total_usage = 0
output_file.write('-----SYSTEM REPORT QUOTA-----\n')
for line in input_file:
    line = line.strip()
    if len(line) > 0:
        split = line.split(':')
        user = split[0]
        usage = int(split[1])
        total_usage += usage
        output_file.write(f'User: {user:<10} | Usage: {usage:>4}MB | Status: {"OVER LIMIT" if (usage > usage_limit) else "OK"}\n')

output_file.write('-'*29 + '\n')
output_file.write(f'TOTAL SERVER USAGE: {total_usage}MB')

input_file.close()
output_file.close()

print(f'Report successfully generated in "{output_file_name}"')
