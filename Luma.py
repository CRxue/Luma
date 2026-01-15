from workflow import talk_to_Luma


def main():
    print("欢迎使用Luma智能对话系统！")
    print("=" * 50)
    
    user_id = input("请输入您的用户ID: ").strip()
    
    if not user_id:
        print("用户ID不能为空！")
        return
    
    print(f"\n你好，{user_id}！我是Luma，很高兴与你对话。")
    print("输入'quit'或'exit'退出对话。\n")
    
    while True:
        user_input = input(f"{user_id}: ").strip()
        
        if user_input.lower() in ['quit', 'exit']:
            print("再见！期待下次与你对话。")
            break
        
        if not user_input:
            continue
        
        try:
            response = talk_to_Luma(user_id, user_input)
            print(f"Luma: {response}\n")
        except Exception as e:
            print(f"抱歉，发生了错误: {e}")
            print("请稍后再试。\n")


if __name__ == "__main__":
    main()