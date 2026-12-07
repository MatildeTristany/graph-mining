import matplotlib.pyplot as plt
import numpy as np



x=np.array([1,2,4,8,16,32,64,128,256,512,1024,2048,4096,8192,16384,32768])
mean1=np.array([0.875094,0.375094,0.124906,0.124906,0.000094,0.031294,0.078194,0.039194,0.019594,0.002094,0.009894,0.018006,0.008394,0.001706,0.001506,0.000994])
median1=np.array([1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
effectivediam1=np.array([2,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0])
diam1=np.array([4,3,3,2,2,2,1,2,2,2,1,2,1,1,1,1])

mean2=np.array([0.011194,0.028494,0.345294,0.014806,0.046606,0.026294,0.036494,0.006306,0.006506,0.015194,0.007494,0.002606,0.008894,0.00894,0.003006,0.001206])
median2=np.array([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
effectivediam2=np.array([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])
diam2=np.array([1,1,1,1,1,1,1,0,1,1,0,0,0,0,0,0])

x3=np.array([1,2,4,8,16,32,64,128,256,512,1024])
mean3=np.array([0.150994,0.189594,0.160006,0.004194,0.060594,0.000394,0.008206,0.005506,0.000206,0.002394,0.014606])
median3=np.array([0,0,0,0,0,0,0,0,0,0,0])
effectivediam3=np.array([0,0,0,0,0,0,0,0,0,0,0])
diam3=np.array([2,1,1,0,0,1,1,0,0,0,0])


randomPairs = [mean1/2.87504,median1/3,effectivediam1/4,diam1/6]
randomSources = [mean2/2.87504,median2/3,effectivediam2/4,diam2/6]
flajoletMartin = [mean3/2.87504,median3/3,effectivediam3/4,diam3/6]
ys = [randomPairs, randomSources, flajoletMartin]


titles = ["Random Pairs Algorithm", "Random Sources BFS Algorithm", "Flajolet-Martin Algorithm"]
legends = ["Mean Distance", "Median Distance", "Effective Diameter", "Diameter"]

for i in range(len(titles)-1):
    plt.figure()
    for j in range(len(ys[i])):
        if (titles[i] == "Random Sources BFS Algorithm" and legends[j] == "Effective Diameter") or (titles[i] == "Random Pairs Algorithm" and legends[j] == "Effective Diameter"):
             
            plt.plot(x,ys[i][j],"-o",label=legends[j],markersize=3, alpha=.5)
            continue
        plt.plot(x,ys[i][j],"-o",label=legends[j],alpha=.5)
    plt.title(titles[i])
    plt.xlabel("Accuracy Parameter")
    plt.ylabel("Relative Error")
    plt.xscale("log")
    plt.legend()
    plt.show()

i=2
plt.figure()
for j in range(len(ys[i])):
    plt.plot(x3,ys[i][j],"-o",label=legends[j],alpha=.5)
plt.title(titles[i])
plt.xlabel("Accuracy Parameter")
plt.ylabel("Relative Error")
plt.xscale("log")
plt.legend()
plt.show()
