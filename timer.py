import winsound
import time
def bee_alarm():
    for repeats in range(7):
     winsound.Beep(3000,5000)
     #winsound.Beep(2000,3000)
hours =0
minutes =0
seconds =0
time_duration =int(input("enter the duration in seconds"))
for i in range(time_duration):
   print("\n"*10)
   seconds+=1
   if seconds ==60 :
      seconds=0
      minutes +=1
   if minutes == 60 :
      minutes=0
      seconds =0
      hours+=1
   print(str(hours) + ':'+ str(minutes)+':'+str(seconds) ,time.sleep(1))
if __name__== '__main__':
   bee_alarm()
    
 