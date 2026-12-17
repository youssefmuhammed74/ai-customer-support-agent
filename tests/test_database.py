
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.database import Base, Customer, Order


@pytest.fixture
def db_session():

    # Create an isolated in-memory database
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False}
    )

    Base.metadata.create_all(bind=engine)

    TestingSession = sessionmaker(bind=engine)
    session = TestingSession()

    yield session

    session.close()
    engine.dispose()


def test_create_customer_and_order(db_session):

    customer = Customer(
        name="Test Customer",
        email="test@example.com"
    )

    db_session.add(customer)
    db_session.flush()

    order = Order(
        id=5001,
        customer_id=customer.id,
        status="Shipped",
        total=1200
    )

    db_session.add(order)
    db_session.commit()

    saved_order = db_session.query(Order).filter(
        Order.id == 5001
    ).first()

    assert saved_order is not None
    assert saved_order.status == "Shipped"
    assert saved_order.customer.name == "Test Customer"
