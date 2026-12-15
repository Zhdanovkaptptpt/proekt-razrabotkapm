## D08 - Простой ИИ-ассистент (без реальной нейросети)


def get_ai_advice(tasks):
    """Анализирует задачи и даёт совет"""
    if not tasks:
        return "У вас нет активных задач. Отлично!"
    count = len(tasks)
    titles = [t.title for t in tasks]
    advice = f"У вас {count} задач в работе.\n\n"
    advice += f"Рекомендую начать с: '{titles[0]}'\n"
    if count > 2:
        advice += "Не пытайтесь делать всё сразу. Сначала завершите первую.\n"
        advice += f"Остальные: {', '.join(titles[1:])}\n"
    advice += "\nУдачи!"
    return advice