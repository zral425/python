def average(*num):
    total=sum(num)
    return total/len(num)
def max_min(*num):
    return max(num),min(num)
def power_list(nums,exp=2):
    return [num**exp for num in nums]
nums=list(map(int,input().split()))
print(average(*nums))
print(max_min(*nums))
print(power_list(nums))