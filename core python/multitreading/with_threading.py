import threading
import time

def task1():
    print("task1 started")
    time.sleep(4)
    print("task1 completed")
def task2():
    print("task2 started")
    time.sleep(10)
    print("task2 completed")
t1=threading.Thread(target=task1)
t2=threading.Thread(target=task2)
t1.start()
t2.start()
t1.join()
t2.join()
print("mission accomplished")
