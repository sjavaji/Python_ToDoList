from tdl_proc import todolist_process

class todolist():
    def __init__(self):
        self.obj = todolist_process()

    def showlist(self):
        while True:
            print('''
            1. View Task List
            2. Add New Task
            3. Modify Task
            4. Delete Task
            5. Exit''')
            choice = input("Enter your choice: ")
            if choice == "1":
                try:
                    print(self.obj.getlist()) 
                except Exception as e:
                    print(e)
            elif choice == "2":
                title = input("Enter title of the task: ").lower()
                desc = input("Enter description of the task: ").lower()
                priority = input("Enter priority of the task: ").lower()
                status = input("Enter the status of the task: ").lower()
                duedate = input("Enter the due date of the task if any: ")
                note = input("Enter a note: ").lower()
                userinput = {'TaskId':'','Title':title, 'Description':desc, 'Priority':priority, 'Status':status, 'Duedate': duedate, 'Notes': note}
                try:
                    data = self.obj.addtask(userinput)
                    if data:
                        print('Added the task successfully!')
                    else:
                        print('Something went wrong please try after sometime..')
                except Exception as e:
                    print(e)

            elif choice == "3":
                task = input("Enter taskId/title of the task: ")
                column = input("Please provide the column name you want to update: ").title()
                print(column)
                value = input("Please provide the column value you want to update: ").lower()
                print(value)
                data = self.obj.updatetask(task, column, value)
                print(data)
            elif choice == "4":
                task = input("Please enter title: ")
                data = self.obj.deletetask(task)
                print(data)
            elif choice == "5":
                break

obj = todolist()
obj.showlist()

