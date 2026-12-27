import pandas as pd
import numpy as np

# 0. read
path = 'datas/2.csv파일/1유형/employee.csv'
df = pd.read_csv(path)

# 1. EDA
print(df.shape)
print(df.head())
print(df.info())
print(df.isnull().sum())

# 2. process
salary_avg = df['Salary'].mean()
print(np.trunc(salary_avg))

df['Salary'] = df['Salary'].fillna(salary_avg)
# df['Age'] = df['Age'].dropna() 주의, df['Age']는 시리즈를 dropna() 처리
df = df.dropna(subset='Age')

condition1 = df['Company'] == 'TCS'
condition2 = df['Salary'] >= 2500

# 3. result


print(df[condition1 & condition2].shape[0])
print(len(df[condition1 & condition2]))

condition3 = df['Gender'] == 1
print(np.trunc(df[condition3]['Salary'].mean()))