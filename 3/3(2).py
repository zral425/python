def check(phone):
    if len(phone)!=11:
        return False
    if not phone.isdigit():
        return False
    valid_prefixes = {
        "130","131","132","133","134","135","136","137","138","139",
        "150","151","152","153","155","156","157","158","159"
        "180","181","182","183","184","185","186","187","188","189",
        "166","171","173","175","176","177","178",
        "191","198","199"
    }
    if phone[:3] not in valid_prefixes:
        return False
    return True
phone = input()
if check(phone):
    print("正确")
else:
    print("错误")