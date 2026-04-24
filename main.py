from tasks import Task
from storage import load_tasks, save_tasks

def show_menu():
    print("\n=== SMART ASSISTANT ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Exit")

def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Task name: ")
            tasks.append(Task(title))
            save_tasks(tasks)
            print("Task added.")

        elif choice == "2":
            print("\nYour Tasks:")
            for i, task in enumerate(tasks):
                status = "✔" if task.completed else "✘"
                print(f"{i+1}. {task.title} [{status}]")

        elif choice == "3":
            num = int(input("Task number to complete: ")) - 1
            if 0 <= num < len(tasks):
                tasks[num].completed = True
                save_tasks(tasks)
                print("Task completed.")
            else:
                print("Invalid task number.")

        elif choice == "4":
            print("Goodbye.")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
