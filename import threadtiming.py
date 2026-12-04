import threading
import time
def download(file):
    print("Downloading", file)
    time.sleep(2)
    print(file, "Downloaded")
t1 = threading.Thread(target=download, args=("File1",))
t2 = threading.Thread(target=download, args=("File2",))
t3 = threading.Thread(target=download, args=("File3",))
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
print("All downloads completed")
import threading
def studying():
    print("I am studying")
def execersing():
    print("I am execersing")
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
