
import cv2

from core.camera import Camera
from core.detector import MotionDetector
from core.processor import FrameProcessor
from core.audio import AudioSystem

from config.settings import CAMERA_SOURCE
from config.settings import AUDIO_SAMPLE_RATE
from config.settings import AUDIO_DURATION


def main():

    camera = Camera(CAMERA_SOURCE)

    detector = MotionDetector()

    processor = FrameProcessor(detector)

    audio = AudioSystem()

    while True:

        frame = camera.get_frame()

        if frame is None:
            break

        motion = processor.process(frame)

        if motion:

            print("Movimento detectado")

            audio.record("alert.wav",
                         AUDIO_DURATION,
                         AUDIO_SAMPLE_RATE)

            audio.play("alert.wav")

        cv2.imshow("Sertao AI", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()

    cv2.destroyAllWindows()


if __name__ == "__main__":

    main()
