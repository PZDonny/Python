import pandas as pd
import matplotlib.pyplot as plt

frame = pd.read_csv('server_log.csv')

cols = ['Login_API', 'Database_Query', 'File_Upload', 'Auth_Service']
means = []
for col in cols:
    frame[col].fillna(frame[col].mean(), inplace=True)
    means.append(frame[col].mean())

plt.figure(figsize=(8, 8))
plt.pie(
    means, 
    labels=cols, 
    autopct='%1.1f%%',
)

plt.title('Server Response Time Distribution')
plt.show()

