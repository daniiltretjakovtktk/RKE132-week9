from pathlib import Path
def read_from_file(file_path):
    lines = []
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            text = line.strip()
            lines.append(text)
    return lines

data_from_file = read_from_file("data\todo.txt")

for item in data_from_file:
    print(item)
