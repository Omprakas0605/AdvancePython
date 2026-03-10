class Marketplace:

    freelancers = []
    clients = []
    projects = {}

    def register_freelancer(self):
        name = input("Enter freelancer name: ")
        Marketplace.freelancers.append(name)
        print("Freelancer registered")

    def register_client(self):
        name = input("Enter client name: ")
        Marketplace.clients.append(name)
        print("Client registered")

    def assign_project(self):
        client = input("Enter client name: ")
        freelancer = input("Enter freelancer name: ")
        project = input("Enter project name: ")

        if freelancer in Marketplace.freelancers and client in Marketplace.clients:
            Marketplace.projects[project] = freelancer
            print("Project assigned to", freelancer)
        else:
            print("Client or Freelancer not found")

    def process_payment(self):
        project = input("Enter project name: ")
        if project in Marketplace.projects:
            freelancer = Marketplace.projects[project]
            amount = input("Enter payment amount: ")
            print("Payment of", amount, "processed to", freelancer)
        else:
            print("Project not found")


m = Marketplace()

while True:
    print("\n1.Register Freelancer")
    print("2.Register Client")
    print("3.Assign Project")
    print("4.Process Payment")
    print("5.Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        m.register_freelancer()
    elif choice == "2":
        m.register_client()
    elif choice == "3":
        m.assign_project()
    elif choice == "4":
        m.process_payment()
    elif choice == "5":
        break
    else:
        print("Invalid choice")