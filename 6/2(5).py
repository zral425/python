def input_scores():
    scores = []
    while True:
        text = input("请输入成绩（0~100 的整数，输入 ok 结束）：").strip()
        if text.lower() == "ok":
            break
        try:
            score = int(text)
            if not 0 <= score <= 100:
                raise ValueError
        except ValueError:
            print("输入非法，请输入 0~100 之间的整数！")
            continue
        scores.append(score)
    return scores
def report(scores):
    if not scores:
        raise ValueError("成绩列表为空，无法统计")
    highest = max(scores)
    lowest = min(scores)
    average = round(sum(scores) / len(scores), 2)
    pass_count = sum(1 for score in scores if score >= 60)
    pass_rate = round(pass_count / len(scores) * 100, 2)
    return highest, lowest, average, pass_rate
def main():
    try:
        scores = input_scores()
        highest, lowest, average, pass_rate = report(scores)
        print(f"录入人数：{len(scores)} 人")
        print(f"最高分：{highest}")
        print(f"最低分：{lowest}")
        print(f"平均分：{average:.2f}")
        print(f"及格率：{pass_rate:.2f}%")
    except ValueError as e:
        print(f"统计失败：{e}")
if __name__ == "__main__":
    main()