import wave
import base64
import numpy as np
import matplotlib.pyplot as plt

def wav_to_base64(file_path):
    with open(file_path, 'rb') as f:
        audio_data = f.read()
    base64_data = base64.b64encode(audio_data).decode('utf-8')
    return base64_data

def plot_base64_histogram(base64_data, title):
    byte_array = np.frombuffer(base64.b64decode(base64_data), dtype=np.uint8)
    plt.hist(byte_array, bins=256, range=[0, 256], density=True, alpha=0.75)
    plt.title(title)
    plt.xlabel('Byte Value')
    plt.ylabel('Frequency')
    plt.show()

def main():
    file_path1 = str(input('Input path to WAV file: '))
    #file_path2 = '...'

    base64_data1 = wav_to_base64(file_path1)
    #base64_data2 = wav_to_base64(file_path2)

    plot_base64_histogram(base64_data1, '1st Histogram')
    #plot_base64_histogram(base64_data2, '2nd Histogram')

if __name__ == "__main__":
    main()
