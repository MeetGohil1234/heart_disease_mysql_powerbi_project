# MySQL Workbench Setup

## A. Create connection
1. Open MySQL Workbench
2. Click **+** next to MySQL Connections
3. Connection Name: `local-mysql`
4. Hostname: `127.0.0.1`
5. Port: `3306`
6. Username: `root`
7. Click **Store in Vault** or enter password when prompted
8. Test Connection

## B. Create schema and tables
Open `sql/01_create_database.sql` and run it.

## C. Load CSV into table
There are 2 ways:

### Method 1 - Workbench import wizard
- Right-click schema `heart_disease_dw`
- Table Data Import Wizard
- Select `data/heart.csv`
- Import into `heart_data`

### Method 2 - SQL script
Run `sql/02_load_data.sql`
This requires LOCAL INFILE enabled.

## D. Verify import
Run:
```sql
USE heart_disease_dw;
SELECT COUNT(*) FROM heart_data;
SELECT * FROM heart_data LIMIT 5;
```
