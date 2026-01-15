import json
import os


def clear_memory(memory_type="all"):
    data_dir = os.path.join(os.path.dirname(__file__), "data")
    
    memory_files = {
        "long_term": "long_term_memory.json",
        "short_term": "short_term_memory.json",
        "keywords": "keywords.json",
        "users": "user.json",
        "state": "state.json"
    }
    
    if memory_type == "all":
        for file_name in memory_files.values():
            file_path = os.path.join(data_dir, file_name)
            
            if file_name == "user.json":
                with open(file_path, "w", encoding="utf-8") as f:
                    json.dump({}, f, ensure_ascii=False, indent=2)
            elif file_name == "state.json":
                default_state = {
                    "emotion": {
                        "happy": 0.5,
                        "sad": 0.3,
                        "angry": 0.2,
                        "fear": 0.1,
                        "curiosity": 0.1,
                        "enthusiasm": 0.1,
                        "boredom": 0.1
                    },
                    "doing": "等待用户输入",
                    "motivation": "帮助用户",
                    "current_thought": ""
                }
                with open(file_path, "w", encoding="utf-8") as f:
                    json.dump(default_state, f, ensure_ascii=False, indent=2)
            else:
                with open(file_path, "w", encoding="utf-8") as f:
                    json.dump([], f, ensure_ascii=False, indent=2)
        
        print("✓ 已清空所有记忆")
    else:
        if memory_type in memory_files:
            file_name = memory_files[memory_type]
            file_path = os.path.join(data_dir, file_name)
            
            if file_name == "user.json":
                with open(file_path, "w", encoding="utf-8") as f:
                    json.dump({}, f, ensure_ascii=False, indent=2)
            elif file_name == "state.json":
                default_state = {
                    "emotion": {
                        "happy": 0.5,
                        "sad": 0.3,
                        "angry": 0.2,
                        "fear": 0.1,
                        "curiosity": 0.1,
                        "enthusiasm": 0.1,
                        "boredom": 0.1
                    },
                    "doing": "等待用户输入",
                    "motivation": "帮助用户",
                    "current_thought": ""
                }
                with open(file_path, "w", encoding="utf-8") as f:
                    json.dump(default_state, f, ensure_ascii=False, indent=2)
            else:
                with open(file_path, "w", encoding="utf-8") as f:
                    json.dump([], f, ensure_ascii=False, indent=2)
            
            print(f"✓ 已清空 {memory_type} 记忆")
        else:
            print(f"✗ 未知的记忆类型: {memory_type}")
            print(f"可用的记忆类型: all, long_term, short_term, keywords, users, state")


def main():
    print("=" * 50)
    print("Luma 记忆清空工具")
    print("=" * 50)
    print()
    print("可清空的记忆类型:")
    print("  1. all        - 清空所有记忆")
    print("  2. long_term  - 清空长期记忆")
    print("  3. short_term - 清空短期记忆")
    print("  4. keywords   - 清空关键词库")
    print("  5. users      - 清空用户信息")
    print("  6. state      - 重置系统状态")
    print()
    
    choice = input("请选择要清空的记忆类型 (1-6): ").strip()
    
    type_map = {
        "1": "all",
        "2": "long_term",
        "3": "short_term",
        "4": "keywords",
        "5": "users",
        "6": "state"
    }
    
    if choice in type_map:
        confirm = input(f"确认要清空 {type_map[choice]} 记忆吗？(y/n): ").strip().lower()
        if confirm == 'y':
            clear_memory(type_map[choice])
        else:
            print("已取消操作")
    else:
        print("✗ 无效的选择")


if __name__ == "__main__":
    main()