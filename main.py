from pyscript import *
import numpy as np
import logging
logging.getLogger("matplotlib").setLevel(logging.ERROR)
import matplotlib.pyplot as plt
#consulted AI because I could not understand how to link input to the graph

days = (["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
attendance = np.array([0, 0, 0, 0, 0])

def update_graph(e=None):
    day = document.getElementById("day").value
    absentees = document.getElementById("absentees").value.strip()

    if absentees == "":
        display("Please enter a value", target="output")
        return
    elif not absentees.isdigit():
        display("Whole numbers only", target="output")    
        return
    
    absentees = int(absentees)

    if absentees < 0:
        display("Absences cannot be negative", target="output", append=False)
        return

    index = days.index(day)
    attendance[index] = absentees


    plt.clf()
    plt.plot(days, attendance, marker='o')
    plt.title("Weekly Attendance (Absences)")
    plt.xlabel("Day")
    plt.ylabel("Number of Absences")
    plt.grid(True)

  
    display(plt, target="output", append=False)