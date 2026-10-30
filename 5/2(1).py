# 列表 list：有序、可变、允许重复元素
L = [1, 2, 3, 4, 5]
print(L)                  # [1, 2, 3, 4, 5]
# list.append(x)：在列表末尾追加一个元素
L.append(6)
print(L)                  # [1, 2, 3, 4, 5, 6]
# list.insert(i, x)：在下标 i 处插入元素 x
L.insert(0, 0)
print(L)                  # [0, 1, 2, 3, 4, 5, 6]
# list.pop(i)：删除并返回下标 i 处的元素，缺省删除末尾
print(L.pop())            # 6
print(L)                  # [0, 1, 2, 3, 4, 5]
# list.sort()：原地升序排序；reverse=True 为降序
nums = [3, 1, 4, 1, 5, 9, 2, 6]
nums.sort()
print(nums)               # [1, 1, 2, 3, 4, 5, 6, 9]
# 切片：list[start:stop:step]，左闭右开
print(L[1:4])             # [1, 2, 3]
print(L[::-1])            # 列表反转 [5, 4, 3, 2, 1, 0]

# 元组 tuple：有序、不可变
T = (10, 20, 30, 20)
print(T[0], len(T), T.count(20))   # 10 4 2
# 元组不能修改，下面语句会报错，请注释后再运行
# T[0] = 99

# 字典 dict：键-值对，键唯一、无序（Python 3.7+ 保持插入顺序）
D = {'name': 'Tom', 'age': 20, 'major': 'CS'}
print(D['name'])          # Tom
# dict.get(key, default)：键不存在时返回 default，不会报错
print(D.get('score', 0)) # 0
# dict.keys() / values() / items()：分别取键、值、键值对
for k, v in D.items():
    print(k, v)
# dict.update(other)：用另一个字典合并更新
D.update({'age': 21, 'city': 'Nanjing'})
print(D)                  # 年龄被更新，city 被新增

# 集合 set：无序、不重复，元素必须可哈希
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print(A & B)              # 交集 {3, 4}
print(A | B)              # 并集 {1, 2, 3, 4, 5, 6}
print(A - B)              # 差集 {1, 2}
# 利用集合对列表去重
print(list(set([1, 2, 2, 3, 3, 3, 4])))