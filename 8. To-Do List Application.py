# practice_08_todo_list.py
"""
To-Do List Application
"""

class TodoList:
    def __init__(self):
        self.tasks = []
    
    def add_task(self, task):
        self.tasks.append({"task": task, "completed": False})
        print(f"✅ Task added: {task}")
    
    def view_tasks(self):
        if not self.tasks:
            print("📝 No tasks yet!")
            return
        
        print("\n" + "=" * 50)
        print("📋 MY TO-DO LIST")
        print("=" * 50)
        for i, task in enumerate(self.tasks, 1):
            status = "✓" if task["completed"] else "○"
            print(f"{i}. [{status}] {task['task']}")
    
    def complete_task(self, task_number):
        if 1 <= task_number <= len(self.tasks):
            self.tasks[task_number - 1]["completed"] = True
            print(f"🎉 Task {task_number} completed!")
        else:
            print("❌ Invalid task number!")
    
    def delete_task(self, task_number):
        if 1 <= task_number <= len(self.tasks):
            removed = self.tasks.pop(task_number - 1)
            print(f"🗑️ Deleted: {removed['task']}")
        else:
            print("❌ Invalid task number!")
    
    def run(self):
        while True:
            print("\n" + "=" * 50)
            print("📝 TO-DO LIST MENU")
            print("=" * 50)
            print("1. Add Task")
            print("2. View Tasks")
            print("3. Complete Task")
            print("4. Delete Task")
            print("5. Exit")
            
            choice = input("\nEnter your choice (1-5): ")
            
            if choice == "1":
                task = input("Enter task: ")
                self.add_task(task)
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.view_tasks()
                if self.tasks:
                    num = int(input("Enter task number to complete: "))
                    self.complete_task(num)
            elif choice == "4":
                self.view_tasks()
                if self.tasks:
                    num = int(input("Enter task number to delete: "))
                    self.delete_task(num)
            elif choice == "5":
                print("👋 Goodbye!")
                break
            else:
                print("❌ Invalid choice! Please try again.")

# Run the application
if __name__ == "__main__":
    app = TodoList()
    app.run()