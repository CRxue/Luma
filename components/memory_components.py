import json
import os
import numpy as np
from datetime import datetime, timedelta
from utils import get_llm_response, generate_prompt, parse_json


def get_long_term_memory(text):
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    long_term_memory_file = os.path.join(data_dir, "long_term_memory.json")
    state_file = os.path.join(data_dir, "state.json")
    
    with open(long_term_memory_file, "r", encoding="utf-8") as f:
        memories = json.load(f)
    
    with open(state_file, "r", encoding="utf-8") as f:
        state = json.load(f)
    
    if not memories:
        return json.dumps({"long_term_memory": ""}, ensure_ascii=False)
    
    current_time = datetime.now()
    
    scored_memories = []
    for memory in memories:
        time_str = memory.get("time", "")
        try:
            memory_time = datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S")
            time_diff = current_time - memory_time
            
            if time_diff.days > 365:
                time_prefix = f"{time_diff.days // 365}年前"
            elif time_diff.days > 30:
                time_prefix = f"{time_diff.days // 30}个月前"
            elif time_diff.days > 0:
                time_prefix = f"{time_diff.days}天前"
            elif time_diff.seconds > 3600:
                time_prefix = f"{time_diff.seconds // 3600}小时前"
            else:
                time_prefix = "刚刚"
        except:
            time_prefix = ""
        
        content_with_time = f"{time_prefix} {memory.get('content', '')}"
        
        importance = memory.get("importance", 0.5)
        
        recent_called_str = memory.get("recent_called", "")
        try:
            recent_called_time = datetime.strptime(recent_called_str, "%Y-%m-%d %H:%M:%S") if recent_called_str else datetime.min
            time_decay = 1.0 / (1.0 + (current_time - recent_called_time).total_seconds() / 86400)
        except:
            time_decay = 1.0
        
        memory_emotion = memory.get("emotion", {})
        emotion_coefficient = 0.1
        
        for emotion_name, emotion_value in memory_emotion.items():
            if emotion_name in state["emotion"]:
                state["emotion"][emotion_name] += emotion_value * emotion_coefficient
        
        for emotion_name in state["emotion"]:
            state["emotion"][emotion_name] = max(0.0, min(1.0, state["emotion"][emotion_name]))
        
        score = importance * time_decay
        
        scored_memories.append({
            "content": content_with_time,
            "score": score,
            "original_index": memories.index(memory)
        })
    
    scored_memories.sort(key=lambda x: x["score"], reverse=True)
    
    top_memories = scored_memories[:3]
    
    for memory in top_memories:
        memories[memory["original_index"]]["recent_called"] = current_time.strftime("%Y-%m-%d %H:%M:%S")
    
    with open(state_file, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)
    
    with open(long_term_memory_file, "w", encoding="utf-8") as f:
        json.dump(memories, f, ensure_ascii=False, indent=2)
    
    memory_texts = "\n".join([m["content"] for m in top_memories])
    
    return json.dumps({"long_term_memory": memory_texts}, ensure_ascii=False)


def generate_response(json_str):
    prompt = generate_prompt("generate_response", json_str)
    result = get_llm_response("gemini-2.5-flash-lite", prompt, "generate_response.log")
    return result


def update_short_term_memory(user_name, user_input, response):
    data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    short_term_memory_file = os.path.join(data_dir, "short_term_memory.json")
    
    with open(short_term_memory_file, "r", encoding="utf-8") as f:
        short_term_memory = json.load(f)
    
    new_memory = f"{user_name}说:{user_input}\n我说:{response}"
    
    short_term_memory.append({"content": new_memory})
    
    if len(short_term_memory) > 3:
        short_term_memory = short_term_memory[-3:]
    
    with open(short_term_memory_file, "w", encoding="utf-8") as f:
        json.dump(short_term_memory, f, ensure_ascii=False, indent=2)