import os 
import json
from colorama import Fore,Style,init
init(autoreset=True)
FILENAME='todo.json'
#Load data
def load_tasks():
    if os.path.exists(FILENAME):
        with open(FILENAME,'r') as f:
            return json.load(f)
    return []
#Save data
def save_tasks(tasks):
    with open(FILENAME,'w') as f:
        json.dump(tasks,f)
#display menu        
def show_menu():
    print("\n TO-DO LIST APP \n 1. Add task \n 2. View Task \n 3. Delete Task \n 4. Exit.")
    
def main():
        tasks=load_tasks()
        while True:
            show_menu()
            choices=input('enter option:  ')
            if choices=='1':
                task=input('enter task ')
                tasks.append(task)
                save_tasks(tasks)
                print(Fore.GREEN+Style.BRIGHT+'Task added')
            elif choices=='2':
                 if not tasks:
                     print(Fore.RED+Style.BRIGHT+'No task yet')
                 else:
                      for i,task in enumerate(tasks,1):
                          print(f'{i}. {task}')
            elif choices=='3':
                   for i,task in enumerate(tasks,1):
                      print(f'{i}. {task}')
                   try:
                          idx=int(input('enter task to be deleted: '))-1
                          if 0<=idx<len(tasks):
                              removed=tasks.pop(idx)
                              save_tasks(task)
                              
                              print(Fore.RED+Style.BRIGHT+f'Removed: {removed} ')
                          else:
                               print(Fore.RED+Style.BRIGHT+'Invalid input!!!')
                   except:
                          print('Pls enter a number ')
            elif choices=='4':
                print(Fore.GREEN+'Thanks for using US')
                break
            else:
                 print(Fore.RED+Style.BRIGHT+'Invalid option Try again!!')            
main()
                          
                          
        