import datetime
import os
from sqlalchemy import create_engine, Column, Integer, String, Date, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

DB_FILENAME = "inventory.db"
Base = declarative_base()

class InventoryItem(Base):
    __tablename__ = "inventory_items"

    id = Column(Integer, primary_key=True)
    medicine_name = Column(String, nullable=False)
    batch_number = Column(String, nullable=False)
    expiry_date = Column(Date, nullable=False)
    quantity = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "medicine_name": self.medicine_name,
            "batch_number": self.batch_number,
            "expiry_date": self.expiry_date.isoformat(),
            "quantity": self.quantity,
        }


def get_database_url(path=None):
    path = path or os.path.join(os.path.dirname(__file__), DB_FILENAME)
    return f"sqlite:///{os.path.abspath(path)}"


def init_db(path=None):
    engine = create_engine(get_database_url(path), connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine)


def parse_date(value):
    if isinstance(value, datetime.date):
        return value
    text = str(value).strip()
    for fmt in ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%m/%Y", "%m-%Y", "%d.%m.%Y", "%Y/%m/%d"]:
        try:
            return datetime.datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Unable to parse expiry date: {value}")

session_factory = init_db()


def add_stock(medicine_name: str, batch_number: str, expiry_date, quantity: int = 1):
    if not medicine_name or not batch_number or not expiry_date or quantity <= 0:
        raise ValueError("Medicine name, batch number, expiry date, and positive quantity are required.")

    expiry = parse_date(expiry_date)
    session = session_factory()
    item = (
        session.query(InventoryItem)
        .filter_by(medicine_name=medicine_name.strip(), batch_number=batch_number.strip())
        .first()
    )

    if item:
        item.quantity += quantity
        item.expiry_date = expiry
    else:
        item = InventoryItem(
            medicine_name=medicine_name.strip(),
            batch_number=batch_number.strip(),
            expiry_date=expiry,
            quantity=quantity,
        )
        session.add(item)

    session.commit()
    session.close()
    return item


def get_current_inventory():
    session = session_factory()
    items = session.query(InventoryItem).order_by(InventoryItem.expiry_date, InventoryItem.medicine_name).all()
    result = [item.to_dict() for item in items]
    session.close()
    return result


def get_expiring_items(days: int = 30):
    threshold = datetime.date.today() + datetime.timedelta(days=days)
    session = session_factory()
    items = (
        session.query(InventoryItem)
        .filter(InventoryItem.expiry_date <= threshold)
        .order_by(InventoryItem.expiry_date)
        .all()
    )
    result = [item.to_dict() for item in items]
    session.close()
    return result


def get_low_stock(threshold: int = 5):
    session = session_factory()
    items = session.query(InventoryItem).filter(InventoryItem.quantity <= threshold).all()
    result = [item.to_dict() for item in items]
    session.close()
    return result
