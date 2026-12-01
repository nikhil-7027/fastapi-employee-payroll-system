from database import engine 

try: 
    connection = engine.connect()
    print('WORKING')
    connection.close()
except Exception as e:
    print('NOT WORKING')