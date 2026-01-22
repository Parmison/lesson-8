import matplotlib.pyplot as plt

x = [0,2,4,6,8,10]
y = [1,3,5,7,9,11]

#create a line plot

plt.plot(x,y)
plt.show()

#formatting the line plot

plt.plot(x,y,"ro")
plt.show()

plt.plot(x,y,"r-")
plt.show()

plt.plot(x,y,"r--")
plt.show()

plt.plot(x,y,"r^")
plt.show()

#limmit the numbers on each axis

plt.plot(x,y,)
plt.axis([3,30,3,30])
plt.show()

#add the label, title, linewidth and legend

plt.plot(x,y,label = "lineplot", linewidth = 3)
plt.xlabel("xaxis")
plt.ylabel("yaxis")
plt.title("Title.")
plt.legend()
plt.show()

#plot multiple graphs on a single plot

plt.plot(x,[0,4,16,36,64,100],label = "x**2", linewidth = 3)
plt.plot(x,[0,8,64,216,512,1000],label = "x**3", linewidth = 3)
plt.xlabel("xaxis")
plt.ylabel("yaxis")
plt.title("Title.")
plt.legend()
plt.show()