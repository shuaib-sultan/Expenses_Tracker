import pandas as pd
import json
from datetime import timedelta
'''
Code of analys user expenses .
'''
def days_no_spent(lastdate,today):
    return pd.date_range(lastdate + timedelta(days=1) , today - timedelta(days=1)).to_list()

def json_to_df():
  with open("expenses.json","r+")as js:
    df=pd.json_normalize(json.load(js))
  df["date"]=pd.to_datetime(df['date'])
  return df

# To print the amount in each day in the month with number id_m.
def print_month(id_m):
  df=json_to_df()
  month=df.groupby(df['date'].where(df['date'].dt.month==id_m)).agg(day_amount=('amount','sum'))
  
  if month.empty:
    print("There no data about this month .")
    return
  else:
    print(f"This your expenses in evry day in the month {id_m}Th.")
    print(month)
    print('='*22)
  print('The thing you spent the most on during the month is...',end="  ")
  y=df[df["date"].dt.month==id_m].groupby("description").agg(how_much_in_month=("description","count")).sort_values('how_much_in_month')
  max=y.tail(2) if y.size>1 else y.tail(1)
  if max.size >1 :
    if max.iloc[1].name =="No spending" :
      print(f'[{max.iloc[0].name}]')
    else:
      print(f'[{max.iloc[1].name}]')
  else:
      if max.iloc[0].name== "No spending":
        print("you didn't spend any money this month.")
      else :
        print(f'[{max.iloc[0].name}]')
  month2=df.groupby(df['date'].dt.month).agg(amount_=('amount','sum')).reset_index()
  month2=month2.rename(columns={'date':'month'})
  print('='*22)
  print('The totall amount you spent in evry month...\n')
  print(month2)
  print('======================')

def print_last_week(today):
  begin_the_week= today-timedelta(days=7)
  end_the_week= today-timedelta(days=1)
  df=json_to_df()
  rows_start = df[df["date"] == begin_the_week]
  rows_end = df[df["date"] == end_the_week]
  if rows_start.empty or rows_end.empty:
    print("Error: Data for last week is incomplete.")
    return
  start_idx = int(rows_start.index[0])
  end_idx = int(rows_end.index[0])
  df=df.iloc[start_idx:end_idx+1]
  print(f"This your expenses in evry day in the last week.")
  print(df)
  print('======================')
  print('The thing you spent the most on during the week is...',end="  ")
  y=df.groupby("description").agg(how_much_in_week=("description","count")).sort_values('how_much_in_week')
  max=y.tail(2) if y.size>1 else y.tail(1)
  if max.size >1 :
    if max.iloc[1].name== "No spending" :
      print(f'[{max.iloc[0].name}]')
    else:
      print(f'[{max.iloc[1].name}]')
  else :
    if max.iloc[0].name== "No spending":
      print("you didn't spend any money this week.")
    else :
      print(f'[{max.iloc[0].name}]')