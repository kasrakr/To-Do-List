import csv
import os

def write_file(name , descriptions , priority , status) :
    a = open("ToDoList.csv" , mode="a" , newline="")
    cdata = csv.writer(a , delimiter=",")
    cdata.writerow([name , descriptions , priority , status])

def load_file() : 
    a = open("ToDoList.csv" , mode="r")
    cdata = csv.reader(a)
    return list(cdata)
    
def save(tasks) :
    a = open("ToDoList.csv" , mode="w" , newline= "")
    cdata =csv.writer(a)
    cdata.writerows(tasks)

class task() :
    def __init__(self, name , descrptions , priority , status) :
        self.name = name
        self.descriptions = descrptions
        self.priority = priority
        self.status = status

class To_Do_List():
    def __init__(self):
            pass
    
    def addtask(self) :
        name = input("Please Enter your task name: ")
        descriptions = input("Enter your task's descriptions: ")
        a = int(input("Please enter priority of your task :\n1.High\t2.Mid\t3.Low\nChoice: ")) 
        
        priority = {1: "High", 2: "Mid", 3: "Low"}.get(a)

        if priority is None :
            print("\n!!!please enter appropriate number!!!!\n")
            return
        
        status = "Undone"
        
        t = task(name ,descriptions , priority , status)
        
        write_file(t.name , t.descriptions , t.priority , t.status)
        os.system('cls')
        print("task successfully saved!")
    
    def showtask(self) :
        data = load_file()
        print("Your tasks: \n---------------------^--------------------")
        for i, t in enumerate(data):
            print(f"{i}. {t[0]} | {t[1]} | {t[2]} | {t[3]}")
    
    def changestatus(self) :
        self.showtask()
        data = load_file()
        
        choice = int(input("Enter the task's number you want to change it's status (99 for Exit): "))
        if not choice:
            print("\n!!!please enter appropriate number!!!!\n")
            return
        if choice == 99 :
            return
        
        elif 0 < choice < len(data) :
            data[choice][3] = "Done!"
            save(data)
            os.system('cls')
            print("Successfully Saved!")
        else:
            print("\n!!!please enter appropriate number!!!!\n")
            return

    def removetask(self) : 
        self.showtask()
        data = load_file()
        
        choice = int(input("Please Enter task's number you want to remove (99 for exit): "))
        
        if not choice:
            print("\n!!!please enter appropriate number!!!!\n")
            return
        if choice == 99 :
            return

        if 0 < choice < len(data) :
            data.pop(choice)
            save(data)
            os.system('cls')
            print("Successfully Removed!")
        else :
            print("please enter appropriate number: ")
            return

a = To_Do_List() 

while True :
    print("Welcome To Kasra's ToDoList Management!\nPlease Choose What You Want: ")
    
    choice = int(input("1.Add Task\n2.Show Task\n3.Remove Task\n4.Change Status\n5.Exit\nChoice: "))
    
    if not choice:
        print("\n!!!please enter appropriate number!!!!\n")
        continue

    if choice == 1 :
        a.addtask()
    elif choice == 2 :
        a.showtask()
    elif choice == 3 :
        a.removetask()
    elif choice == 4 :
        a.changestatus()
    elif choice == 5 :
        break
    else :
        print("\n!!!please enter appropriate number!!!!\n")
        