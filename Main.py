f = open("Text.txt","r")
print(f.read(44))
print(f.readlines())
print(f.readline())
print(f.readline())
print(f.readline())
print(f.readline())
for x in f:
     print(x)