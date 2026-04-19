class FrameProcessor:

	def __init__(self, detctor):

		self.detector = detector

	def process(self, frame):

		motion = self.detector.detect(frame)

		return motion
