import matplotlib.pyplot as plt
x=[0,5,6,7,10,15,20]
y1=[1,5,10,0,20,25,30]
y2=[1.,23,12,0,4,5,7]
plt.plot(x,y1,linestyle='dashed', marker='*', color='pink')
plt.plot(x,y2,linestyle='dashed', marker='*', color='maroon')
plt.title('velocity-time graph')
plt.xlabel('velocity[m/s]')
plt.ylabel('time[s]')
plt.xlim(0,25)
plt.ylim(0,25)
plt.legend()
plt.show()