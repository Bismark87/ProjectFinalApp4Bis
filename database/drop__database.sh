

#!/bin/bash

echo "WARNING: This will delete the Expense Tracker database."

read -p "Are you sure? (y/n): " answer

if [ "$answer" = "y" ]; then

    mysql -h 127.0.0.1 -P 8889 -u root -p \
    -e "DROP DATABASE IF EXISTS expense_tracker;"

    echo "Database deleted."

else

    echo "Cancelled."

fi