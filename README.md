# Module 4: Properly Design and Build a Solution Using Threads with Locks

---

## Objectives Assessed:

* Apply parallel and distributed computing to computational problems and analyze the scalability and efficiency of the solutions.
* Apply Python towards several contemporary programming requirements and techniques involving secure, distributed, and parallel computing.

---

## Instructions

Starting from a completely new python script

Use:

```python
import threading
# need to declare instance of threading.Lock()
```

### Python Script

Create a python script that will do the following

1. **Clear the file** - Create a function that clears a file.

2. **Append to file** - Create a function that takes an error type and error message as a parameter and appends these to a log file.

3. **"RunningApplication"** - Create a function that

   1. loops 200 times

   * a random number between 1 and 100 is generated
   * if the number is between 1 and 15:
     appends a Error Type: "Serious Error" and any error message you wish
   * otherwise if the number is between 16 and 35:
     appends a Error Type: "Warning" and any error message you wish

4. **"ProcessError"** - Create a function that reads through the log file. It appends the error message of all "Serious Errors" to SerErr.txt file. Then, after all the records are read, it calls the clear the file function for the log file.

5. **"DisplayError"** - Create a function that reads through the SerErr.txt file. It displays all the error messages read to the screen. Then, after all the records are read, it calls the clear the file function for the SerErr.txt file.

6. Create a main function that will create one "DisplayError" thread, one "ProcessError" thread, and ten "RunningApplication" threads and use a thread lock when required.

7. Add logic to end the "ProcessError" and "DisplayError" threads once all "RunningApplication" threads have ended.

---

## Sample Run

```bat
python .\main.py
RunningApplication Ended
RunningApplication Ended
A really bad thing happened
...
A really bad thing happened
RunningApplication Ended
A really bad thing happened
...
A really bad thing happened
RunningApplication Ended
RunningApplication Ended
A really bad thing happened
...
A really bad thing happened
RunningApplication Ended
A really bad thing happened
A really bad thing happened
RunningApplication Ended
A really bad thing happened
A really bad thing happened
RunningApplication Ended
RunningApplication Ended
A really bad thing happened
...
A really bad thing happened
RunningApplication Ended
DisplayError Ended
ProcessError Ended
```