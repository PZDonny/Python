import matplotlib.pyplot as plot
import random

hours = list(range(1, 9))
# Hourly CPU load data, you can randomly generate one.
cpu_usage = [random.randint(1, 100) for x in hours]

plot.plot(hours, cpu_usage, color='blue', marker='o')
plot.xticks(hours)
plot.title('Hourly CPU Usage Report')
plot.xlabel('Hours')
plot.ylabel('CPU Usage (%)')
plot.show()



