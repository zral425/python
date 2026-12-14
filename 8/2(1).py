class Student:
    def __init__(self, name, sid, scores=None):
        self.name = name
        self.sid = sid
        self.scores = [] if scores is None else list(scores)

    def add_score(self, score):
        if not 0 <= score <= 100:
            print("成绩必须在 0~100 范围内，已拒绝加入：", score)
            return
        self.scores.append(score)

    def average(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)

    def show(self):
        print("学号：", self.sid)
        print("姓名：", self.name)
        print("各科成绩：", self.scores)
        print("平均分：{:.2f}".format(self.average()))

    def __str__(self):
        return "{}({})".format(self.name, self.sid)

if __name__ == "__main__":
    s1 = Student("张三", "2026001")
    s1.add_score(85)
    s1.add_score(92.5)
    s1.add_score(105)   
    s1.add_score(-3)    
    s1.show()
    print("print(对象)：", s1)

    s2 = Student("李四", "2026002")
    print("空成绩平均分：", s2.average())
    s2.show()
    print("print(对象)：", s2)