import csv, time, random
import os


def time_generate():
    current = time.localtime(time.time())
    now = time.strftime("%H:%M:%S", current)
    return now

def create_csv():
    with open("sensor_data.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["time", "temperature"])


def add_data_csv():
    with open("sensor_data.csv", "a", newline="") as file:
        writer = csv.writer(file)
        i=0
        while i<5:
            now = time_generate()
            time.sleep(5)
            temp = random.uniform(1, 100)
            print(f"{now}, {round(temp, 2)}")
            writer.writerow([now, round(temp, 2)])
            i+=1

if os.path.getsize("data.csv") > 0:
    add_data_csv()
else:
    create_csv()
