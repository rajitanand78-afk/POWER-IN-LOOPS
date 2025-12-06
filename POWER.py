base= int(input("ENTER YOUR BASE: "))
exponent= int(input('ENTER YOUR EXPONENT:'))
result=1

for i in range(exponent):
    result *=base
print(result)    
