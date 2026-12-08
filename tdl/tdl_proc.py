from pathlib import Path
import pandas as pd
import os

class todolist_process():
    def __init__(self):
        self.filepath = Path.cwd()/"tdl.csv"
    
    def getlist(self):
        try:
            data = pd.read_csv(self.filepath)
            return (data.to_string(index=False))
        except Exception as e:
            print(e)
            return f'Something went wrong please try after sometime...'

    def addtask(self, userinput):
        try:
            data = pd.read_csv(self.filepath)
            userinput['TaskId'] = data['TaskId'].max()+1
            df = pd.DataFrame([userinput])
            df.to_csv(self.filepath, mode='a', index=False, header=not os.path.exists(self.filepath))
            return True
        except Exception as e:
            return False
        
    def updatetask(self,task, column, value):
        print(task)
        try:
            data = pd.read_csv(self.filepath)
            # is_task = lambda data : data['TaskId'] == task or data['Title'] == task
            mask = (data['TaskId'].astype(str) == str(task)) | (data['Title'].astype(str) == str(task))
            if mask.any():
                data.loc[mask, column] = value
                data.to_csv(self.filepath, mode='w', index=False, header=True)
                return f'Update task:{task} successfully!'
            else:
                return f'Task: {task} not found'
        except Exception as e:
            print(e)
            return f'Something went wrong please try again...'

    def deletetask(self,task):
        try:
            data = pd.read_csv(self.filepath)
            mask = (data['Title'].astype(str) == str(task))
            if mask.any():
                print(mask)
                data = data[~mask]
                data.to_csv(self.filepath, mode='w', index=False, header=True)
                return f'Task: {task} removed successfully!'
        except Exception as e:
            print(e)
            return f'Something went wrong please try after sometime...'


        

obj = todolist_process()
# print(obj.getlist())
# dic={'TaskId':'','Title':'test', 'Description':'test', 'Priority':'test', 'Status':'test', 'Due_Date': '11/12', 'Notes': 'test'}
# print(obj.addtask(dic))
# obj.updatetask(2,'Title','Business')
# print(obj.deletetask('2'))