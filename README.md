# sql-fmt
Format SQL queries with keyword uppercasing and indentation. Zero dependencies.
## Usage
```
echo "select id,name from users where age > 21 order by name" | python3 sql_fmt.py
python3 sql_fmt.py query.sql
```
