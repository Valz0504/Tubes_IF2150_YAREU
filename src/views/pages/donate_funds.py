import flet as ft
import os
from components.footer_black import Footer_black

# Constants
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
ASSETS_UI = os.path.join(ASSETS_DIR, "ui")
FONT_SFPRO_PATH = os.path.join(ASSETS_DIR, "fonts", "SF-Pro-Display-Regular.otf")

LOGO_PATH = os.path.join(ASSETS_UI, "logo.png")
HERO_CURVE = os.path.join(ASSETS_UI, "hero_curve.png")

def DonateFundsPage(page: ft.Page) -> ft.View:
    

    # Header with back button and title
    header_section = ft.Container(
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Container(
                    content=ft.IconButton(
                        icon=ft.Icons.ARROW_BACK,
                        icon_size=50,
                        icon_color="#FFFFFF",
                        on_click=lambda e: page.go("/"),
                    ),
                    padding=ft.padding.only(left=50, top=50),
                ),
                ft.Container(
                    content=ft.Text(
                        "Donate Funds",
                        size=50,
                        weight="bold",
                        color="#FFFFFF",
                        font_family="SFPro",
                    ),
                    padding=ft.padding.only(right=50, top=50),
                ),
            ],
        ),
        padding=ft.padding.only(top=20, bottom=100),
    )
    
    def info_card(title, children):
        return ft.Container(
            bgcolor="#F6F6F6",
            border_radius=50,
            padding=ft.padding.all(32),
            content=ft.Column(
                controls=[
                    ft.Text(
                        title,
                        size=22,
                        weight=ft.FontWeight.W_700,
                        color="#1A1A1A",
                        font_family="SFPro",
                    ),
                    *children,
                ],
                spacing=24,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            ),
        )

    selected = ft.Ref()
    selected.current = "Gopay"
    chipRefs = []

    def refreshChip():
        for label, chipRef, tRef in chipRefs:
            is_selected = selected.current == label
            if chipRef.current:
                chipRef.current.bgcolor = "#1A1A1A" if is_selected else "#FFFFFF"
                chipRef.current.border = ft.border.all(1, "#1A1A1A")
                chipRef.current.update()
            if tRef.current:
                tRef.current.color = "#FFFFFF" if is_selected else "#1A1A1A"
                tRef.current.update()

    def chip(label):
        containerRef = ft.Ref()
        textRef = ft.Ref()
        chipRefs.append((label, containerRef, textRef))

        def handleChip(e):
            selected.current = label
            refreshChip()

        return ft.Container(
            ref=containerRef,
            on_click=handleChip,
            padding=ft.padding.symmetric(horizontal=18, vertical=10),
            border_radius=25,
            bgcolor="#1A1A1A" if selected.current == label else "#FFFFFF",
            border=ft.border.all(1, "#1A1A1A"),
            content=ft.Text(
                ref=textRef,
                value=label,
                size=14,
                weight=ft.FontWeight.W_600,
                color="#FFFFFF" if selected.current == label else "#1A1A1A",
            ),
            ink=True,
        )

    main_section = ft.Container(
        content=ft.ResponsiveRow(
            columns=12,
            spacing=30,
            controls=[
                ft.Container(
                    col={"xs": 12, "md": 6},
                    content=ft.Column(
                        controls=[
                            info_card(
                                "01 General Information",
                                [
                                    ft.Text(
                                        "Name*",
                                        size=14,
                                        weight=ft.FontWeight.W_500,
                                        color="#000000",
                                    ),
                                    ft.TextField(
                                        hint_text="Full name",
                                        bgcolor="#FFFFFF",
                                        border_radius=25,
                                        border_color="#D9D9D9",
                                        text_style=ft.TextStyle(color="#000000"),
                                    ),
                                    ft.Text(
                                        "Enter Contact Info",
                                        size=14,
                                        weight=ft.FontWeight.W_500,
                                        color="#000000",
                                    ),
                                    ft.Row(
                                        controls=[
                                            ft.TextField(
                                                label="Email*",
                                                bgcolor="#FFFFFF",
                                                border_radius=25,
                                                border_color="#D9D9D9",
                                                text_style=ft.TextStyle(color="#000000"),
                                                expand=True,
                                            ),
                                            ft.Container(width=16),
                                            ft.TextField(
                                                label="Phone number*",
                                                bgcolor="#FFFFFF",
                                                border_radius=25,
                                                border_color="#D9D9D9",
                                                text_style=ft.TextStyle(color="#000000"),
                                                expand=True,
                                            ),
                                        ],
                                        spacing=0,
                                    ),
                                ],
                            ),
                            info_card(
                                "02 Donation Details",
                                [
                                    ft.TextField(
                                        label="Amount*",
                                        prefix_text="IDR ",
                                        bgcolor="#FFFFFF",
                                        border_radius=25,
                                        border_color="#D9D9D9",
                                        text_style=ft.TextStyle(color="#000000"),
                                    ),
                                    ft.TextField(
                                        label="Message",
                                        bgcolor="#FFFFFF",
                                        border_radius=25,
                                        border_color="#D9D9D9",
                                        min_lines=2,
                                        max_lines=4,
                                        text_style=ft.TextStyle(color="#000000"),
                                    ),
                                ],
                            ),
                        ],
                        spacing=24,
                        alignment=ft.MainAxisAlignment.START,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                    ),
                ),
                ft.Container(
                    col={"xs": 12, "md": 6},
                    content=ft.Column(
                        controls=[
                            ft.Container(
                                bgcolor="#FFFFFF",
                                border_radius=50,
                                padding=ft.padding.all(24),
                                border=ft.border.all(1, "#D9D9D9"),
                                content=ft.Row(
                                    controls=[
                                        ft.Container(
                                            width=90,
                                            height=90,
                                            bgcolor="#F0F0F0",
                                            border_radius=25,
                                        ),
                                        ft.Column(
                                            controls=[
                                                ft.Text(
                                                    "Komunitas Dua\nTiga Empat Lima\nEnam",
                                                    size=18,
                                                    weight=ft.FontWeight.W_600,
                                                    color='#000000'
                                                ),
                                                ft.Text(
                                                    "Jakarta Selatan",
                                                    size=14,
                                                    color="#8A8A8A",
                                                ),
                                            ],
                                            spacing=4,
                                            alignment=ft.MainAxisAlignment.CENTER,
                                            horizontal_alignment=ft.CrossAxisAlignment.START,
                                        ),
                                    ],
                                    spacing=20,
                                    alignment=ft.MainAxisAlignment.START,
                                ),
                            ),
                            info_card(
                                "03 Payment",
                                [
                                    ft.Text(
                                        "Select one payment method*",
                                        size=14,
                                        color="#000000",
                                    ),
                                    ft.Text(
                                        "E-Wallet",
                                        size=14,
                                        weight=ft.FontWeight.W_600,
                                        color='#000000'
                                    ),
                                    ft.Row(
                                        wrap=True,
                                        spacing=12,
                                        controls=[
                                            chip("Gopay"),
                                            chip("DANA"),
                                            chip("OVO"),
                                            chip("Apple"),
                                        ],
                                    ),
                                    ft.Text(
                                        "Transfer",
                                        size=14,
                                        weight=ft.FontWeight.W_600,
                                        color='#000000'
                                    ),
                                    ft.Row(
                                        controls=[
                                            chip("BCA"),
                                            chip("Mandiri"),
                                        ],
                                        spacing=12,
                                    ),
                                ],
                            ),
                            ft.Container(
                                bgcolor="#F6F6F6",
                                border_radius=50,
                                padding=ft.padding.all(32),
                                content=ft.Column(
                                    controls=[
                                        ft.Row(
                                            controls=[
                                                ft.Text(
                                                    "Subtotal",
                                                    size=16,
                                                    color="#000000",
                                                ),
                                                ft.Text(
                                                    "IDR 699.000",
                                                    size=16,
                                                    weight=ft.FontWeight.W_600,
                                                    color='#000000'
                                                ),
                                            ],
                                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                        ),
                                        ft.Divider(color="#DCDCDC"),
                                        ft.Row(
                                            controls=[
                                                ft.Text(
                                                    "Total",
                                                    size=20,
                                                    weight=ft.FontWeight.W_600,
                                                    color='#000000'
                                                ),
                                                ft.Text(
                                                    "IDR 699.000",
                                                    size=20,
                                                    weight=ft.FontWeight.W_700,
                                                    color='#000000'
                                                ),
                                            ],
                                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                        ),
                                        ft.ElevatedButton(
                                            height=56,
                                            text="Donate",
                                            bgcolor="#3A63FF",
                                            color="#FFFFFF",
                                            expand=True,
                                            style=ft.ButtonStyle(
                                                shape=ft.RoundedRectangleBorder(radius=40),
                                            ),
                                        ),
                                    ],
                                    spacing=20,
                                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                                ),
                            ),
                        ],
                        spacing=24,
                        alignment=ft.MainAxisAlignment.START,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                    ),
                ),
            ],
        ),
        bgcolor="#FFFFFF",
        border_radius=ft.border_radius.only(top_left=99, top_right=99),
        padding=ft.padding.only(left=48, top=48, right=48, bottom=200),
    )

    footer_wrapper = ft.Container(
        content=Footer_black(),
        margin=ft.margin.only(top=-100),
    )

    scrollable_content = ft.Column(
        controls=[
            header_section,
            main_section,
            footer_wrapper,
        ],
        spacing=0,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )


    return ft.View(
        route="/donation/funds",
        controls=[ft.SafeArea(content=scrollable_content, expand=True)],
        bgcolor="#161616",
        padding=0,
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )
