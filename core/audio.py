import sounddevice as sd
from scipy.io.wavfile import write, read

class AudioSystem:

    def record(self, filename, duration, samplerate):

        print("Gravando áudio...")

        audio = sd.rec(int(duration * samplerate),
                       samplerate=samplerate,
                       channels=1)

        sd.wait()

        write(filename, samplerate, audio)

        print("Áudio salvo:", filename)

    def play(self, filename):

        samplerate, data = read(filename)

        print("Reproduzindo áudio...")

        sd.play(data, samplerate)

        sd.wait()
