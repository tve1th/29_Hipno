def eval_expression(a, b, action): # Вычисления
    if action == '+':
        return a + b
    elif action == '-':
        return a - b
    elif action == '*':
        return a * b
    elif action == '/':
        if b != 0:
            return a / b
        else:
            return "Ошибка: деление на ноль"
    else:
<<<<<<< HEAD
        return "Ошибка: неизвестное действие"
=======
        return "Ошибка: неизвестное действие"
>>>>>>> a91e31e (Implement calculator modules)
