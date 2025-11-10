#!/bin/bash

function log_info ()
{
        DATE_N=`date "+%Y-%m-%d %H:%M:%S"`
        LOG_MSG="${DATE_N} $@"
        echo "${LOG_MSG}"
}

log_info "studypy Container Begin"

if [[ "${ENABLE_DEBUG}" == "true" ]]; then
    touch /tmp/debug
fi

cd /app

python3 src/studypy/app/rest_app.py

while true
do
    if [ -f /tmp/debug ]; then
        sleep 5
    else
        break
    fi
done

log_info "studypy Container End"
