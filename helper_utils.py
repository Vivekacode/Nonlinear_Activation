import torch
import matplotlib.pyplot as plt
from IPython.display import clear_output
import time
def plotdata(Brainweakness,Age,normalize=True):
    
    plt.figure(figsize =(8,6))
    plt.plot(Brainweakness.numpy(),Age.numpy(),color="pink",marker='o',linestyle="none",label ="")
    if normalize:
        
        plt.title("")
        plt.xlabel("Brain")
        plt.ylabel("Age")
        plt.grid(True)
        plt.show()
    
    else:
        
        # Set the plot title for un-normalized data
        plt.title('Brain_Strength Changes (Brainweakness & Age)')
        # Set the x-axis label for un-normalized data
        plt.xlabel('Brainweakness')
        # Set the y-axis label for un-normalized data
        plt.ylabel('Age')
        # Display the legend
        plt.legend()
        # Add a grid to the plot
        plt.grid(True)
        # Show the plot
        plt.show()
    