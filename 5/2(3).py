a={"name":"张三","age":"20","gender":"男","scores":{'语文':88,'数学':95,'英语':82}}
print(a["name"])
print(a["scores"]["数学"])
a["major"]="计算机科学与技术"
a["age"]=21
print(a)
avg=0
for k,v in a["scores"].items():
    print(k,v)
    avg+=v
avg/=len(a["scores"])
print("%.2f"%avg)
print(a.get("scores",{}).get("体育","不存在"))