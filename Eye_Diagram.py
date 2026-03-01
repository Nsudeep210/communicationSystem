# -*- coding: utf-8 -*-
"""
Created on Thu Feb 19 10:34:01 2026

@author: Dell
"""

#eye diagram
import numpy as np
import matplotlib.pyplot as plt

def plot_eye(signal,Ns):
    span=2*Ns;#2 bits to be taken for eye diagram
    segments=len(signal)//span#Divide the signal into segments of 2*Ns lengths
    
    plt.figure()
    for i in range (segments-1):
        start=i*span
        end=start+span
        plt.plot(signal[start:end],color='blue',alpha=0.3)
        
    plt.title('Eye_Diagram')
    plt.xlabel('Sampling Index')
    plt.ylabel('Amplitude')
    plt.grid(True)
    plt.show()
    """Try with different values of Ns from 2 to 20
    Use .tolist() function to change a numpy array to list
    color instead of colour
    directly using rx_signal[0], numpy arrays also work
    """