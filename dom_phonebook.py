
import os
from colorama import Fore, Back, Style, init


# Работа со справочником
def work_with_phonebook():
    fields = ['id', 'Фамилия', 'Имя', 'Отчество', 'Телефон', 'Описание']
    name_file = choice_file()
    data_phone = open_file(name_file, fields)

    while True:
        try:
            choice = show_menu()

            if choice == 1:
                clear_screen()
                print_result(data_phone, fields)
                pause_screen()

            elif choice == 2:
                clear_screen()
                find_user(data_phone, fields)
                pause_screen()

            elif choice == 3:
                clear_screen()
                change_user(data_phone, fields)
                pause_screen()

            elif choice == 4:
                clear_screen()
                add_user(data_phone, fields)
                pause_screen()

            elif choice == 5:
                clear_screen()
                delete_user(data_phone, fields)
                pause_screen()

            elif choice == 6:
                clear_screen()
                save_file(name_file, data_phone)
                pause_screen()

            elif choice == 7:
                clear_screen()
                save_file(name_file, data_phone)
                pause_screen()
                break

            elif choice == 8:
                break

        except ValueError:
            print()


# Выбрать файл для открытия
def choice_file():
    file_name = input(Fore.GREEN + 'Введите название или путь к файлу, по умолчанию [data_phone.txt]: | ').strip()
    if not file_name:
        file_name = 'data_phone.txt'
    if os.path.exists(file_name):
        return file_name
    else:
        return "(Fore.RED + Style.BRIGHT + 'ФАЙЛ НЕ НАЙДЕН!' + Style.RESET_ALL)"


# Главное меню
def show_menu():
    clear_screen()
    print(Fore.CYAN + Style.BRIGHT + "       === ГЛАВНОЕ МЕНЮ ===        \n" + Style.RESET_ALL
        + Fore.GREEN + ">> Выберите необходимое действие <<\n" + Style.RESET_ALL
        + "\n"
        + Fore.GREEN + Style.BRIGHT + "[1]" + Style.RESET_ALL + " Отобразить весь справочник\n"
        + Fore.GREEN + Style.BRIGHT + "[2]" + Style.RESET_ALL + " Найти абонента\n"
        + Fore.GREEN + Style.BRIGHT + "[3]" + Style.RESET_ALL + " Изменить данные абонента\n"
        + Fore.GREEN + Style.BRIGHT + "[4]" + Style.RESET_ALL + " Добавить абонента в справочник\n"
        + Fore.GREEN + Style.BRIGHT + "[5]" + Style.RESET_ALL + " Удалить абонента по фамилии\n"
        + Fore.GREEN + Style.BRIGHT + "[6]" + Style.RESET_ALL + " Сохранить справочник в текстовом формате\n"
        + Fore.GREEN + Style.BRIGHT + "[7]" + Style.RESET_ALL + " Выйти с сохранением\n"
        + Fore.GREEN + Style.BRIGHT + "[8]" + Style.RESET_ALL + " Выйти без сохранения\n")
    choice = int(input('==> '))
    return choice


# Вывести справочник
def print_result(data_phone, fields):
    users = [[vol for vol in line.values()] for line in data_phone]
    print('\n' + create_table(users, fields) + '\n')


# Найти пользователя по id, фамилии, имени или номеру
def find_user(data_phone, fields):
    print(Fore.CYAN + Style.BRIGHT + "\t** ПОИСК **\n" + Style.RESET_ALL
          + Fore.GREEN + ' Выберите критерий поиска:\n' + Style.RESET_ALL
          + '\n'
          + Fore.GREEN + Style.BRIGHT + "[1]" + Style.RESET_ALL + ' По id\n'
          + Fore.GREEN + Style.BRIGHT + "[2]" + Style.RESET_ALL + ' Фамилия\n'
          + Fore.GREEN + Style.BRIGHT + "[3]" + Style.RESET_ALL + ' Имя\n'
          + Fore.GREEN + Style.BRIGHT + "[4]" + Style.RESET_ALL + ' Номер телефона\n'
          + Fore.GREEN + Style.BRIGHT + "[0]" + Style.RESET_ALL + ' Вернуться в главное меню\n')
    while True:
        try:
            change = int(input('==> '))
            if change == 1:
                user_id = input('Введите id абонента (нумерация начинает с 1): | ').strip()
                user_data = [[vol for vol in line.values()] for line in data_phone
                             if line.get('id') == user_id]
                break
            elif change == 2:
                user_lastname = input('Введите фамилию: \t| ').strip()
                user_data = [[vol for vol in line.values()] for line in data_phone
                             if line.get('Фамилия') == user_lastname]
                break
            elif change == 3:
                user_name = input('Введите имя: \t| ').strip()
                user_data = [[vol for vol in line.values()] for line in data_phone
                             if line.get('Имя') == user_name]
                break
            elif change == 4:
                user_number = input('Введите номер телефона: \t| ').strip()
                user_data = [[vol for vol in line.values()] for line in data_phone
                             if line.get('Телефон') == user_number]
                break
            elif change == 0:
                return
        except ValueError:
            print(Fore.RED + Style.BRIGHT + 'Ошибка! Введите одно из вышеперечисленных чисел!' + Style.RESET_ALL)
    if len(user_data) == 0:
        print(Fore.RED + Style.BRIGHT + 'Такого пользователя не найдено!' + Style.RESET_ALL)
        return
    else:
        print(Fore.YELLOW + '\n\tНайденный(-ые) абонент(-ы)\n' + Style.RESET_ALL + create_table(user_data, fields) + '\n')
        return


# Изменить данные абонента
def change_user(data_phone, fields):
    print(Fore.CYAN + Style.BRIGHT + "    ** ИЗМЕНЕНИЕ ДАННЫХ АБОНЕНТА **\n\n" + Style.RESET_ALL
          + Fore.YELLOW + 'ДЛЯ ОТМЕНЫ ОСТАВЬТЕ ПОЛЕ [ФАМИЛИЯ] ПУСТЫМ\n' + Style.RESET_ALL)
    user_lastname = input('Введите фамилию \t| ').strip()
    if not user_lastname:
        return
    user_name = input('Введите имя \t\t| ').strip()
    user_patronymic = input('Введите отчество \t| ').strip()
    user_data = [[vol for vol in line.values()] for line in data_phone
                 if line.get('Фамилия') == user_lastname or line.get('Имя') == user_name or line.get('Отчество') == user_patronymic]
    if not user_data:
        print(Fore.RED + Style.BRIGHT + '\nТАКОГО АБОНЕНТА НЕ НАЙДЕНО!' + Style.RESET_ALL)
        return
    else:
        print(Fore.YELLOW + '\n\tНайденный(-ые) абонент(-ы)\n' + Style.RESET_ALL
                          + create_table(user_data, fields) + '\n'
                          + '\n'
                          + 'Введите id нужного абонента: ')
        while True:
            try:
                enter_user_id = int(input())
                break
            except ValueError:
                print(Fore.RED + Style.BRIGHT + 'Ошибка! Введите число!' + Style.RESET_ALL)
        for line in user_data:
            if enter_user_id == int(line[0]):
                print('\nВыберите, что хотите изменить: \n'
                    + Fore.GREEN + Style.BRIGHT + "[1]" + Style.RESET_ALL + ' Номер телефона\n'
                    + Fore.GREEN + Style.BRIGHT + "[2]" + Style.RESET_ALL + ' Описание\n')
                while True:
                    try:
                        change = int(input('==>'))
                        if change == 1:
                            data_phone[enter_user_id - 1]['Телефон'] = input('Новый номер телефона: \t|')
                            break
                        elif change == 2:
                            data_phone[enter_user_id - 1]['Описание'] = input('Новое описание: \t|')
                            break
                    except ValueError:
                        print(Fore.RED + Style.BRIGHT + 'Ошибка! Введите 1 или 2!' + Style.RESET_ALL)
                print(Fore.GREEN + Style.BRIGHT +'\nДанные о пользователе изменены!\n' + Style.RESET_ALL)
            print(Fore.RED + Style.BRIGHT + '\nОшибка! Ты невнимательный!' + Style.RESET_ALL)
        return


# Добавить пользователя
def add_user(data_phone, fields):
    print(Fore.CYAN + Style.BRIGHT + "    ** ДОБАВЛЕНИЕ НОВОГО АБОНЕНТА **\n\n" + Style.RESET_ALL
          + Fore.YELLOW + 'ДЛЯ ОТМЕНЫ ОСТАВЬТЕ ПОЛЕ [ФАМИЛИЯ] ПУСТЫМ\n' + Style.RESET_ALL)
    user_lastname = input('Введите фамилию \t| ').strip()
    if not user_lastname:
        return
    user_patronymic = input('Введите отчество \t| ').strip()
    user_name = input('Введите имя \t\t| ').strip()
    user_number = input('Введите номер телефона \t| ').strip()
    user_description = input('Введите описание \t| ').strip()
    user_id = str(len(data_phone) + 1)
    user = [user_id, user_lastname, user_name, user_patronymic, user_number, user_description]
    user_dict = dict(zip(fields, user))
    data_phone.append(user_dict)
    print(data_phone)
    print(Fore.GREEN + Style.BRIGHT +'НОВЫЙ АБОНЕНТ ДОБАВЛЕН =)\n'+ Style.RESET_ALL)
    return


# Удалить пользователя
def delete_user(data_phone, fields):
    print(Fore.CYAN + Style.BRIGHT + "   ** УДАЛЕНИЕ АБОНЕНТА **\n" + Style.RESET_ALL
          + Fore.GREEN + '      Выберите критерий:\n' + Style.RESET_ALL
          + '\n'
          + Fore.GREEN + Style.BRIGHT + "[1]" + Style.RESET_ALL + ' По id\n'
          + Fore.GREEN + Style.BRIGHT + "[2]" + Style.RESET_ALL + ' Фамилия\n'
          + Fore.GREEN + Style.BRIGHT + "[3]" + Style.RESET_ALL + ' Имя\n'
          + Fore.GREEN + Style.BRIGHT + "[4]" + Style.RESET_ALL + ' Номер телефона\n'
          + Fore.GREEN + Style.BRIGHT + "[0]" + Style.RESET_ALL + ' Вернуться в главное меню\n')
    while True:
        try:
            change = int(input('==> '))
            if change == 1:
                user_id = input('Введите id абонента (нумерация начинается с 1): | ').strip()
                user_data = [[vol for vol in line.values()] for line in data_phone
                             if line.get('id') == user_id]
                break
            elif change == 2:
                user_lastname = input('Введите фамилию: \t| ').strip()
                user_data = [[vol for vol in line.values()] for line in data_phone
                             if line.get('Фамилия') == user_lastname]
                break
            elif change == 3:
                user_name = input('Введите имя: \t| ').strip()
                user_data = [[vol for vol in line.values()] for line in data_phone
                             if line.get('Имя') == user_name]
                break
            elif change == 4:
                user_number = input('Введите номер телефона: \t| ').strip()
                user_data = [[vol for vol in line.values()] for line in data_phone
                             if line.get('Телефон') == user_number]
                break
            elif change == 0:
                return
        except ValueError:
            print(Fore.RED + Style.BRIGHT + 'Ошибка! Введите одно из вышеперечисленных чисел!' + Style.RESET_ALL)
    if not user_data:
        print(Fore.RED + Style.BRIGHT + 'Такого абонента не найдено!' + Style.RESET_ALL)
        return
    else:
        print(Fore.YELLOW + '\n\tНайденный(-ые) абонент(-ы)\n' + Style.RESET_ALL
              + create_table(user_data, fields) + '\n'
              + '\n'
              + 'Введите id нужного абонента: ')
        while True:
            try:
                enter_user_id = int(input())
                break
            except ValueError:
                print(Fore.RED + Style.BRIGHT + 'Ошибка! Введите число!' + Style.RESET_ALL)
        for i, record in enumerate(data_phone):
            if int(record.get('id')) == enter_user_id:
                del data_phone[i]
                print('Данный абонент удален')
            data_phone[i]['id'] = str(i + 1)
    return


# Открыть файл
def open_file(filename, fields):
    data_phone = list()
    with open(filename, 'r', encoding='utf-8') as data:
        for line_num, line in enumerate(data):
            record = dict(zip(fields, line.replace('\n','').split(',')))
            data_phone.append(record)
            data_phone[line_num]['id'] = str(line_num + 1)
        return data_phone


# Сохранить файл
def save_file(filename, data_phone):
    print(Fore.CYAN + Style.BRIGHT + '     ** СОХРАНЕНИЕ ФАЙЛА **\n' + Style.RESET_ALL
          + Fore.GREEN + 'Введите ниже новое название файла\n' + Style.RESET_ALL
          + Fore.YELLOW + '\n[оставьте пустым, чтобы сохранить в открытый файл]\n' + Style.RESET_ALL)
    new_name = input('Name: \t| ').strip()
    if not new_name:
        new_name = filename
    with open(new_name, 'w', encoding='utf-8') as data:
        for line in data_phone:
            res = ''
            for val in line.values():
                res += val + ','
            data.write('{}\n'.format(res[:-1].rstrip()))
        print(Fore.GREEN + '\nФайл успешно сохранен\n' + Style.RESET_ALL)
    return


# Очистить экран в консоле
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


# Пауза в консоле
def pause_screen():
    input('Нажмите Enter для продолжения...')


# Создать таблицу из двумерного списка
def create_table(data, headers=None):
    all_rows = [headers] + data if headers else data
    col_widths = [max(len(str(row[i])) for row in all_rows) for i in range(len(all_rows[0]))]
    # Форматирование с учетом отступов
    row_format = "|" + "|".join([" {:" + str(width) + "} " for width in col_widths]) + "|"
    separator = "+" + "+".join(["-" * (width + 2) for width in col_widths]) + "+"
    # Сборка таблицы
    table = [separator]
    if headers:
        table.append(row_format.format(*headers))
    table.append(separator)
    for row in data:
        table.append(row_format.format(*[str(cell) for cell in row]))
    table.append(separator)
    return "\n".join(table)



init()
work_with_phonebook()