import psutil

def check_cpu_threshold():
    cpu_threshold = int(input("enter the cpu threshold: "))

    current_cpu = day = psutil.cpu_percent(interval=1)

    if current_cpu > cpu_threshold:
        print("cpu alert email sent...")
  

    else:
        print("cpu in safe state")

check_cpu_threshold()