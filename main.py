import flet as fl

from crud import get_users
from database.init_db import init_db


def main(page:fl.Page):
    page.title="калькулятор"

    text=fl.Text("")
    def load_users():
        user=get_users()
        text.value=user[0].name
        page.update()
    page.add(
        text
    )
    load_users()

init_db()
fl.run(main)

