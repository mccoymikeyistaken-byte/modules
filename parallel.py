import threading
from concurrent.futures import ThreadPoolExecutor

# Helps parallel execution

def task(x):
    print(f"Processing {x}")

with ThreadPoolExecutor(max_workers=5) as executor:
    for i in range(10):
        executor.submit(task,i)

# executor.submit - adds task to queue,worker thread executes it

# Race Conditions

# As threads share memory,two threads might access on resource simultaneously leading to race condition

counter = 0

def add():
    global counter
    for i in range(1000):
       counter+=1

threads = []

for i in range(10):
    t = threading.Thread(target=add)
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print(counter)

# Locks ar eused to prevent race conditions

# A lock ensures only one thread can access something at a time

# with lock
#  counter+=1

# GIL : Global Interpreter Lock


# Python threads are OS threads,but with a special rule imposed by the python interpreter
# Python asks OS for thread,OS schedules like normal thread,but python's main interpreter adds something called GIL
# GIL enforces only one thread at a time can execute python bytecode inside the interpreter
# So even if we start multiple threads,interpreter does this
# Thread 1 runs Python code
# pause
# Thread 2 runs Python code
# pause
# Thread 3 runs Python code

# Its nothing but thread/context switching
