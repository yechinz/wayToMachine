import cv2 as cv
import numpy as np

#
# cap  = cv.VideoCapture(0)
# ret,frame = cap.read()
# if not ret:
#     print('cannot open camera')
#     exit()
# while True:
#     ret,frame = cap.read()
#     r = cv.cvtColor(frame,cv.COLOR_BGR2BGRA)
#     cv.imshow('frame',r)
#     if cv.waitKey(1) & 0xFF == ord('1'):
#         break
# cap.release()
# cv.destroyAllWindows()


# 播放视频文件
# cap =cv.VideoCapture(f'../vid/fly.mp4')
# ret,frame =cap.read()
# if not ret:
#     print('cannot read')
#     exit()
# while cap.isOpened():
#     ret,frame =cap.read()
#     cv.namedWindow('frame',cv.WINDOW_NORMAL)
#     cv.resizeWindow('frame',(900,500))
#     cv.imshow('frame',frame)
#     if cv.waitKey(1) & 0xFF == ord('1'):
#         break
# cap.release()
# cv.destroyAllWindows()


# # 保存视频
# cap = cv.VideoCapture(f'../vid/fly.mp4')
#
# # 定义编码器
# fourcc = cv.VideoWriter_fourcc(*'MJPG')
# out = cv.VideoWriter('output.avi', fourcc, 20.0, (640, 480))
#
# while cap.isOpened():
#     ret, frame = cap.read()
#     frame = cv.resize(frame, (640, 480))
#     out.write(frame)
#     cv.imshow('frame', frame)
#     if cv.waitKey(1) & 0xFF == ord('1'):
#         break
# cap.release()
# out.release()
# cv.destroyAllWindows()

# 保存视频
cap =cv.VideoCapture(f'../vid/fly.mp4')
fourcc = cv.VideoWriter_fourcc(*'MJPG')
out = cv.VideoWriter('output.avi',fourcc,20.0,(500,400))
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv.resize(frame,(500,400))
    out.write(frame)
    if cv.waitKey(1) & 0xFF == ord('1'):
        break
cap.release()
out.release()
cv.destroyAllWindows()