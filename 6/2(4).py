def is_number(x):
    return isinstance(x, (int, float, complex)) and not isinstance(x, bool)
def div(a,b):
    if not is_number(a) or not is_number(b):
        print('计算结束')
        raise TypeError('输入格式错误')
    if b==0:
        print('计算结束')
        raise ValueError('除数不能为0')
    print('计算结束')    
    return a/b

def check_score(score):
    if not is_number(score):
        raise TypeError('分数格式错误')
    if score<0 or score>100:
        raise ValueError('分数不合法')

try:
    a=int(input())
    b=int(input())
    print(div(a,b))
except (ValueError,TypeError) as e:
    print(f"错误: {e}")

try:
    score=int(input())
    check_score(score)
except (ValueError,TypeError) as e:
    print(f"错误: {e}")