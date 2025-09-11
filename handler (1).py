import json

def handle(data):
    data = json.loads(data)
   
    
    status = json.dumps({"status": 1})

    return status

