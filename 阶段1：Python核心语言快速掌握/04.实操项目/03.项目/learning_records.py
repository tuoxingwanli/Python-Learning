records = [
    {"topic": "变量", "minutes": 45, "completed": True},
    {"topic": "数据结构","minutes": 70, "completed": True},
    {"topic": "流程控制", "minutes": 10, "completed": False},
    {"topic": "函数", "minutes": -50, "completed": False},
]

total_minutes = 0
completed_topics: list[str] = []
invalid_count = 0

for record in records:
    minutes = record["minutes"]
    if not isinstance(minutes, int) or minutes < 0:
        invalid_count += 1
        continue

    total_minutes += minutes
    if record["completed"]:
        topic = record["topic"]
        if isinstance(topic, str):
            completed_topics.append(topic)

print(f"有效学习时长：{total_minutes} 分钟")
print(f"已完成主题：{completed_topics}")
print(f"非法记录：{invalid_count}")