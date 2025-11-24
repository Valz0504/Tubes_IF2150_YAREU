import flet as ft
import os

from components.navigation_bar import NavigationBar
from components.footer_black import Footer_black

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
FONT_SFPRO_PATH = os.path.join(ASSETS_DIR, "fonts", "SF-Pro-Display-Regular.otf")


# ========================= PAGE =========================
def DonationRequestPage(page: ft.Page) -> ft.View:

    page.fonts = {"SFPro": FONT_SFPRO_PATH}

    # ------------------- Dummy Handlers -------------------
    def upload_image(e):
        print("UPLOAD IMAGE CLICKED")

    def submit_form(e):
        print("SUBMIT FORM CLICKED")

    # ---------------------- TEXT FIELDS ----------------------
    title_field = ft.TextField(
        hint_text="e.g. Essential School Supplies Needed",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        text_style=ft.TextStyle(color="#161616"),
        hint_style=ft.TextStyle(color="#9E9E9E"),
        content_padding=15,
    )

    description_field = ft.TextField(
        hint_text="Explain what you need and why.\ne.g. We're collecting clean clothing for families affected by recent floods. All sizes are welcome.",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        multiline=True,
        min_lines=5,
        max_lines=8,
        text_size=14,
        text_style=ft.TextStyle(color="#161616"),
        hint_style=ft.TextStyle(color="#9E9E9E"),
        content_padding=15,
    )

    address_search = ft.TextField(
        hint_text="Search your address",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        prefix_icon=ft.Icons.SEARCH,
        height=48,
        text_size=14,
        text_style=ft.TextStyle(color="#161616"),
        hint_style=ft.TextStyle(color="#9E9E9E"),
        content_padding=15,
    )

    address_field = ft.TextField(
        hint_text="Enter full address",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        text_style=ft.TextStyle(color="#161616"),
        hint_style=ft.TextStyle(color="#9E9E9E"),
        content_padding=15,
    )

    additional_detail_field = ft.TextField(
        hint_text="Add optional detail",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        text_style=ft.TextStyle(color="#161616"),
        hint_style=ft.TextStyle(color="#9E9E9E"),
        content_padding=15,
    )

    email_field = ft.TextField(
        hint_text="Email*",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        text_style=ft.TextStyle(color="#161616"),
        hint_style=ft.TextStyle(color="#9E9E9E"),
        content_padding=15,
    )

    phone_field = ft.TextField(
        hint_text="Phone number*",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        text_style=ft.TextStyle(color="#161616"),
        hint_style=ft.TextStyle(color="#9E9E9E"),
        content_padding=15,
    )

    needed_field = ft.TextField(
        hint_text="e.g. 10 blankets, 5 bottles, hygiene kits…",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        text_style=ft.TextStyle(color="#161616"),
        hint_style=ft.TextStyle(color="#9E9E9E"),
        content_padding=15,
    )

    # ------------------- Media Upload Dummy Grid -------------------
    upload_grid = ft.Row(
        controls=[
            ft.Container(
                width=70,
                height=70,
                bgcolor="#EEEEEE",
                border_radius=15
            ) for _ in range(4)
        ],
        spacing=10,
    )

    upload_button = ft.Container(
        width=70,
        height=70,
        bgcolor="#FFFFFF",
        border_radius=15,
        border=ft.border.all(1, "#D4D4D4"),
        alignment=ft.alignment.center,
        content=ft.Icon(ft.Icons.ADD, size=30),
        ink=True,
        on_click=upload_image,
    )

    # ----------------------- Dummy Map -------------------------
    dummy_map = ft.Container(
        width=500,
        height=250,
        bgcolor="#EAEAEA",
        border_radius=20,
        alignment=ft.alignment.center,
        content=ft.Text("Map Preview (Dummy)", color="#777777"),
    )

    # ---------------------- MAIN CARDS -------------------------
    top_bar = ft.Container(
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Container(
                    content=ft.IconButton(
                        icon=ft.Icons.ARROW_BACK_IOS,
                        icon_size=50,
                        icon_color="#FFFFFF",
                        on_click=lambda e: page.go("/donation"),
                    ),
                    padding=ft.padding.only(left=61, top=166),
                ),
                ft.Container(
                    content=ft.Text(
                        "Request Donation",
                        size=48,
                        weight="bold",
                        color="#FFFFFF",
                        font_family="SFPro",
                    ),
                    padding=ft.padding.only(right=61, top=166),
                ),
            ],
        ),
        padding=ft.padding.only(top=20, bottom=60),
    )
    general_info_card = ft.Container(
        bgcolor="#F8F8F8",
        border_radius=ft.BorderRadius(
            top_left=54,
            top_right=54,
            bottom_left=54,
            bottom_right=0,
        ),
        padding=ft.padding.all(40),
        expand=True,
        content=ft.Column(
            controls=[
                ft.Text("General Information", size=24, color="#161616", weight=ft.FontWeight.W_700),
                ft.Text("Title", size=14,color="#161616", weight=ft.FontWeight.W_600),
                title_field,
                ft.Container(height=20),
                ft.Text("Description", size=14,color="#161616", weight=ft.FontWeight.W_600),
                description_field,
            ],
            spacing=12,
        ),
    )
    media_upload_card = ft.Container(
        bgcolor="#F8F8F8",
        border_radius=ft.BorderRadius(
            top_left=54,
            top_right=54,
            bottom_left=0,
            bottom_right=54,
        ),
        padding=ft.padding.all(40),
        expand=True,
        content=ft.Column(
            controls=[
                ft.Text("Media Upload", size=24,color="#161616", weight=ft.FontWeight.W_700),
                ft.Container(height=10),
                ft.Container(
                    width=350,
                    height=200,
                    bgcolor="#EFEFEF",
                    border_radius=25,
                ),
                ft.Container(height=15),
                upload_grid,
                upload_button,
            ],
            spacing=10,
        ),
    )

    detail_info_card = ft.Container(
        bgcolor="#F8F8F8",
        border_radius=ft.BorderRadius(
            top_left=54,
            top_right=0,
            bottom_left=54,
            bottom_right=54,
        ),
        padding=ft.padding.all(40),
        expand=True,
        content=ft.Column(
            controls=[
                ft.Text("Detail Information", size=24,color="#161616", weight=ft.FontWeight.W_700),
                ft.Text("Search your address", size=14,color="#161616", weight=ft.FontWeight.W_600),
                address_search,
                dummy_map,
                ft.Text("Address", size=14,color="#161616", weight=ft.FontWeight.W_600),
                address_field,
                ft.Text("Additional Detail", size=14,color="#161616", weight=ft.FontWeight.W_600),
                additional_detail_field,
                ft.Text("Enter Contact Info", size=14,color="#161616", weight=ft.FontWeight.W_600),
                ft.Column(
                    controls=[email_field, phone_field],
                ),
            ],
            spacing=12,
        ),
    )

    needed_items_card = ft.Container(
        bgcolor="#F8F8F8",
        border_radius=ft.BorderRadius(
            top_left=0,
            top_right=54,
            bottom_left=0,
            bottom_right=54,
        ),
        padding=ft.padding.all(40),
        expand=True,
        content=ft.Column(
            controls=[
                ft.Text("Needed Items or Amount", size=24,color="#161616", weight=ft.FontWeight.W_700),
                ft.Text("What you need", size=14,color="#161616", weight=ft.FontWeight.W_600),
                needed_field,
            ],
            spacing=12,
        ),
    )

    submit_button = ft.Container(
        bgcolor="#8F8F8F",
        border_radius=ft.BorderRadius(
            top_left=0,
            top_right=54,
            bottom_left=54,
            bottom_right=54,
        ),
        padding=ft.padding.symmetric(horizontal=50, vertical=12),
        alignment=ft.alignment.center,
        content=ft.Text(
            "Submit",
            color="#FFFFFF",
            size=18,
            weight="bold",
            font_family="SFPro",
        ),
        ink=True,
        on_click=submit_form,
    )

    # ---------------------- MAIN LAYOUT -------------------------
    footer = Footer_black()
    nav_bar = NavigationBar(on_nav=lambda r: page.go(r), active="/donation", page=page)
    left_column = ft.Column(
        controls=[general_info_card, detail_info_card],
        spacing=40,
        expand=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )

    right_column = ft.Column(
        controls=[media_upload_card, needed_items_card, submit_button],
        spacing=40,
        expand=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )

    main_body = ft.Container(
        content=ft.Row(
            controls=[left_column, right_column],
            spacing=40,
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.START,
        ),
        padding=ft.padding.symmetric(horizontal=61, vertical=60),
    )
    white_container = ft.Container(
        content=ft.Column(
            controls=[
                main_body,
            ],
            spacing=0,
        ),
        margin=ft.margin.only(top=30),
        bgcolor="#FFFFFF",
        border_radius=ft.border_radius.only(top_left=99, top_right=99),
        shadow=ft.BoxShadow(
            color="#00000033",
            blur_radius=20,
            offset=ft.Offset(0, 8),
        ),
    )
    content = ft.Container(
        expand=True,
        bgcolor="#161616",
        content=ft.Column(
            controls=[
                top_bar,
                white_container,
                footer,
            ],
            spacing=0,
            expand=True,
            scroll=ft.ScrollMode.AUTO,
        ),
        padding=ft.padding.all(16),
    )



    return ft.View(
        route="/donation/request",
        appbar=nav_bar, 
        controls=[
            ft.SafeArea(
                content=ft.Column(
                    controls=[
                        content,
                    ],
                    spacing=0,
                    expand=True,
                )
            )
        ],
        bgcolor="#161616",
        padding=0,
        scroll=ft.ScrollMode.AUTO,
    )


