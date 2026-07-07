x = 2  # Our Input
dx = 0.000001 # Changes On i/p 

old_op = x ** 2  # Op x^2
print("old_op",old_op)

new_ip=x+dx

print("new_ip:",new_ip)

new_op = (new_ip) ** 2 #(x+dx)^2
print("new_op",new_op)

df = new_op - old_op  #Here its x^2 +2xdx +dx^2 - x^2
print("df",df)

df_dx = df / dx #  Here its is 2xdx +dx^2/dx -> 2xdx/dx + dx^2/dx -> 2x + dx 
print("df/dx",df_dx)