#sin(x^2+3)
import math
class Node:
    def __init__(self,value):
        self.value=value
        self.parent=[]
        self.operation=None
    def __repr__(self):
        return f"Node(value={self.value}, operation={self.operation})"
x=Node(2)
print("x value",x.value)
print("No parent at start",x.parent)
print("No operation to do :",x.operation)

x2=Node(x.value**2)
print("x -> x^2: ",x2.value)
x2.parent=[x]
print("parent is [x] :",x2.parent[0].value)
x2.operation="^2"
print("we perform :",x2.operation)

plus_three=Node(x2.value+3)
print("x-> x^2-> +3:",plus_three.value)
plus_three.parent=[x2]
print("Parent is [x^2]:",plus_three.parent[0].value)
plus_three.operation="+3"
print("we perform :",plus_three.operation)

sin_=Node(math.sin(plus_three.value))
print("x -> x^2 -> x^2+3 -> sin :",sin_.value)
sin_.parent=[plus_three]
print("Parent is [x^2+3]:",sin_.parent[0].value)
sin_.operation="sin"
print("we perform: ",sin_.operation)