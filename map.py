l=[[1,2],[3,4],[5,6]]
m=list(map(lambda sublist:list(map(lambda x:x+5,sublist)),l))
print(m)
str="Hello"
n=list(map(ord,str))
print(n)
o=[10,350,10,350,20]
p=list(map(id,o))
print(p)