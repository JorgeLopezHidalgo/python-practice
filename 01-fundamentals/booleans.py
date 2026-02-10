v=True
f=False

print(v)
print(f)

print(5<3)  # Output: False
print(5>3)  # Output: True

print(type(v))  # Output: <class 'bool'>

print(bool("Hola"))# Output: True
print(bool(""))    # Output: False

#Output: True
print(bool("abc"))
print(bool(123))
print(bool(["apple", "cherry", "banana"]))

#Output: False
print(bool(0))
print(bool(""))
print(bool([]))
print(bool(None))

x=123.5
print(isinstance(x,int))  # Output: False. Returns True if x is an integer
print(isinstance(x,float))# Output: True. Returns True if x is a float
