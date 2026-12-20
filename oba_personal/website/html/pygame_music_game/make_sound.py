import os
import wave
import struct
import math

# Get the exact folder where this script is saved
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SOUNDS_DIR = os.path.join(BASE_DIR, "sounds")

# Ensure the 'sounds' directory exists in your folder
os.makedirs(SOUNDS_DIR, exist_ok=True)

# Full path for the target sound file
filename = os.path.join(SOUNDS_DIR, "coin_collect.wav")

sample_rate = 22050
duration1 = 0.08
duration2 = 0.15
freq1 = 987.77   # B5 note
freq2 = 1318.51  # E6 note

frames = bytearray()

# Generate First Tone (Coin "Ding" part 1)
for i in range(int(sample_rate * duration1)):
    t = i / sample_rate
    envelope = 1.0 - (i / (sample_rate * duration1))  # Fade out
    val = int(32767 * 0.5 * envelope * math.sin(2 * math.pi * freq1 * t))
    frames += struct.pack('<h', val)
    
# Generate Second Tone (Coin "Ding" part 2 - higher pitch)
for i in range(int(sample_rate * duration2)):
    t = i / sample_rate
    envelope = 1.0 - (i / (sample_rate * duration2))  # Fade out
    val = int(32767 * 0.7 * envelope * math.sin(2 * math.pi * freq2 * t))
    frames += struct.pack('<h', val)
    
# Write the data into a valid .wav file
with wave.open(filename, 'w') as wav_file:
    wav_file.setnchannels(1)      # Mono
    wav_file.setsampwidth(2)     # 16-bit
    wav_file.setframerate(sample_rate)
    wav_file.writeframes(frames)
    
print(f"Success! Created your coin sound at:\n{filename}")