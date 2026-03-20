import mysql.connector

conn = mysql.connector.connect(
    user="root",
    password="9337019202",
    host="localhost",
    port=3306
)

if conn.is_connected():
    print("connected")

cur = conn.cursor()

print("\ndatabases:")
cur.execute("show databases")
for db in cur.fetchall():
    print(db[0])

cur.execute("use giet")

print("\ntables in giet:")
cur.execute("show tables")
for table in cur.fetchall():
    print(table[0])


def run_query(title, query):
    print(f"\nquery {title}")
    try:
        cur.execute(query)
        result = cur.fetchall()
        for row in result:
            print(row)
    except Exception as e:
        print("error:", e)


run_query("1", "select * from emp")
run_query("2", "select name from emp")
run_query("3", "select name, address from emp")
run_query("4", "select roll, salary from emp")
run_query("5", "select * from emp where name='aman'")
run_query("6", "select * from emp where address='delhi'")
run_query("7", "select * from emp where gender='male'")
run_query("8", "select * from emp where designation='doctor'")
run_query("9", "select * from emp where salary=15000")
run_query("10", "select * from emp where salary > 20000")
run_query("11", "select * from emp where gender='male' and salary > 20000")
run_query("12", "select * from emp where gender='female' or address='raipur'")
run_query("13", "select * from emp where name like 'a%'")
run_query("14", "select * from emp where name like '%h'")
run_query("15", "select * from emp where address like '%pur%'")
run_query("16", "select * from emp order by name asc")
run_query("17", "select * from emp order by salary desc")
run_query("18", "select count(*) from emp")
run_query("19", "select count(*) from emp where gender='male'")
run_query("20", "select * from emp where salary < 30000")

cur.close()
conn.close()
print("\nconnection closed")