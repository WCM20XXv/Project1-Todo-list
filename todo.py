todo_list = []
def add_task(task, to_do):
    todo_list.append(task)
    print(f"Added task: '{task}'")


def remove_task(index, to_do):
    try:
        removed_task = todo_list.pop(index)
        print(f"Removed task: '{removed_task}'")
    except IndexError:
        print(f"error: Task at index {index} does not exist.")


def print_to_do(to_do):
    print("To Do List:")
    for i in range(len(to_do)):
        print(f'[{i}]: {to_do[i]}')
        
def main():
    to_do = []
    add_task("Buy groceries", to_do)
    add_task("Do laundry", to_do)
    add_task("Clean bathroom", to_do)
    add_task("Wash dishes", to_do)
    print_to_do(to_do)
    remove_task(2, to_do)
    print_to_do(to_do)
    remove_task(0, to_do)
    print_to_do(to_do)
    print('i am testing my module')
    print(todo_list)

if __name__ == '__main__':    
    main()