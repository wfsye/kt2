def create_phone_number(lst: list) -> str:
    """Решение для Задачи 1"""
    return f"({lst[0]}{lst[1]}{lst[2]}) {lst[3]}{lst[4]}{lst[5]}-{lst[6]}{lst[7]}{lst[8]}{lst[9]}"


def duplicate_encode(text: str) -> str:
    """Решение для Задачи 2"""
    text_lower = text.lower()
    result = []
    
    for char in text_lower:
        if text_lower.count(char) > 1:
            result.append(')')
        else:
            result.append('(')
    
    return ''.join(result)


def is_valid_walk(walk: list) -> bool:
    """Решение для Задачи 3"""
    # Проверяем длину прогулки
    if len(walk) != 10:
        return False
    
    # Считаем количество шагов в каждом направлении
    x = 0  # горизонталь (e = +1, w = -1)
    y = 0  # вертикаль (n = +1, s = -1)
    
    for direction in walk:
        if direction == 'n':
            y += 1
        elif direction == 's':
            y -= 1
        elif direction == 'e':
            x += 1
        elif direction == 'w':
            x -= 1
    
    # Возвращаемся ли в исходную точку?
    return x == 0 and y == 0


def move_zeros(lst: list) -> list:
    """Решение для Задачи 4"""
    result = []
    zero_count = 0
    
    for num in lst:
        if num == 0:
            zero_count += 1
        else:
            result.append(num)
    
    # Добавляем нули в конец
    result.extend([0] * zero_count)
    
    return result


def find_uniq(lst: list):
    """Решение для Задачи 5"""
    # Сравниваем первые три элемента, чтобы определить уникальное число
    if lst[0] != lst[1]:
        # Если первые два разные, проверяем третий
        if lst[0] == lst[2]:
            return lst[1]
        else:
            return lst[0]
    else:
        # Первые два одинаковые, ищем отличающийся элемент
        for num in lst:
            if num != lst[0]:
                return num