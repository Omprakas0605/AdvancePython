class ToDoManager:
    tasks = []
    def add_task(self):
        title = input("Enter Task Title: ")
        deadline = input("Enter Deadline (DD-MM-YYYY): ")
        priority = input("Enter Priority (High/Medium/Low): ")
        project = input("Enter Project/Tag: ")
        task = {
            "title": title,
            "deadline": deadline,
            "priority": priority,
            "project": project
        }
        self.tasks.append(task)
        print("Task Added Successfully!\n")

    def show_tasks(self):
        if len(self.tasks) == 0:
            print("No Tasks Available\n")
        else:
            print("\nAll Tasks:")
            for i in range(len(self.tasks)):
                t = self.tasks[i]
                print(i+1, ".", t["title"], 
                      "| Deadline:", t["deadline"], 
                      "| Priority:", t["priority"], 
                      "| Project:", t["project"])
            print()
    def filter_by_project(self):
        name = input("Enter Project/Tag to Filter: ")
        found = False
        for t in self.tasks:
            if t["project"] == name:
                print(t["title"], 
                      "| Deadline:", t["deadline"], 
                      "| Priority:", t["priority"])
                found = True
        if found == False:
            print("No Tasks Found for this Project\n")
        print()
obj = ToDoManager()
while True:
    print("1. Add Task")
    print("2. Show All Tasks")
    print("3. Filter by Project")
    print("4. Exit")
    choice = input("Enter Choice: ")
    if choice == "1":
        obj.add_task()
    elif choice == "2":
        obj.show_tasks()
    elif choice == "3":
        obj.filter_by_project()
    elif choice == "4":
        print("Thank You!")
        break
    else:
        print("Invalid Choice\n")