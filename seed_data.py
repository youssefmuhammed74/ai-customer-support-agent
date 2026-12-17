from backend.database import (
    create_database,
    SessionLocal,
    Customer,
    Order
)


create_database()

db=SessionLocal()

try:
    if db.query(Customer).first():
        print('Sample Data Already Exists.')

    else:

        customer1= Customer(
            name = "ahmed ali" ,
            email = 'ahmed@test.com'
        )

        customer2= Customer(
            name ='sara mohamed' ,
            email='sara@test.com'
        )
        db.add_all([customer1,customer2])
        db.flush()

        order1=Order(
            id=1025 ,
            customer_id = customer1.id ,
            status = "Shipped",
            total = 1500
        )

        order2=Order(
            id=1026 ,
            customer_id = customer2.id ,
            status = "Processing",
            total = 900
        )
        db.add_all([order1,order2])
        db.commit()
        print("Database created successfully!")
finally:
    db.close()