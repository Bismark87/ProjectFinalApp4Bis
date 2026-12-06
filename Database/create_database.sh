

#!/bin/bash

set -e

echo "Creating Expense Tracker database..."

mysql -h 127.0.0.1 -P 8889 -u root -p < database/schema.sql

echo "Database created successfully."
