session_memory = {}

def get_context(user_id):
    return session_memory.get(user_id, {})

def update_context(user_id, key, value):
    if user_id not in session_memory:
        session_memory[user_id] = {}
    session_memory[user_id][key] = value
