# Example 1: Numerical derivative for f(x) = x

# The code is abt derivative ||  Derivative tells how much changes in one quantity or task reflect on other task or quantity 
x=2  #Current i/p
dx=0.000001 #changes gonna apply in i/p
old_op=x #f(x)
print("Output when x is not been changed:",old_op)
new_op=x+dx #f(x+dx)
print("Output changed after input changes by 0.000001:",new_op)
df=new_op-old_op #df=f(x+dx)-f(x)
print("The value  which says the diff btw new_op and old_op(new_op-old_op):",df)
derivative=df/dx #df/dx = dx/dx
print("The rate of change that reflect on output when input(x) changes its data with (dx):",derivative)
