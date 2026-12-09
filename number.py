x=1 
y = 3.8
z = 1j
print(type(x))
print(type(y))
print(type(z))
x = 1
y = 35656222554887711
z = -3255522

print(type(x))
print(type(y))
print(type(z))
x = 1.10
y = 1.0
z = -35.59

print(type(x))
print(type(y))
print(type(z))
x = 35e3
y = 12E4
z = -87.7e100

print(type(x))
print(type(y))
print(type(z))
x = 3+5j
y = 5j
z = -5j

print(type(x))
print(type(y))
print(type(z))
x = 1    # int
y = 2.8  # float
z = 1j   # complex

#convert from int to float:
a = float(x)

#convert from float to int:
b = int(y)

#convert from int to complex:
c = complex(x)

print(a)
print(b)
print(c)

print(type(a))
print(type(b))
print(type(c))
a = 200
b = 33

if b > a:
  print("b is greater than a")
else:
  print("b is not greater than a")
  x = "Hello"
y = 15

print(bool(x))
print(bool(y))
bool("abc")
bool(123)
print(bool(["apple", "cherry", "banana"]))
bool(False)
bool(None)
bool(0)
bool("")
bool(())
bool([])
print(bool({}))