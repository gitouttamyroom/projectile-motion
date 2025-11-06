import numpy as np
import matplotlib.pyplot as plt

#INPUTS
v0=20    #Initial velocity
angle=90 #Launch angle
g=9.81   #gravity

#Conversions
theta=np.deg2rad(angle)

#Time array
t=np.linspace(0, 5, 200)   #Simulate from 0 to 5 seconds



#Equations of motion
x=v0*np.cos(theta) * t
y=v0*np.sin(theta) * t - 0.5*g*t**2

#Only keep points above the ground
y=np.maximum(y, 0)

#PLOT

plt.plot(x,y)
plt.title("Projectile Motion")
plt.xlabel("Horizontal Distance(m)")
plt.ylabel("Vertical Distance(m)")
plt.grid(True)


plt.gca().set_aspect('equal', adjustable='box')
plt.show()
