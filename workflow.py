import json
import os
from components import (
    get_user_info,
    extract_keywords,
    get_keywords_understanding,
    get_long_term_memory,
    generate_response,
    update_short_term_memory,
    update_long_term_memory,
    update_state,
    update_keywords_understanding,
    update_self_understanding,
    update_user_understanding
)
from utils import parse_json


def emotion_to_text(emotion_dict):
    emotion_names = {
        "happy": "开心",
        "sad": "难过",
        "angry": "生气",
        "fear": "害怕",
        "curiosity": "好奇",
        "enthusiasm": "热情",
        "boredom": "无聊"
    }
    
    emotion_texts = []
    for emotion_name, emotion_value in emotion_dict.items():
        if emotion_value < 0.25:
            continue
        
        emotion_cn = emotion_names.get(emotion_name, emotion_name)
        
        if 0.25 <= emotion_value < 0.5:
            emotion_texts.append(f"有点{emotion_cn}")
        elif 0.5 <= emotion_value < 0.75:
            emotion_texts.append(f"感到{emotion_cn}")
        elif emotion_value >= 0.75:
            emotion_texts.append(f"非常{emotion_cn}")
    
    if not emotion_texts:
        return "情绪平静"
    
    return "、".join(emotion_texts)


class LumaWorkflow:
    def __init__(self):
        self.conversation_count = 0
        self.current_user_id = None
        self.previous_response = None
        self.previous_user_input = None
    
    def talk_to_Luma(self, user_id, user_input):
        self.conversation_count += 1
        
        if self.current_user_id != user_id:
            self.current_user_id = user_id
            self.conversation_count = 1
        
        user_info_str = get_user_info(user_id)
        user_info = parse_json(user_info_str)
        
        user_name = user_info.get("name", "未知")
        user_role = user_info.get("role", "")
        user_understanding = user_info.get("understanding", "")
        user_opinion = user_info.get("opinion", "")
        
        data_dir = os.path.join(os.path.dirname(__file__), "data")
        
        with open(os.path.join(data_dir, "self.json"), "r", encoding="utf-8") as f:
            self_info = json.load(f)
        
        with open(os.path.join(data_dir, "state.json"), "r", encoding="utf-8") as f:
            state = json.load(f)
        
        with open(os.path.join(data_dir, "short_term_memory.json"), "r", encoding="utf-8") as f:
            short_term_memory = json.load(f)
        
        if self.previous_response and self.previous_user_input:
            short_term_memory_str = json.dumps(short_term_memory[-1] if short_term_memory else {}, ensure_ascii=False)
            update_long_term_memory(short_term_memory_str, self.previous_response, self.previous_user_input)
            
            short_term_memory_2 = short_term_memory[-1]["content"] if short_term_memory else ""
            thought = ""
            update_state(short_term_memory_2, thought, self.previous_user_input, state)
            
            with open(os.path.join(data_dir, "state.json"), "r", encoding="utf-8") as f:
                state = json.load(f)
            
            keywords_result = extract_keywords(self.previous_user_input)
            keywords_data = parse_json(keywords_result)
            keywords_list = keywords_data.get("keywords", [])
            
            update_keywords_understanding(short_term_memory_2, self.previous_user_input, keywords_list)
        
        keywords_result = extract_keywords(user_input)
        keywords_data = parse_json(keywords_result)
        keywords_list = keywords_data.get("keywords", [])
        
        keywords_understanding_list = []
        for keyword in keywords_list:
            kw_understanding_str = get_keywords_understanding(keyword)
            kw_understanding_list = parse_json(kw_understanding_str)
            for kw in kw_understanding_list:
                if kw.get("understanding"):
                    keywords_understanding_list.append(f"{kw['name']}: {kw['understanding']}")
        
        keywords_understanding_str = "\n".join(keywords_understanding_list)
        
        long_term_memory_str = get_long_term_memory(user_input)
        long_term_memory_data = parse_json(long_term_memory_str)
        long_term_memory = long_term_memory_data.get("long_term_memory", "")
        
        short_term_memory_str = "\n".join([m["content"] for m in short_term_memory])
        
        emotion_dict = state.get("emotion", {})
        emotion_str = emotion_to_text(emotion_dict)
        
        response_data = {
            "long_term_memory": long_term_memory,
            "short_term_memory": short_term_memory_str,
            "user_input": user_input,
            "user_role": user_role,
            "user_understanding": user_understanding,
            "user_opinion": user_opinion,
            "emotion": emotion_str,
            "doing": state.get("doing", ""),
            "motivation": state.get("motivation", ""),
            "current_thought": state.get("current_thought", ""),
            "keywords_understanding": keywords_understanding_str,
            "self_name": self_info.get("name", ""),
            "self_role": self_info.get("role", ""),
            "self_understanding": self_info.get("understanding", ""),
            "self_opinion": self_info.get("opinion", "")
        }
        
        response_result = generate_response(json.dumps(response_data, ensure_ascii=False))
        response_json = parse_json(response_result)
        
        response_text = response_json.get("response", "")
        thought = response_json.get("thought", "")
        
        update_short_term_memory(user_name, user_input, response_text)
        
        if self.conversation_count % 3 == 0:
            with open(os.path.join(data_dir, "short_term_memory.json"), "r", encoding="utf-8") as f:
                short_term_memory = json.load(f)
            update_self_understanding(short_term_memory, self_info)
        
        if self.conversation_count % 3 == 0 or self.current_user_id != user_id:
            with open(os.path.join(data_dir, "short_term_memory.json"), "r", encoding="utf-8") as f:
                short_term_memory = json.load(f)
            update_user_understanding(user_name, short_term_memory, user_understanding, user_opinion)
        
        self.previous_response = response_text
        self.previous_user_input = user_input
        
        return response_text


luma_workflow = LumaWorkflow()


def talk_to_Luma(user_id, user_input):
    return luma_workflow.talk_to_Luma(user_id, user_input)