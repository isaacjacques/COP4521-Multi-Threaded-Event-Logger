"""
Name: Isaac Jacques
Date: 2025-09-21
Assignment: Module4 Properly Design and Build a Solution Using Threads with Locks
Due Date: 2025-09-21
About this project: Simulates a multi-threaded application that logs errors, processes serious errors, and displays them, using thread locks for safety
Assumptions:
All work below was performed by Isaac Jacques
"""
import threading
import random
import time
import os

LOG_FILE = "app.log"
SER_FILE = "SerErr.txt"

log_lock = threading.Lock()
ser_lock = threading.Lock()

event_done = threading.Event()

def clear_file(path):
    with open(path, "w", encoding="utf-8"):
        pass


def append_to_log(err_type, msg):
    line = f'Error Type: "{err_type}" | Message: {msg}\n'
    with log_lock:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line)


def file_empty(path):
    try:
        return os.path.getsize(path) == 0
    except FileNotFoundError:
        return True

def RunningApplication(idx):
    for _ in range(200):
        n = random.randint(1, 100)
        if 1 <= n <= 15:
            append_to_log("Serious Error", "A really bad thing happened")
        elif 16 <= n <= 35:
            append_to_log("Warning", "A kinda bad thing happened, nothing super serious, but like take note")
        time.sleep(0.001)

    print("RunningApplication Ended")


def ProcessError():
    while True:

        with log_lock:
            if not os.path.exists(LOG_FILE):
                open(LOG_FILE, "a", encoding="utf-8").close()
            with open(LOG_FILE, "r", encoding="utf-8") as f:
                lines = f.readlines()
            clear_file(LOG_FILE)

        serious = []
        for line in lines:
            #Error Type: "Serious Error" | Message: example message
            #parse only the message
            if 'Error Type: "Serious Error"' in line:
                
                parts = line.split("| Message:", 1)
                msg = parts[1].strip() if len(parts) == 2 else line.strip()
                serious.append(msg)

        if serious:
            with ser_lock:
                with open(SER_FILE, "a", encoding="utf-8") as f:
                    for s in serious:
                        f.write(s + "\n")

        if event_done.is_set() and not lines and file_empty(LOG_FILE):
            break

        if not lines:
            time.sleep(0.01)

    print("ProcessError Ended")


def DisplayError():
    while True:
        with ser_lock:
            if not os.path.exists(SER_FILE):
                open(SER_FILE, "a", encoding="utf-8").close()
            with open(SER_FILE, "r", encoding="utf-8") as f:
                lines = f.readlines()
            clear_file(SER_FILE)

        for line in lines:
            msg = line.rstrip("\n")
            if msg:
                print(msg)

        if event_done.is_set() and not lines and file_empty(SER_FILE):
            break

        if not lines:
            time.sleep(0.01)

    print("DisplayError Ended")

def main():
    # clear files
    clear_file(LOG_FILE)
    clear_file(SER_FILE)

    # initialize threads
    t_display = threading.Thread(target=DisplayError, name="DisplayError")
    t_process = threading.Thread(target=ProcessError, name="ProcessError")
    producers = [
        threading.Thread(target=RunningApplication, args=(i,), name=f"RunningApplication-{i}")
        for i in range(10)
    ]

    # start consuming threads first
    t_display.start()
    t_process.start()

    #start producer threads
    for t in producers:
        t.start()

    # wait here for all producer threads to finish
    for t in producers:
        t.join()

    # trigger end event
    event_done.set()

    # handle remaining data and finish
    t_process.join()
    t_display.join()


if __name__ == "__main__":
    main()