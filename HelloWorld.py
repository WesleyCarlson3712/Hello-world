from time import sleep
message = "H e l l o ,   W o r l d !"
delay = 0.1 
print("\n\n")
for char in message:
    sleep(delay)  
    print(char, end="", flush=True)
print("\n\n")
