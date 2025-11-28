import cv2

def start_video_capture(camera_index=0, width=640, height=480):
    cap = cv2.VideoCapture(camera_index)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    return cap

def release_video_capture(cap):
    if cap is not None:
        cap.release()
        cv2.destroyAllWindows()
