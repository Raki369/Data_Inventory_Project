#DataTypes:INT,FLOAT,NONE,BOOL and Type() function which returns type of data 
data = [10, 20.5, None, True]

for item in data:
    if item is None:
        print("Missing value")
    elif isinstance(item, bool):
        print("Boolean:", item)
    elif isinstance(item, int):
        print("Integer:", item)
    elif isinstance(item, float):
        print("Float:", item)

#Type() and isinstance()
value = 100

if type(value) == int:
    print("Integer detected")

#isinstance()-chcecks whether a variable belongs to a specific data type
value = 10

print(isinstance(value, int))