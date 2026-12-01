import sqlite3, pandas as pd


connection = sqlite3.connect("careplus_raw.db")

connection.executescript("""CREATE TABLE IF NOT EXISTS bills (
                bill_id int,
                bill_date date not null,
                customer_id varchar(10) REFERENCES customers (customer_id),
                medicine_id varchar(10) REFERENCES medicines (medicine_id),
                quantity int,
                unit_price float,
                amount float,
                payment_mode varchar(20)
            );
            create table if not exists customers(
            );
           """
            )

bills_df = pd.read_csv("bills.csv")

bills_df.to_sql("bills", connection, if_exists="append", index=False)



bills_df=  pd.read_sql_query("select * from bills", connection)


def q(title, sql_query, conn=connection):
    print(title)
    df = pd.read_sql(sql_query, conn)
    print(df.head(10).to_string(index=False))
    return df

bills_df = q("Bills Data:", "select * from bills")
bills_df = q("filetered Data:", "select * from bills where amount > 3000")