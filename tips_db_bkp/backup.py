import os
import subprocess
import datetime
import urllib3
import time,threading
from datetime import timedelta,date
from django.utils import timezone
from dateutil.relativedelta import relativedelta

import gzip
import shutil
import boto3
from botocore.exceptions import NoCredentialsError


def run():
    ACCESS_KEY = 'AKIA5X7OZC7VRDANHHM5'
    SECRET_KEY = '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'

    dir_list =os.listdir('tips_db_bkp')

    today_date = date.today().strftime("%d-%m-%Y")
    six_months_date = date.today() - relativedelta(months=+6)
    six_months_date = six_months_date.strftime("%d-%m-%Y")
    current_dir = os.getcwd()
    
    if dir_list:
        for lst in dir_list:
            sliced_itm =lst[14:24]

            if sliced_itm == six_months_date:
                with open(current_dir+"/tips_db_bkp/i_tips_db_bkp_"+today_date+".dump", 'rb') as f_in:
                    with gzip.open(current_dir+'/tips_db_bkp/i_tips_db_bkp_'+today_date+'.gz', 'wb') as f_out:
                        shutil.copyfileobj(f_in, f_out)

                s3 = boto3.client('s3', aws_access_key_id=ACCESS_KEY,
                                aws_secret_access_key=SECRET_KEY)

                try:
                    s3.upload_file(current_dir+'/tips_db_bkp/i_tips_db_bkp_'+today_date+'.gz', 'ekipl-tips', str(today_date)+'.dump')
                    print("Upload Successful")
                    return True
                except FileNotFoundError:
                    print("The file was not found")
                    return False
                except NoCredentialsError:
                    print("Credentials not available")
                    return False
            else:
                print("False")
    else:
        subprocess.call(current_dir+"/db_bkup.sh", shell=True)


    threading.Timer(300, run).start()
    
if __name__ == "__main__":
    run()

