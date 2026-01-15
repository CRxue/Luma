from workflow import talk_to_Luma


def test_talk_to_Luma():
    print("开始测试talk_to_Luma接口...")
    print("=" * 50)
    
    user_id = "test_user"
    
    test_inputs = [
        "你好，我是新用户",
        "我叫小明",
        "我喜欢编程",
        "今天天气怎么样？",
        "再见"
    ]
    
    for i, user_input in enumerate(test_inputs, 1):
        print(f"\n测试 {i}:")
        print(f"用户输入: {user_input}")
        
        try:
            response = talk_to_Luma(user_id, user_input)
            print(f"Luma回复: {response}")
        except Exception as e:
            print(f"错误: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "=" * 50)
    print("测试完成！")


if __name__ == "__main__":
    test_talk_to_Luma()