import cv2
import mediapipe as mp
import numpy as np
from collections import deque
from signal_utils import butter_bandpass_filter  # Pastikan mengimpor filter bandpass

class RPPGProcessor:
    def __init__(self):
        self.mp_face = mp.solutions.face_detection
        self.face_detector = self.mp_face.FaceDetection(min_detection_confidence=0.5)
        self.signal_buffer = deque(maxlen=300)  # Buffer untuk menyimpan sinyal
        self.roi_coords = None  # Koordinat Region of Interest (ROI)

    def reset(self):
        self.signal_buffer.clear()  # Mengosongkan buffer sinyal
        self.roi_coords = None  # Mengosongkan koordinat ROI

    def process(self, frame):
        frame = cv2.flip(frame, 1)  # Membalikkan frame horizontal
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)  # Mengonversi frame ke RGB
        results = self.face_detector.process(rgb_frame)  # Mendeteksi wajah

        h, w, _ = frame.shape  # Mendapatkan ukuran frame
        if results.detections:
            # Jika wajah terdeteksi, ekstraksi bounding box wajah
            detection = results.detections[0]
            bboxC = detection.location_data.relative_bounding_box
            x1 = int(bboxC.xmin * w)
            y1 = int(bboxC.ymin * h)
            box_w = int(bboxC.width * w)
            box_h = int(bboxC.height * h)

            x2 = x1 + box_w
            y2 = y1 + box_h

            self.roi_coords = (x1, y1, x2, y2)  # Menyimpan koordinat ROI

        if self.roi_coords is not None:
            x1, y1, x2, y2 = self.roi_coords
            roi = frame[y1:y2, x1:x2]  # Menyaring ROI dari frame
            if roi.size != 0:
                # Mengekstrak saluran hijau (green channel) dari ROI wajah
                green_channel = roi[:, :, 1]
                mean_green = np.mean(green_channel)  # Menghitung rata-rata nilai hijau
                self.signal_buffer.append(mean_green)  # Menyimpan nilai rata-rata ke buffer

            # Mengecek apakah jumlah sinyal cukup panjang untuk diterapkan filter
            if len(self.signal_buffer) >= 500:  # Pastikan sinyal buffer cukup panjang
                filtered_signal = butter_bandpass_filter(list(self.signal_buffer), 0.67, 4.0, 30)  # fs=30 adalah contoh
                self.signal_buffer = deque(filtered_signal, maxlen=300)  # Update buffer dengan sinyal yang sudah difilter

            cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)  # Kotak biru untuk rPPG

        return frame, list(self.signal_buffer)
