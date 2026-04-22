import time

# Ask user for starting number
count = int(input("Enter the number to start countdown: "))

time_left = 30

# Countdown using while loop
while count > 0:
    print(count)
    time.sleep(1)  # wait for 1 second 
    count -= 1

print("Time's up!")