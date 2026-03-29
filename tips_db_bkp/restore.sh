 #!/bin/bash

#now=$(date +"%T")
#MYDATE=`date +%d-%m-%Y`
mydir='/Users/mukeshmishra/TSS/i-tips_core/openscada/tss_db_bkp_07-02-2020_11:39:21.sql'
sudo docker-compose exec -T db pg_restore -U postgres -d i_tips_core < ${mydir}i_tips_db_bkp.sql
