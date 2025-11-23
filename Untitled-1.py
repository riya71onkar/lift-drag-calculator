import math 
import time
p= float(input("Enter air density:"))
s= float(input("Enter wing span: "))
l= float(input("Enter lift coefficient: "))
d= float(input("Enter drag coefficient: "))
w= float(input("Enter aircraft weight: "))

#calculate wing area 
print(" 1.Rectangular wing \n 2.Tapered Wing     ") 
b= int(input("Enter wing type 1 or 2:"))
if b==1: 
    c=float(input("Enter Average chord:"))
    a= s*c 
    time.sleep(1)
    print("="*180)
    print("Wing area of the Aircraft is",a)
    print("="*180)
elif b==2: 
    r= float(input("Enter root chord: "))
    t= float(input("Enter tip chord: "))
    a= s* ((r+t)/2)
    time.sleep(1)
    print("="*180)
    print("Wing area of the aircraft is:",a)
    print("="*180)
else: 
    print("INVALID")

#calculate flight speed 
v= math.sqrt(2*w/(p*a*l))
time.sleep(1)
print("="*180)
print("The required flight speed is:", v,"m/s")
print("="*180)
#calculate lift 
Lift= 0.5*p* (v**2) * a *l
time.sleep(1)
print("="*180)
print("the lift generated is",Lift, "N")
print("="*180)
#calculate drag 
Drag= 0.5*d*p*a * (v**2)
time.sleep(1)
print("="*180)
print("The drag generated is:", Drag, "N")
print("="*180)
