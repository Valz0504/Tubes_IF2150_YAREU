import flet as ft
import os
from components.navigation_bar import NavigationBar
from components.footer_black import Footer_black

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
FONT_SFPRO_PATH = os.path.join(ASSETS_DIR, "fonts", "SF-Pro-Display-Regular.otf")


def DonationRecipientDetailPage(page: ft.Page, idPenerima: int | None = None) -> ft.View:

    page.fonts = {"SFPro": FONT_SFPRO_PATH}

    # Dummy data
    recipient_name = "Komunitas Dua Tiga Empat Lima Enam"
    dummy_desc = (
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Phasellus ac accumsan quam. "
        "Praesent tincidunt molestie tellus, vitae vestibulum nibh molestie a. "
        "Morbi sodales posuere lacus, sed consectetur lorem sagittis ac."
    )

    dummy_deliv = (
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Phasellus ac accumsan quam. "
        "Praesent pellentesque leo tellus, vitae vestibulum nibh molestie sit amet."
    )

    # MAIN PHOTO (big)
    main_photo = ft.Container(
        width=380,
        height=300,
        bgcolor="#EDEDED",
        border_radius=25,
        alignment=ft.alignment.center,
        content=ft.Icon(ft.Icons.IMAGE, size=60, color="#CFCFCF"),
    )

    # 3 SUB PHOTOS
    sub_photos = ft.Row(
        controls=[
            ft.Container(
                width=100,
                height=100,
                bgcolor="#EDEDED",
                border_radius=20,
                alignment=ft.alignment.center,
                content=ft.Icon(ft.Icons.IMAGE, size=40, color="#CFCFCF"),
            )
            for _ in range(3)
        ],
        spacing=15,
    )

    # TITLE + BUTTONS
    title_section = ft.Column(
        controls=[
            ft.Text(
                recipient_name,
                size=28,
                weight=ft.FontWeight.W_700,
                color="#161616",
                font_family="SFPro",
            ),
            ft.Container(height=10),

            # Donate Funds
            ft.Container(
                width=220,
                height=42,
                bgcolor="black",
                border_radius=25,
                alignment=ft.alignment.center,
                ink=True,
                on_click=lambda e: print("Donate Funds clicked"),
                content=ft.Text("Donate Funds", color="white", weight=ft.FontWeight.W_600),
            ),
            ft.Container(height=10),

            # Donate Goods
            ft.Container(
                width=220,
                height=42,
                bgcolor="black",
                border_radius=25,
                alignment=ft.alignment.center,
                ink=True,
                on_click=lambda e: print("Donate Goods clicked"),
                content=ft.Text("Donate Goods", color="white", weight=ft.FontWeight.W_600),
            ),
        ],
        spacing=8,
    )

    # HEADER BACK BUTTON
    top_bar = ft.Container(
        padding=ft.padding.only(left=20, top=10, bottom=10),
        content=ft.Row(
            controls=[
                ft.IconButton(
                    icon=ft.Icons.ARROW_BACK,
                    icon_color="#161616",
                    icon_size=26,
                    on_click=lambda e: page.go("/donation"),
                )
            ]
        ),
    )

    # DESCRIPTION (expand/collapse)
    def create_expandable(title, text):
        expanded = ft.Ref[bool]()
        expanded.current = False

        content_container = ft.Ref[ft.Container]()

        def toggle(e):
            expanded.current = not expanded.current
            content_container.current.visible = expanded.current
            page.update()

        return ft.Container(
            bgcolor="#FFFFFF",
            border_radius=30,
            border=ft.border.all(1, "#E2E2E2"),
            padding=20,
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.Text(title, size=16, weight=ft.FontWeight.W_700, color="#161616"),
                            ft.Container(expand=True),
                            ft.IconButton(
                                icon=ft.Icons.KEYBOARD_ARROW_DOWN,
                                icon_size=20,
                                on_click=toggle,
                            ),
                        ]
                    ),
                    ft.Container(
                        ref=content_container,
                        visible=False,
                        content=ft.Text(
                            text,
                            size=13,
                            color="#555555",
                            selectable=True,
                        ),
                    ),
                ],
                spacing=10,
            ),
        )

    section_description = create_expandable("Description", dummy_desc)
    section_deliverables = create_expandable("Deliverables", dummy_deliv)

    # RECOMMENDED ITEMS (You might also want to see)
    def recipient_card(name="Recipient Lorem Ipsum"):
        return ft.Column(
            spacing=8,
            width=220,
            controls=[
                # image placeholder
                ft.Container(
                    width=220,
                    height=140,
                    bgcolor="#EBEBEB",
                    border_radius=15,
                    alignment=ft.alignment.center,
                    content=ft.Icon(ft.Icons.IMAGE, size=50, color="#CFCFCF"),
                    ink=True,
                    on_click=lambda e: print(f"Open Recipient Detail: {name}")
                ),

                # recipient name
                ft.Text(
                    name,
                    size=14,
                    weight=ft.FontWeight.W_600,
                    max_lines=2,
                    overflow=ft.TextOverflow.ELLIPSIS,
                    color="#161616",
                ),

                # “Donate” buttons
                ft.Row(
                    spacing=10,
                    controls=[
                        ft.Container(
                            width=100,
                            height=32,
                            bgcolor="#000000",
                            border_radius=12,
                            alignment=ft.alignment.center,
                            ink=True,
                            content=ft.Text("Donate", size=11, color="white"),
                            on_click=lambda e: print(f"Donate to {name}"),
                        ),
                        ft.Container(
                            width=90,
                            height=32,
                            border_radius=12,
                            border=ft.border.all(1, "#000000"),
                            alignment=ft.alignment.center,
                            ink=True,
                            content=ft.Text("View", size=11,color = "#161616"),
                            on_click=lambda e: print(f"View {name}"),
                        ),
                    ],
                )
            ]
        )

    # Dummy Recommendation 
    recommended_grid = ft.Row(
        controls=[
            recipient_card("Rumah Singgah Bahagia"),
            recipient_card("Yayasan Generasi Mandiri"),
            recipient_card("Komunitas Aksi Cepat"),
            recipient_card("Panti Asuhan Damai"),
        ],
        spacing=20,
        alignment=ft.MainAxisAlignment.START,
    )


    footer = Footer_black()
    nav = NavigationBar(on_nav=lambda r: page.go(r), page=page)

    # WHITE CONTAINER CONTENT
    white_container = ft.Container(
        bgcolor="white",
        border_radius=ft.border_radius.only(top_left=30, top_right=30),
        padding=40,
        width=1400,
        content=ft.Column(
            spacing=40,
            controls=[
                ft.Row(
                    spacing=40,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[main_photo, title_section],
                ),
                sub_photos,
                section_description,
                section_deliverables,
                ft.Text(
                    "You might also want to see",
                    size=20,
                    weight=ft.FontWeight.W_700,
                    color="#161616",
                ),
                recommended_grid,
            ],
        ),
    )

    # SCROLLABLE PAGE
    scroll_area = ft.Column(
        controls=[
            top_bar,
            white_container,
            ft.Container(height=50),
            footer,
        ],
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )


    return ft.View(
        route="/donation_recipient_detail",
        appbar=nav,
        bgcolor="#FFFFFF",
        controls=[
            ft.SafeArea(scroll_area)
        ],
        padding=0,
        scroll = ft.ScrollMode.AUTO,
    )
    
