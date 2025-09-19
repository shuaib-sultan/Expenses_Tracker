import argparse
import datetime
import json
from expenses_analysis import print_month,print_last_week ,days_no_spent
"""
This is app to tracker your expenses by CLI and anlays your expenese by pandas.
"""
today=datetime.datetime.now().date()
def load_file():
  '''function to open json file and rewrite it  if has damage or error.'''
  try:
    with open("expenses.json",'r')as js:
      data=json.load(js)
      return data
  except FileNotFoundError:
    return []
  except json.decoder.JSONDecodeError:
    with open('expenses.json','w')as js:
      json.dump([],js,indent=4)
      return []

def add(desc,amount):
  '''function to add new expense with the amount spent on it.'''
  temp={ 
    "date": today.strftime("%Y-%m-%d"),
    "amount":amount ,
    "description": desc
  }
  data=load_file()
  last_date= data[len(data)-1]['date']
  days_=days_no_spent(datetime.datetime.strptime(last_date,"%Y-%m-%d").date(),today)
  if not days_:
    data.append(temp)
  else:
      for i in days_:
          t={
          "date":i.strftime("%Y-%m-%d"),
          "amount":0 ,
          "description": "No spending"
          }
          data.append(t)
      data.append(temp)
  with open('expenses.json','w')as js:
      json.dump(data,js,indent=4)

def print_(p_type,m_number):
  '''function to print the expenses by month or lastweek.'''
  if p_type=='m':
    print_month(m_number)
  else:
    print_last_week(today)
  

def main():
  '''Main function of the app .'''
  parser = argparse.ArgumentParser(description="Expense Tracker CLI - Track and analyze your expenses.")
  parser.add_argument("Command",
                      help="Choose a command: add OR print",
                      nargs="?",)
  parser.add_argument("Text",
                      help="For 'add': description of expense. For 'print': 'm' (month) or 'w' (week).",
                      nargs="?",)
  parser.add_argument("Number",
                      help="For 'add': amount spent. For 'print m': month number (1-12).",
                      nargs="?",
                      type=int)
  args=parser.parse_args()
  if(args.Command=="add"):
    if args.Text is None or args.Number is None:
      print("Error: 'add' requires description and amount. Example: add coffee 20")
      return
    else:
      add(args.Text,args.Number)
      print("Added successfully.")
  else:
    try:
      if(args.Command=="print" and (args.Text=="w" or( args.Text=="m" and (args.Number>0 and args.Number<13)))):
        print_(args.Text,args.Number)
      else:
        raise Exception('invalid input ')
    except Exception:
      print("Exception: Invalid input. Please try again. Example: print m 5")
    return

main()
