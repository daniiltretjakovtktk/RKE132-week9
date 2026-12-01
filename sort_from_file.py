

def sort_data_alph(file_path):

    data_from_file = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            data_from_file.append(line.strip())

    data_from_file.sort()

    with open(file_path, "w", encoding="utf-8") as f:
        for element in data_from_file:
            f.write("\n" + element)



    

sort_data_alph(r"data\todo.txt")

