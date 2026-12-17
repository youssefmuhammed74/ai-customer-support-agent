from sqlalchemy.sql.util import find_left_clause_that_matches_given
from langchain.tools import tool
from backend.database import SessionLocal ,Order ,Customer



@tool
def get_order_status(order_id: int) ->str:
    """
        Get the current status of a customer order using its order ID.

        Args:
        order_id: The unique ID of the order.

    """
    db = SessionLocal()
    
    try:
        order = db.query(Order).filter (
            Order.id == order_id
        ).first()

        if order is None:
            return f'Order {order_id} was not found.'

        customer = db.query(Customer).filter(
            Customer.id == order.customer_id
        ).first()

        return (
            f'Order ID : {order.id}\n'
            f'Customer : {customer.name}\n'
            f'Status : {order.status}\n'
            f'Total :{order.total}\n'
        )

    except Exception as error :
        return f'Datbase error: {str(error)}'

    finally:
        db.close()