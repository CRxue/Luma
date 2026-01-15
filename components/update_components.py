import json
import os
from datetime import datetime
from utils import get_llm_response, generate_prompt, parse_json


def update_long_term_memory(short_term_memory, response, user_input):
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    long_term_memory_file = os.path.join(data_dir, "long_term_memory.json")
    state_file = os.path.join(data_dir, "state.json")
    
    with open(state_file, "r", encoding="utf-8") as f:
        state = json.load(f)
    
    prompt = generate_prompt("update_long_term_memory", json.dumps({
        "short_term_memory": short_term_memory,
        "response": response,
        "user_input": user_input
    }, ensure_ascii=False))
    
    result = get_llm_response("gemini-2.5-flash-lite", prompt, "update_long_term_memory.log")
    memory_data = parse_json(result)
    
    new_memory = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "content": memory_data.get("content", ""),
        "emotion": state.get("emotion", {}),
        "importance": memory_data.get("importance", 0.5),
        "recent_called": "",
        "vector": []
    }
    
    with open(long_term_memory_file, "r", encoding="utf-8") as f:
        memories = json.load(f)
    
    memories.append(new_memory)
    
    with open(long_term_memory_file, "w", encoding="utf-8") as f:
        json.dump(memories, f, ensure_ascii=False, indent=2)
    
    return json.dumps(new_memory, ensure_ascii=False)


def update_state(short_term_memory_2, thought, user_input, state):
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    state_file = os.path.join(data_dir, "state.json")
    
    prompt = generate_prompt("update_state", json.dumps({
        "short_term_memory_2": short_term_memory_2,
        "thought": thought,
        "user_input": user_input,
        "state": json.dumps(state, ensure_ascii=False)
    }, ensure_ascii=False))
    
    result = get_llm_response("gemini-2.5-flash-lite", prompt, "update_state.log")
    new_state = parse_json(result)
    
    with open(state_file, "w", encoding="utf-8") as f:
        json.dump(new_state, f, ensure_ascii=False, indent=2)
    
    return json.dumps(new_state, ensure_ascii=False)


def update_keywords_understanding(short_term_memory_2, user_input, keywords):
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    keywords_file = os.path.join(data_dir, "keywords.json")
    
    with open(keywords_file, "r", encoding="utf-8") as f:
        keywords_data = json.load(f)
    
    prompt = generate_prompt("update_keywords_understanding", json.dumps({
        "short_term_memory_2": short_term_memory_2,
        "user_input": user_input,
        "keywords": json.dumps(keywords, ensure_ascii=False)
    }, ensure_ascii=False))
    
    result = get_llm_response("gemini-2.5-flash-lite", prompt, "update_keywords_understanding.log")
    updated_keywords = parse_json(result)
    
    for updated_kw in updated_keywords:
        for kw in keywords_data:
            if kw["name"] == updated_kw["name"]:
                kw["understanding"] = updated_kw["understanding"]
                break
    
    with open(keywords_file, "w", encoding="utf-8") as f:
        json.dump(keywords_data, f, ensure_ascii=False, indent=2)
    
    return json.dumps(updated_keywords, ensure_ascii=False)