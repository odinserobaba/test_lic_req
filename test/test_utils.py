import csv

# Обратные соответствия для license_type
license_type_mapping = {
    1: 'Тип заявления',
    2: 'Вид деятельности',
    3: 'Информация для подачи заявления',
    4: 'Данные организации',
    5: 'Срок действия продляемой лицензии',
    6: 'Сведения о лицензии',
    7: 'Срок, на который запрашивается продление лицензии',
    8: 'Сведения о месте осуществления деятельности',
    9: 'Сведения о лаборатории',
    10: 'Сведения о лицензии на производство лекарственных средств',
    11: 'Сведения о виноградниках',
    12: 'Сведения о месте осуществления деятельности',
    13: 'Сведения о транспортном средстве',
    14: 'Срок лицензии',
    15: 'Сведения о бенефициарных владельцах',
    16: 'Сведения о лицах, входящих в одну группу с заявителем',
    17: 'Сведения об аффилированных лицах',
    18: 'Сведения о лицах, имеющих преобладающие участие в уставном капитале',
    19: 'Подтверждающие документы',
    20: 'Сведения об уплате госпошлины',
    21: 'Предпросмотр заявления',
    22: 'Документы на подписание'
}

# Обратные соответствия для request_type
request_type_mapping = {
    7: 'Заявление о выдаче лицензии',
    6: 'Заявление о получении временного разрешения',
    5: 'Заявление о возобновлении',
    4: 'Заявление о досрочном прекращении действия лицензии',
    3: 'Заявление о переоформлении',
    2: 'Заявление о продлении',
    1: 'Неопределено'
}


# Чтение входного файла и запись в выходной файл
with open('/home/nuanred/PycharmProjects/test_pr/test/test_results/results_summary.csv', mode='r', encoding='utf-8') as infile, \
     open('/home/nuanred/PycharmProjects/test_pr/test/test_results/output.csv', mode='w', encoding='utf-8', newline='') as outfile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    for row in reader:
        # Замена значений в license_type
        license_type_value = row['license_type']
        if license_type_value.isdigit():
            row['license_type'] = license_type_mapping.get(int(license_type_value), license_type_value)

        # Замена значений в request_type
        request_type_value = row['request_type']
        if request_type_value.isdigit():
            row['request_type'] = request_type_mapping.get(int(request_type_value), request_type_value)

        writer.writerow(row)

print("Преобразование завершено. Результат сохранен в output.csv")