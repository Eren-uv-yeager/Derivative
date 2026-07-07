class Derivative:
    def x_(self,x,type,dx=None):
        if type=="prev_op":
            return x
        elif type=="new_op":
            return (x+dx)
    def x_square(self,x,type,dx=None):
        if type=="prev_op":
            return x**2
        elif type=="new_op":
            return (x+dx)**2
    def x_cube(self,x,type,dx=None):
        if type =="prev_op":
            return x**3
        elif type=="new_op":
            return (x+dx)**3
derivative_=Derivative()
x=int(input("Enter x value:"))
dx=0.000001
x_prev_op=derivative_.x_(x,"prev_op")
x_square_prev_op=derivative_.x_square(x,"prev_op")
x_cube_prev_op=derivative_.x_cube(x,"prev_op")
print("My previous output for x ",x_prev_op)
print("My previous output for x^2",x_square_prev_op)
print("My previous output for x^3",x_cube_prev_op)
x_new_op=derivative_.x_(x,"new_op",dx)
x_square_new_op=derivative_.x_square(x,"new_op",dx)
x_cube_new_op=derivative_.x_cube(x,"new_op",dx)
print("My current output for x ",x_new_op)
print("My current output for x^2",x_square_new_op)
print("My current output for x^3",x_cube_new_op)
df_x=x_new_op-x_prev_op
df_x_square=x_square_new_op-x_square_prev_op
df_x_cube=x_cube_new_op-x_cube_prev_op
print("df for x:",df_x)
print("df for x^2:",df_x_square)
print("df for x^3:",df_x_cube)

df_dx_x=df_x/dx
df_dx_x_square=df_x_square/dx
df_dx_x_cube=df_x_cube/dx
print("df/dx for x :",df_dx_x)
print("df/dx for x^2:",df_dx_x_square)
print("df/dx for x^3:",df_dx_x_cube)



