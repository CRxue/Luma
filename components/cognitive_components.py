import json
import os
from utils import get_llm_response, generate_prompt, parse_json


def update_self_understanding(short_term_memory, self):
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    self_file = os.path.join(data_dir, "self.json")
    
    prompt = generate_prompt("update_self_understanding", json.dumps({
        "short_term_memory": json.dumps(short_term_memory, ensure_ascii=False),
        "self": json.dumps(self, ensure_ascii=False)
    }, ensure_ascii=False))
    
    result = get_llm_response("gemini-2.5-flash-lite", prompt, "update_self_understanding.log")
    new_self = parse_json(result)
    
    with open(self_file, "w", encoding="utf-8") as f:
        json.dump(new_self, f, ensure_ascii=False, indent=2)
    
    return json.dumps(new_self, ensure_ascii=False)


def update_user_understanding(user_name, short_term_memory, user_understanding, user_opinion):
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    user_file = os.path.join(data_dir, "user.json")
    
    with open(user_file, "r", encoding="utf-8") as f:
        users = json.load(f)
    
    prompt = generate_prompt("update_user_understanding", json.dumps({
        "user_name": user_name,
        "short_term_memory": json.dumps(short_term_memory, ensure_ascii=False),
        "user_understanding": user_understanding,
        "user_opinion": user_opinion
    }, ensure_ascii=False))
    
    result = get_llm_response("gemini-2.5-flash-lite", prompt, "update_user_understanding.log")
    updated_user = parse_json(result)
    
    if user_name in users:
        users[user_name]["understanding"] = updated_user.get("understanding", "")
        
        with open(user_file, "w", encoding="utf-8") as f:
            json.dump(users, f, ensure_ascii=False, indent=2)
    
    return json.dumps(updated_user, ensure_ascii=False)