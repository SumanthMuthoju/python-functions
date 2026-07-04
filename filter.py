#vowels letters
a="Sumanth"
def vowels(x):
    return x in 'AEIOUaeiou'
k=list(filter(vowels,a))
print(k)
#divisible by 5
l=[5,10,15,20,25,22]
k=list(filter(lambda x:x%5==0,l))
print(k)
#
l=[1,2,3,4,5,6,7,8,9,10]
def fun(x):
    return x%2==0
k=list(filter(fun,l))
print(k)
#dictionary
d={'apple':100,'banana':40,'cherry':150}
filtered_items=filter(lambda item:item[1]>50,d.items())
result=dict(filtered_items)
print(result)