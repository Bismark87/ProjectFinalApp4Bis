

#!/bin/bash

echo "EXPENSE TRACKER DATABASE SETUP"

echo "1. Create database"
echo "2. Delete database"
echo "3. Exit"

read -p "Choose an option: " choice

if [ "$choice" = "1" ]; then

    mysql -u root -p < sql/create_database.sql

    echo "Database created."

elif [ "$choice" = "2" ]; then

    echo "WARNING: This will delete all expense data."

    read -p "Are you sure? (yes/no): " answer

    if [ "$answer" = "yes" ]; then

        mysql -u root -p < sql/drop_database.sql

        echo "Database deleted."

    else

        echo "Database was not deleted."

    fi

else

    echo "Goodbye."

fi