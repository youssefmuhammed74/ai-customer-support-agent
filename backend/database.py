from sqlalchemy import create_engine , Column ,Integer , String , Float , ForeignKey
from sqlalchemy.orm import declarative_base , sessionmaker , relationship


DATABASE_URL = 'sqlite:///./data/customer_support.db'

engine = create_engine(
    DATABASE_URL ,
    connect_args={'check_same_thread': False}
)


Base = declarative_base()


SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

class Customer(Base):

    __tablename__ = 'customers'

    id = Column(Integer , primary_key=True , index=True)
    name = Column(String , nullable=False)
    email = Column(String , unique=True , nullable=False)

    orders = relationship('Order',back_populates='customer')


class Order(Base):

    __tablename__ = 'orders'

    id = Column(Integer, primary_key= True , index=True)
    customer_id = Column(Integer , ForeignKey('customers.id'))
    status = Column(String , nullable=False)
    total = Column(Float , nullable=False)

    customer = relationship('Customer',back_populates='orders')

def create_database():
    
    Base.metadata.create_all(bind=engine)