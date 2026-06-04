import sqlite3


def setup_database():
    connection = sqlite3.connect('tasks.db')
    cursor = connection.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_name TEXT NOT NULL,
        completed INTEGER NOT NULL
    )
    ''')

    connection.commit()
    connection.close()


def add_task():

    task_name = input('Enter a task: ')

    if task_name.strip() == '':
        print('Task cannot be empty')
    else:
        connection = sqlite3.connect('tasks.db')
        cursor = connection.cursor()

        cursor.execute('''
        INSERT INTO tasks (task_name, completed)
        VALUES(?, 0)
        ''', (task_name,))

        connection.commit()
        connection.close()

        print('Task added.')


def view_tasks():
    connection = sqlite3.connect('tasks.db')
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM tasks')

    rows = cursor.fetchall()

    if len(rows) == 0:
        print('There are no tasks.')
    else:
        for row in rows:
            status = "✅" if row[2] == 1 else "❌"
            print(f'{status} {row[0]}. {row[1]}')

    connection.close()


def delete_task():
    try:
        task_id = int(input('Number of the task to delete: '))
    except:
        print('Please enter a valid number.')
        return

    connection = sqlite3.connect('tasks.db')
    cursor = connection.cursor()

    cursor.execute('''
    DELETE FROM tasks
    WHERE id = ?
    ''', (task_id,))

    connection.commit()

    if cursor.rowcount == 0:
        print('No task found.')
    else:
        print('Task removed.')

    connection.close()


def mark_complete():
    try:
        task_id = int(input('Number of the task to complete: '))
    except:
        print('Please enter a valid number.')
        return

    connection = sqlite3.connect('tasks.db')
    cursor = connection.cursor()

    cursor.execute(
        'SELECT task_name, completed FROM tasks WHERE id = ?', (task_id,))

    result = cursor.fetchone()

    if result is None:
        print('No task found.')

    elif result[1] == 1:
        print('Task is already completed.')

    else:
        cursor.execute('''
        UPDATE tasks
        SET completed = 1
        WHERE id = ?
        ''', (task_id,))

        connection.commit()

        print(f'The task "{result[0]}" has been marked complete.')

    connection.close()


setup_database()

while True:
    print('\n--- TASK MANAGER ---')
    print('1. Add Task')
    print('2. View Tasks')
    print('3. Delete Task')
    print('4. Mark Task Complete')
    print('5. Exit')

    choice = input('Choose an option: ')

    if choice == '1':
        add_task()

    elif choice == '2':
        view_tasks()

    elif choice == '3':
        delete_task()

    elif choice == '4':
        mark_complete()

    elif choice == '5':
        break

    else:
        print('Invalid option.')
