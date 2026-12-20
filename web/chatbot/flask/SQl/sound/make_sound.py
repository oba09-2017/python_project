import wave
import math
import struct
import os

def generate_coin_wav(filename="coin.wav"):
    """
    Generates a classic 2-note retro coin pickup sound (E5 to B5)
    using raw sine waves and writes directly to a standard WAV file.
    """
    sample_rate = 44100
    
    # Note 1: E5 (659.25 Hz) for 0.08 seconds
    # Note 2: B5 (987.77 Hz) for 0.25 seconds
    note1_freq, note1_dur = 659.25, 0.08
    note2_freq, note2_dur = 987.77, 0.25
    
    total_samples = int(sample_rate * (note1_dur + note2_dur))
    samples = []

    for i in range(total_samples):
        t = i / sample_rate
        if t < note1_dur:
            freq = note1_freq
            env = 1.0 - (t / note1_dur) * 0.3  # Slight sustain
        else:
            freq = note2_freq
            t2 = t - note1_dur
            env = math.exp(-t2 * 12)  # Exponential decay

        # Generate sine wave sample (-1.0 to 1.0)
        val = math.sin(2 * math.pi * freq * t) * env * 0.5
        # Convert to 16-bit signed integer (-32768 to 32767)
        packed_sample = struct.pack('h', int(val * 32767))
        samples.append(packed_sample)