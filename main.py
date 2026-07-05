while True:
    print("\n--- Калькулятор ---")
    print("Доступные операции: +, -, *, /,  или 'выход' для завершения")
    
    operation = input("Введите операцию: ").strip().lower()
    
    if operation == 'выход':
        print("Программа завершена. До свидания!")
        break
        
    if operation not in ['+', '-', '*', '/']:
        print("Ошибка: Неверная операция!")
        continue
        
    try:
        num1 = float(input("Введите первое число: "))
        num2 = float(input("Введите второе число: "))
    except ValueError:
        print("Ошибка: Вводить можно только числа!")
        continue

    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        if num2 == 0:
            print("Ошибка: Деление на ноль невозможно!")
            continue
        result = num1 / num2

    print(f"Результат: {result}")
8
