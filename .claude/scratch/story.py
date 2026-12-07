import cv2,numpy as np
def rr(w,h,r,col,ch=4):
    m=np.zeros((h,w,ch),np.uint8)
    cv2.rectangle(m,(r,0),(w-r,h),col,-1);cv2.rectangle(m,(0,r),(w,h-r),col,-1)
    for x,y in [(r,r),(w-r-1,r),(r,h-r-1),(w-r-1,h-r-1)]: cv2.circle(m,(x,y),r,col,-1,cv2.LINE_AA)
    return m
S=2  # supersample
fr=rr(210*S,373*S,31*S,(10,10,10,255)); cv2.imwrite("/tmp/st_frame.png",cv2.resize(fr,(210,373),interpolation=cv2.INTER_AREA))
mk=rr(193*S,356*S,24*S,(255,255,255,255),3); cv2.imwrite("/tmp/st_mask.png",cv2.resize(mk,(193,356),interpolation=cv2.INTER_AREA))
# notch on top layer (inside screen coords of frame)
ov=np.zeros((373*S,210*S,4),np.uint8)
cv2.rectangle(ov,(77*S,15*S),(133*S,30*S),(10,10,10,255),-1)
cv2.circle(ov,(28*S,62*S),10*S,(217,111,30,255),-1,cv2.LINE_AA); cv2.circle(ov,(28*S,62*S),10*S,(255,255,255,255),2*S,cv2.LINE_AA)
cv2.imwrite("/tmp/st_top.png",cv2.resize(ov,(210,373),interpolation=cv2.INTER_AREA))
