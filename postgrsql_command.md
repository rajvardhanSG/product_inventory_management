🛠️ Standard PostgreSQL installation (Ubuntu)

Since you're on Ubuntu, follow this:

1️⃣ Update packages
sudo apt update
2️⃣ Install PostgreSQL + tools
sudo apt install postgresql postgresql-contrib

This installs:

PostgreSQL server
CLI tools (psql)
background service
3️⃣ Start and enable service
sudo systemctl start postgresql
sudo systemctl enable postgresql
4️⃣ Switch to postgres user
sudo -i -u postgres
5️⃣ Open PostgreSQL shell
psql
6️⃣ Create a database + user

Inside psql:

CREATE DATABASE inventory_db;

CREATE USER inventory_user WITH PASSWORD 'strongpassword';

ALTER ROLE inventory_user SET client_encoding TO 'utf8';
ALTER ROLE inventory_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE inventory_user SET timezone TO 'UTC';

GRANT ALL PRIVILEGES ON DATABASE inventory_db TO inventory_user;

Exit:

\q