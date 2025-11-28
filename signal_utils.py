import numpy as np
from scipy.signal import butter, filtfilt

from collections import deque

def process_signal_buffer(signal_buffer):
    if len(signal_buffer) >= 33:  # Memastikan ada cukup data dalam buffer
        print(f"Buffer Length: {len(signal_buffer)}")
        filtered_signal = butter_bandpass_filter(list(signal_buffer), 0.67, 4.0, 30)
        signal_buffer = deque(filtered_signal, maxlen=300)  # Update buffer
    else:
        print(f"Not enough data in buffer: {len(signal_buffer)}")
    return signal_buffer

def butter_bandpass_filter(data, lowcut, highcut, fs, order=5):
    nyq = 0.5 * fs
    low = lowcut / nyq
    high = highcut / nyq
    b, a = butter(order, [low, high], btype='band')
    y = filtfilt(b, a, data)
    return y

def normalize_signal(signal):
    signal = np.array(signal)
    if signal.size == 0:
        return signal
    min_val = np.min(signal)
    max_val = np.max(signal)
    if max_val - min_val == 0:
        return signal
    return (signal - min_val) / (max_val - min_val)

def smooth_signal(signal, window_len=5):
    if len(signal) < window_len:
        return signal
    window = np.ones(window_len) / window_len
    return np.convolve(signal, window, mode='same')
