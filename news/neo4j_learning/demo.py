import ahocorasick as pyahocorasick


def demo_pyahocorasick():
    # 1. 创建自动机实例
    automaton = pyahocorasick.Automaton()

    # 2. 添加模式串（关键词）
    # 格式：automaton.add_word(模式串, 附加值)
    # 附加值可以是任意类型，通常用于标识或存储额外信息
    patterns = {
        "apple": "水果",
        "app": "应用",
        "banana": "水果",
        "orange": "水果",
        "ran": "动词"
    }

    for pattern, category in patterns.items():
        automaton.add_word(pattern, (pattern, category))

    # 3. 构建自动机（必须调用）
    automaton.make_automaton()

    # 4. 搜索文本中的所有模式串
    text = "I like apple and banana."
    print(f"搜索文本: {text}\n")

    # 方法1: 迭代查找所有匹配
    print("所有匹配结果:")
    for end_index, (pattern, category) in automaton.iter(text):
        print(f"{pattern}: {category}")
    exit(0)
    # 方法2: 检查文本中是否包含某个模式串
    check_pattern = "apple"
    if check_pattern in automaton:
        print(f"\n文本中包含 '{check_pattern}'")
    else:
        print(f"\n文本中不包含 '{check_pattern}'")

    # 方法3: 获取模式串对应的附加值
    if check_pattern in automaton:
        print(f"'{check_pattern}' 的类别: {automaton.get(check_pattern)}")

    # 方法4: 查找最长匹配（从当前位置开始的最长模式串）
    print("\n最长匹配结果:")
    for i in range(len(text)):
        # 从位置i开始查找最长匹配
        match = automaton.longest(text, i)
        if match:
            end_idx, (pattern, category) = match
            start_idx = end_idx - len(pattern) + 1
            print(f"位置 {start_idx}-{end_idx}: 最长匹配 '{pattern}'")


if __name__ == "__main__":
    demo_pyahocorasick()
