import json
import os
from utils import get_llm_response, generate_prompt, parse_json


def get_user_info(user_id):
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    user_file = os.path.join(data_dir, "user.json")
    
    with open(user_file, "r", encoding="utf-8") as f:
        users = json.load(f)
    
    if user_id in users:
        return json.dumps(users[user_id], ensure_ascii=False)
    else:
        new_user = {
            "user_id": user_id,
            "name": "未知",
            "role": "",
            "understanding": "",
            "opinion": ""
        }
        users[user_id] = new_user
        with open(user_file, "w", encoding="utf-8") as f:
            json.dump(users, f, ensure_ascii=False, indent=2)
        return json.dumps(new_user, ensure_ascii=False)


def extract_keywords(text):
    prompt = generate_prompt("extract_keywords", json.dumps({"text": text}, ensure_ascii=False))
    result = get_llm_response("gemini-2.5-flash-lite", prompt, "extract_keywords.log")
    return result


def get_keywords_understanding(keyword):
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    keywords_file = os.path.join(data_dir, "keywords.json")
    
    with open(keywords_file, "r", encoding="utf-8") as f:
        keywords = json.load(f)
    
    found_keywords = []
    for kw in keywords:
        if kw["name"] == keyword:
            found_keywords.append(kw)
    
    if found_keywords:
        return json.dumps(found_keywords, ensure_ascii=False)
    else:
        create_keyword(keyword)
        return json.dumps([{"name": keyword, "understanding": ""}], ensure_ascii=False)


def create_keyword(keyword):
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    keywords_file = os.path.join(data_dir, "keywords.json")
    
    with open(keywords_file, "r", encoding="utf-8") as f:
        keywords = json.load(f)
    
    new_keyword = {"name": keyword, "understanding": ""}
    keywords.append(new_keyword)
    
    with open(keywords_file, "w", encoding="utf-8") as f:
        json.dump(keywords, f, ensure_ascii=False, indent=2)