import pandas as pd 

df = pd.read_csv('sample.csv')

def analyze_data(query:str):
    if 'average sales' in query.lower():
        return f"average sales :{df['sales'].mean()}"
    elif 'trend' in query.lower():
        return f"sales trend:{list(df['sales'])}"
    elif 'profit' in query.lower():
        return f"total profit: {df['sales'].sum()}"
    else:
        return 'Basic stats: \n ' + str(df.describe())
    
def get_average_sales():
    return f"Average sales: {df['sales'].mean()}"

def get_sales_trend():
    return f"Sales trend: {list(df['sales'])}"

def get_total_profit():
    return f"Total profit: {df['profit'].sum()}"

def get_summary():
    return str(df.describe())

def read_data():
    info = []
    for i in df.columns:
        info.append(f'Column name is {i} and values are {df[i]}')
    return str(info)
