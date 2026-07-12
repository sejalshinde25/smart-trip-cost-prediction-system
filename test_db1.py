import psycopg2

connection = psycopg2.connect(

    host="localhost",

    database="trip_prediction_db",

    user="postgres",

    password="admin",

    port="5432"

)

print("Database Connected Successfully")

connection.close()