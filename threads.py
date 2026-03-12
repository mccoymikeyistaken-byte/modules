#smaller unit of pexecution inside process
# Think of a program like a restaurant kitchen:

# Process → the kitchen
# Threads → chefs working at the same time

# process doesn't share memory whereas threads do
# faster in exe and ez communication
# Majorly I/o tasks or API calls,Network Requests
 
import threading

def hello():
    print(f"Hey user! I'm a thread")

def worker():
    print(f"I'm a thread under exe")

def scan(port):
    print(f"Scanning port {port}")

# Sometimes you want the main program to wait until threads finish.
# then use t.join()

# t = threading.Thread(target=scan,args=(443,))
# t.start()
# t.join()

# # Order may differ
# for i in range(5):
#     t = threading.Thread(target=worker)
#     t.start()

threads = []

for i in range(10):
    t = threading.Thread(target=worker)
    t.start()
    threads.append(t)

# t = threading.Thread(target=hello)
# t.start()