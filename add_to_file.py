def add_task_to_file(file_path):
    new_task = "Celebrate small wins with cookies"

    with open(file_path, "a", encoding="utf-8") as file:
        file.write("\n" + new_task)