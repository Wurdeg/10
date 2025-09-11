import json

def handle(data):
    #Дикт, где сколько баллов А
    new_dict = {}
    
    for i in data:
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
