x = 2  # Our Input
dx = 0.000001 # Changes On i/p 

old_op = x ** 3  # Op x^3
print("old_op",old_op)

new_ip=x+dx

print("new_ip:",new_ip)

new_op = (new_ip) ** 3 #(x+dx)^3
print("new_op",new_op)

df = new_op - old_op  #Here its x^3 +3x^2dx+3xdx^2 +dx^3 - x^3 -> 3x^2dx+3xdx^2 +dx^3 = 
print("df",df)

df_dx = df / dx #  Here its is 3x^2dx+3xdx^2 +dx^3 /dx ( 3x^2dx/dx + 3xdx^2/dx + dx^3/dx)-> 3x2 +3xdx +dx^2 = 12.000000000006
print("df/dx",df_dx)