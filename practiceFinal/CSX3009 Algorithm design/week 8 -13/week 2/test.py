def apply_twice(func, arg):
    return func(func(arg))

result = apply_twice(lambda x: x * 2, 5) 
print(result)