from  database.db import Sessionlocal
from database.models import User


def get_users():
    with Sessionlocal() as session:
        return session.query(User).all()