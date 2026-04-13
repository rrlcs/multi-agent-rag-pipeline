memory_db = {}

def save_memory(user_id, key, value):
    if user_id not in memory_db:
        memory_db[user_id] = {}
    memory_db[user_id][key] = value

def get_memory(user_id):
    return memory_db.get(user_id, {})