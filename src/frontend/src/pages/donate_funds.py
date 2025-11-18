import flet as ft
import os
from components.layout import Layout

# Constants
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
ASSETS_UI = os.path.join(ASSETS_DIR, "ui")

def DonateFundsPage(page: ft.Page) -> ft.View:
    return Layout(
        page=page,
        route="/donation/funds",
        children=[]
    )