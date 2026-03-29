
import sys, string, os
import time,threading
import datetime, requests



def run():
    print("Kepserver Restarted Last at" , datetime.datetime.now())
    os.startfile("C:/Users/TSS/Desktop/restartser.bat")


    threading.Timer(5400, run).start()
