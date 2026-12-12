with open("data.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())  # strip() убирает лишние пробелы и переносы строк


with open("result.txt", "w", encoding="utf-8") as file:
    file.write("Файл успешно прочитан и обработан!")
    print ("Файл 'result.txt' успешно создан!")