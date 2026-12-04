import threading
def singing():
    print("I am singing")
def typing():
    print("I am typing")
def playing():
    print("I am playing")
t1 = threading.Thread(target=singing)
t2 = threading.Thread(target=typing)
t3 = threading.Thread(target=playing)
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
print("All tasks completed")
