 #!/bin/bash

now=$(date +"%d-%m-%Y")
#MYDATE=`date +%d-%m-%Y`

mydir=${PWD}'/tips_db_bkp/'

sudo docker-compose exec db pg_dump i_tips_core > ${mydir}i_tips_db_bkp_${now}.dump

    