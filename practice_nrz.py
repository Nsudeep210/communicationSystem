# -*- coding: utf-8 -*-
"""
Created on Mon Feb 16 21:20:24 2026

@author: Dell
"""

import numpy as np
import matplotlib.pyplot as plt

# Parameters
Rb = 1000 #Bit rate
Fs = 20000 # Sampling rate
Tb = 1/Rb #Bit period
Ns = int(Fs/Rb) #No. of samples per bit
Nbits = 1000 #No. of bits
SNR_dB = np.arange(-2,11,1) #SNR

# Transmitter
bits = np.random.randint(0, 2, Nbits)#Bit stream generation
symbols = 2*bits - 1   # NRZ: 0→-1, 1→+1 , conversion to NRZ line encoding

# Upsampling
tx_signal = np.repeat(symbols, Ns)# Symbols recreated Ns no. of times.
noise=[]
# Channel
signal_power = np.mean(tx_signal**2)#Average of the signal
noise_power = signal_power / (10**(SNR_dB/10))# Noise power level of signal with SNR
for i in range (len(SNR_dB)-1):
    noise.append(np.sqrt(noise_power[i]) * np.random.randn(len(tx_signal)))#Generating noise signal

rx_signal = []
for i in range(len(SNR_dB)-1):
    #print(i)
    rx_signal.append(tx_signal + noise[i])# adding noise

# Receiver
rx_samples=[]
detected_bits=[]
BER=[]
for i in range (len(SNR_dB)-1):
    rx_samples.append(rx_signal[i][Ns//2::Ns]) #Sample the rx signal the middle of the symbol
    detected_bits.append((rx_samples[i] > 0).astype(int))
    # BER
    BER.append(np.mean(bits != detected_bits))
plt.plot(BER)
#plt.plot(tx_signal)
#plt. plot(noise)
plt.xlabel('power')
plt.ylabel('samples')
plt.title('power')
#Hi
#print("BER =", BER)
