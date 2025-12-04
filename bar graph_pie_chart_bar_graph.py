#vertical bar chart
import numpy as np
import matplotlib.pyplot as plt 

objects=("python","c++","java","css","c","pearl")
y_pos=np.arange(len(objects))
performance=[10,8,6,4,2,1]
plt.figure(dpi=300)

plt.bar(y_pos,performance,align="edge",color="red",alpha=0.4,tick_label=objects)
plt.title("prg lng usage")
plt.xlabel("prg lng")
plt.ylabel("performance")
plt.show()

#using barh
plt.barh(y_pos,performance,align="edge",color="red",alpha=0.4,tick_label=objects)
plt.title("prg lng usage")
plt.xlabel("prg lng")
plt.ylabel("performance")
plt.show()


#pie chart
import matplotlib.pyplot as plt

labels="python","c++","ruby","java"

sizes=[215,138,245,218]
colors=["gold","yellowgreen","red","lightskyblue"]
e=(0,0,0,1)

plt.figure(dpi=100)
plt.pie(sizes,explode=e,labels=labels,colors=colors,autopct="%1.0f%%",shadow=False,startangle=90)
plt.axis("equal")
plt.draw()

patches,texts=plt.pie(sizes,colors=colors,shadow=False,startangle=180)
plt.legend(patches,labels,loc="best")
plt.tight_layout()
plt.axis("equal")
plt.draw()

#line chart
from pylab import *
t=arange(0.0,20.0)
s=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
plot(t,s,'r')
plt.show()
help(plot)
