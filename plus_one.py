
nums = [1,2,9]
l=""
for i in nums:
    l=l+str(i)
    k=int(l)+1
    s=list(map(int,str(k)))
print(l,k,s)
