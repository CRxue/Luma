import json
import os
from datetime import datetime
from google import genai
from google.genai import types


config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.json")
with open(config_path, "r", encoding="utf-8") as f:
    config = json.load(f)


def get_llm_response(model, prompt, logfile):
    client = genai.Client(
        api_key=config["api_key"],
        vertexai=True,
        http_options={
            "base_url": config["base_url"]
        },
    )
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    log_entry = f"\n{'='*50}\n[{timestamp}] Input:\n{prompt}\n"
    
    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig()
    )
    
    result = response.text
    
    log_entry += f"\n[{timestamp}] Output:\n{result}\n"
    
    log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, logfile)
    
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(log_entry)
    
    return result


def generate_prompt(task_name, input_data):
    prompt_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "prompt")
    prompt_file = os.path.join(prompt_dir, f"{task_name}.txt")
    
    with open(prompt_file, "r", encoding="utf-8") as f:
        template = f.read()
    
    input_dict = json.loads(input_data)
    
    result = template
    for key, value in input_dict.items():
        placeholder = "{{" + key + "}}"
        result = result.replace(placeholder, str(value))
    
    return result


def parse_json(json_str):
    import re
    
    json_str = json_str.strip()
    
    json_pattern = r'```(?:json)?\s*([\s\S]*?)\s*```'
    match = re.search(json_pattern, json_str)
    if match:
        json_str = match.group(1)
    
    return json.loads(json_str)