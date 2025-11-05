import csv

# c1 = []
# c2 = []
# with open('Fig4.txt', 'r') as f:
#     reader = csv.reader(f, delimiter=' ')
#     for row in reader:
#         c1.append(row[0])
#         c2.append(row[1])

# for item in c1:
#     print(item)

# for item2 in c2:
#     print(item2)

import pandas as pd
  
df = pd.read_csv('Fig4.txt', delimiter='    ')
#print(df)
saved_col = df.first_num
print(saved_col.to_string)
saved_col2 = df.second_num
#print(saved_col2)