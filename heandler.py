import json

def handle(data):
    # В SaleBot данные приходят в JSON-строке → парсим
    if isinstance(data, str):
        data = json.loads(data)

    # Считаем количество "А" в каждом ответе
    new_dict = {}
    for i in data:
        try:
            key = int(i)  # ключи из SaleBot приходят строками → приводим к int
            new_dict[key] = data[i].count("А")
        except Exception:
            new_dict[i] = data[i].count("А")
            
    # Результаты
    res = result(new_dict=new_dict)

    return json.dumps({"res": res}, ensure_ascii=False)

    

def result(new_dict: dict):
    for i in new_dict:
        if new_dict[i] <= 1:
            res = 1
        elif 2 <= new_dict[i] <= 3:
            res = 2
        elif 4 <= new_dict[i] <= 5:
            res = 3

    return res
