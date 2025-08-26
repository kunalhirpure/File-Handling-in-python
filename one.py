def insert_data(file_path, data):
    with open(file_path, 'a') as file:  # Append mode
        file.write(data + '\n')
    print("Data inserted successfully!")

# Example Usage
insert_data('data.txt', 'John, 25, Developer')
insert_data('data.txt', 'Alice, 30, Designer')


#'./folder_name/data.txt'