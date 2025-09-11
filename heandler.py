import json

def handle(data):
    # На вход всегда приходит строка → парсим
    try:
        data = json.loads(data)
    except Exception:
        return json.dumps({"text": "Ошибка: данные не в формате JSON"}, ensure_ascii=False)

    # Считаем количество "А" по каждому пункту
    new_dict = {}
    for i, value in data.items():
        try:
            key = int(i)  # ключи в data → строки, а словари group/list_height используют int
            new_dict[key] = value.count("А")
        except Exception:
            continue

    if not new_dict:
        return json.dumps({"text": "Ошибка: нет данных для анализа"}, ensure_ascii=False)

    # Результаты
    res = result(new_dict)
    strong_text = strong(new_dict)
    weak_text = weak(new_dict)
    height_text = height(new_dict)

    # Формируем текст
    text = f"""
👉 Результаты:
{res}
👉 Рекомендации:
{strong_text}

{weak_text}

{height_text}
    """.strip()

    return json.dumps({"text": text}, ensure_ascii=False)


def result(new_dict: dict):
    text = ""
    for i, count in new_dict.items():
        if count == 1:
            level = "низкий"
        elif 2 <= count <= 3:
            level = "средний"
        elif 4 <= count <= 5:
            level = "высокий"
        else:
            level = "не определён"
        text += f"• {group[i]} — #{level}\n"
    return text.strip()


def strong(new_dict):
    max_value = max(new_dict.values())
    max_keys = [k for k, v in new_dict.items() if v == max_value]
    text = "Твои сильные стороны:"
    for i in max_keys:
        text += f"\n{group[i]}"
    return text


def weak(new_dict):
    min_value = min(new_dict.values())
    min_keys = [k for k, v in new_dict.items() if v == min_value]
    text = "Зона роста:"
    for i in min_keys:
        text += f"\n{group[i]}"
    return text


def height(new_dict):
    min_value = min(new_dict.values())
    min_keys = [k for k, v in new_dict.items() if v == min_value]
    text = "Совет: начни с 1 шага →\n"
    for i in min_keys:
        text += f"{list_height[i]}\n"
    return text.strip()


group = {
    1: "Самоорганизация и дисциплина",
    2: "Коммуникация",
    3: "Техническая грамотность",
    4: "Гибкость и стрессоустойчивость",
    5: "Финансовое мышление",
}

list_height = {
    1: """
Самоорганизация и дисциплина
 • Высокий уровень: «Ты — хозяин своего времени...»
 • Средний уровень: «Ты умеешь организовывать себя...»
 • Низкий уровень: «Тебя часто уводит в сторону...»
""",
    2: """
Коммуникация и клиентоориентированность
 • Высокий уровень: «Ты легко находишь общий язык...»
 • Средний уровень: «Ты в целом общителен...»
 • Низкий уровень: «Тебе пока трудно общаться...»
""",
    3: """
Техническая грамотность
 • Высокий уровень: «Ты уверенно чувствуешь себя...»
 • Средний уровень: «Ты справляешься с базовыми задачами...»
 • Низкий уровень: «Тебе сложно с техникой...»
""",
    4: """
Гибкость и стрессоустойчивость
 • Высокий уровень: «Ты спокойно реагируешь...»
 • Средний уровень: «Ты адаптируешься...»
 • Низкий уровень: «Тебя легко выбить из колеи...»
""",
    5: """
Финансовое мышление и ответственность
 • Высокий уровень: «Ты уверенно управляешь финансами...»
 • Средний уровень: «Ты понимаешь ценность денег...»
 • Низкий уровень: «Финансовая часть пока слабая...»
"""
}
