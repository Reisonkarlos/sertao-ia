import cv2

class Camera:
	def __init__(self, source=0):
		self.source = source
		self.cap = cv2.VideoCapture(self.source)
		if not self.cap.isOpened():
			raise Exception("Não foi possivel conectar à câmera")
	def gat_frame(self):
		ret, frame = self.cap.read()

		if not ret:
			return None

		return frame
	def release(self):
		self.cap.release()
