

#!/bin/bash

set -e

if [ "$1" = "install" ]; then

    pipenv install

elif [ "$1" = "run" ]; then

    pipenv run python -m src.main

elif [ "$1" = "create-db" ]; then

    bash database/create_database.sh

elif [ "$1" = "drop-db" ]; then

    bash database/drop_database.sh

else

    echo "Available commands:"
    echo "./build.sh install"
    echo "./build.sh run"
    echo "./build.sh create-db"
    echo "./build.sh drop-db"

fi