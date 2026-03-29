import os
import subprocess
import time,threading

def run():
#     os.system("'bash -c \"sudo docker-compose exec db pg_dump i_tips_core > tss_db_bkp1.sql ; exec bash\"'")
# #os.popen("sudo -S %s"%(command), 'w')
    print("start restore")
    subprocess.call("/Users/mukeshmishra/TSS/i-tips_core/openscada/restore.sh", shell=True)
    print("end restore")

    
    
    threading.Timer(10, run).start()
    
if __name__ == "__main__":
    run()