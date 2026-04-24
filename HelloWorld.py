from time import sleep
message = "Hello, World!"
delay = 0.1 
for char in message:
    sleep(delay)  
    print(char, end="", flush=True)
