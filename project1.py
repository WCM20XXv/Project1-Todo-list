
# [Warren Caldwell]
# [V00716811]

import json


def add_task(todo_list, categories, due_date, priority, description, category):
    if category in categories:
        task = [due_date, priority, description, category, False]
        todo_list.append(task)
        print(f"added task: {description}")
    else:
        print(f"error category {category} doesn't exist. Task not added.")


def remove_task(index, todo_list):
    try:
        removed_task = todo_list.pop(index)
        print(f"Removed task: {removed_task}")
    except IndexError:
        print(f"error: Task at index {index} does not exist.")


def add_category(categories, category):
    if category.lower() in [cat.lower() for cat in categories]:
        print(f"error: Category {category} already exists.")
    else:
        categories.append(category)
        print(f"Category {category} added.")


def remove_category(categories, category):
    category_lower = category.lower()
    lowercase_categories = [cat.lower() for cat in categories]
    
    if category_lower in lowercase_categories:
        remove_index = lowercase_categories.index(category_lower)
        removed_item = categories.pop(remove_index)
        print(f"category {removed_item} removed.")
    else:
        print(f"error: category {category} doesn't exist.")




def mark_task(index, todo_list):
    try:
        task = todo_list[index]
        if task[4] == True:
            print(f"marked task as complete: {task[2]}")
        else:
            task[4] = True
            print(f"marked task as complete: {task[2]}")
    except IndexError:
        print(f"error: Task at index {index} does not exist.")



def find_by_category(category, todo_list):
    found_items = []
    for task in todo_list:
        if task[3].lower() == category.lower():
            found_items.append(task)
    if not found_items:
        print(f"info: No tasks found for category {category}")
    else:
        print(f"Found {len(found_items)} tasks in {category}")
    return found_items

def find_and_mark_task(description, todo_list):
    for task in todo_list:
        if task[2].lower() == description.lower():
            if task[4] == True:
                print(f"info: Task {task[2]} is already complete.")
            else:
                task[4] = True
                print(f"marked task as complete")
            return
    print(f"error: Task with description {description} not found.")

def update_due_date(due_date, description, todo_list):
    for task in todo_list:
        if task[2].lower() == description.lower():
            if task[4] == True:
                print(f"error: Cannot update due date. Task {task[2]} is already completed.")
            else:
                task[0] = due_date
                print(f"Updated due date for {task[2]} to {due_date}")
            return
    print(f"error: Task with description {description} not found.")
            


def save_to_file(filename, todo_list):
    try:
        incomplete_tasks = [task for task in todo_list if not task[4]]
        with open(filename, 'w') as file:
            json.dump(incomplete_tasks, file)
        print(f"Saved {len(incomplete_tasks)} incomplete tasks to {filename}")
    except Exception as e:
        print(f"error: could not save to {filename}. Reason: {e}")


def load_from_file(filename, todo_list):
    try:
        with open(filename, 'r') as file:
            loaded_tasks = json.load(file)
        todo_list.clear()
        todo_list.extend(loaded_tasks)
        print(f"Loaded {len(todo_list)} tasks from {filename}")
    except FileNotFoundError:
        print(f"error: File {filename} not found.")
    except json.JSONDecodeError:
        print(f"error: File {filename} is not valid JSON.")
    except Exception as e:
        print(f"error: could not load from {filename}. Reason: {e}")


def print_to_do(todo_list):
    print("To Do List:")
    for i in range(len(todo_list)):
        print(f'[{i}]: {todo_list[i]}')


def print_completed(todo_list):
    print("Completed Tasks:")
    for i in range(len(todo_list)):
        if todo_list[i][-1]:
            print(f'[{i}]: {todo_list[i]}')


def print_not_completed(todo_list):
    print("Not Completed Tasks:")
    for i in range(len(todo_list)):
        if not todo_list[i][-1]:
            print(f'[{i}]: {todo_list[i]}')


def main():
    to_do = []
    categories = []
    filename = 'data.txt'
    add_category(categories, 'work')
    add_category(categories, 'home')
    add_task(to_do, categories, '2024-05-05', 'high', 'Finish project 1', 'work')
    add_task(to_do, categories, '2024-06-02', 'low', 'Buy groceries', 'home')
    add_task(to_do, categories, '2024-07-03', 'medium', 'Call mom', 'home')
    add_task(to_do, categories, '2024-05-05', 'high', 'Finish project 2', 'work')
    
    find_and_mark_task('Finish project 2', to_do)
    update_due_date('2024-05-01', 'Finish project 1', to_do)
    update_due_date('2024-05-01', 'Finish project 2', to_do)
    print_to_do(to_do)
    save_to_file(filename, to_do)
    load_from_file(filename, to_do)
    print_to_do(to_do)

if __name__ == '__main__':
    main()
