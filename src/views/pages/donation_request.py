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
        content_padding=15,
    )

    address_field = ft.TextField(
        hint_text="Enter full address",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        content_padding=15,
    )

    additional_detail_field = ft.TextField(
        hint_text="Add optional detail",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        content_padding=15,
    )

    email_field = ft.TextField(
        hint_text="Email*",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        content_padding=15,
    )

    phone_field = ft.TextField(
        hint_text="Phone number*",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        content_padding=15,
    )

    needed_field = ft.TextField(
        hint_text="e.g. 10 blankets, 5 bottles, hygiene kits…",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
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
    general_info_card = ft.Container(
        bgcolor="#F8F8F8",
        border_radius=30,
        padding=30,
        expand=True,
        content=ft.Column(
            controls=[
                ft.Text("General Information", size=24,color="#161616", weight=ft.FontWeight.W_700),
                ft.Text("Title", size=14,color="#161616", weight=ft.FontWeight.W_600),
                title_field,
                ft.Container(height=20),
                ft.Text("Description", size=14,color="#161616", weight=ft.FontWeight.W_600),
                description_field,
            ],
            spacing=12,
        ),
    )
    top_bar = ft.Container(
        bgcolor="#161616",
        height=80,
        alignment=ft.alignment.center_left,
        padding=ft.padding.symmetric(horizontal=20),
        content=ft.Row(
            controls=[
                ft.Icon(ft.Icons.ARROW_BACK, color="white", size=32),
                ft.Container(expand=True),
                ft.Text(
                    "Request Donation",
                    color="white",
                    size=32,
                    weight=ft.FontWeight.W_700,
                ),
            ],
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        ink=True,
        on_click=lambda e: page.go("/donation"),
    )
    media_upload_card = ft.Container(
        bgcolor="#F8F8F8",
        border_radius=30,
        padding=30,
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
        border_radius=30,
        padding=25,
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
                ft.Row(
                    controls=[email_field, phone_field],
                    spacing=5,
                ),
            ],
            spacing=12,
        ),
    )

    needed_items_card = ft.Container(
        bgcolor="#F8F8F8",
        border_radius=30,
        padding=30,
        expand=True,
        content=ft.Column(
            controls=[
                ft.Text("Needed Items or Amount", size=24,color="#161616", weight=ft.FontWeight.W_700),
                ft.Text("What you need", size=14,color="#161616", weight=ft.FontWeight.W_600),
                needed_field,
                ft.Container(height=20),
                ft.Container(
                    width=200,
                    height=42,
                    bgcolor="black",
                    border_radius=30,
                    alignment=ft.alignment.center,
                    content=ft.Text("Submit", color="white"),
                    ink=True,
                    on_click=submit_form,
                ),
            ],
            spacing=12,
        ),
    )

    # ---------------------- MAIN LAYOUT -------------------------
    body_grid = ft.Column(
        controls=[
            ft.Row([general_info_card, media_upload_card], spacing=20),
            ft.Container(height=20),
            ft.Row([detail_info_card, needed_items_card], spacing=20),
            ft.Container(height=40),
        ],
        spacing=0,
        expand=True,
    )

    footer = Footer_black()
    nav_bar = NavigationBar(on_nav=lambda r: page.go(r))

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
            scroll=ft.ScrollMode.AUTO,   # penting supaya scroll tetap jalan
        ),
    )
    white_container = ft.Container(
        content=body_grid,
        padding=ft.padding.all(32),
        margin=ft.margin.only(top=30),
        bgcolor="#FFFFFF",
        border_radius=ft.border_radius.only(top_left=99, top_right=99),
        shadow=ft.BoxShadow(
            color="#00000033",
            blur_radius=20,
            offset=ft.Offset(0, 8),
        ),
    )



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
        content_padding=15,
    )

    address_field = ft.TextField(
        hint_text="Enter full address",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        content_padding=15,
    )

    additional_detail_field = ft.TextField(
        hint_text="Add optional detail",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        content_padding=15,
    )

    email_field = ft.TextField(
        hint_text="Email*",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        content_padding=15,
    )

    phone_field = ft.TextField(
        hint_text="Phone number*",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        content_padding=15,
    )

    needed_field = ft.TextField(
        hint_text="e.g. 10 blankets, 5 bottles, hygiene kits…",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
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
        bgcolor="#161616",
        height=80,
        alignment=ft.alignment.center_left,
        padding=ft.padding.symmetric(horizontal=20),
        content=ft.Row(
            controls=[
                ft.Icon(ft.Icons.ARROW_BACK, color="white", size=32),
                ft.Container(expand=True),
                ft.Text(
                    "Request Donation",
                    color="white",
                    size=32,
                    weight=ft.FontWeight.W_700,
                ),
            ],
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        ink=True,
        on_click=lambda e: page.go("/donation"),
    )
    general_info_card = ft.Container(
        bgcolor="#F8F8F8",
        border_radius=30,
        padding=30,
        expand=True,
        content=ft.Column(
            controls=[
                ft.Text("General Information", size=24,color="#161616", weight=ft.FontWeight.W_700),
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
        border_radius=30,
        padding=30,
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
        border_radius=30,
        padding=30,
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
                ft.Row(
                    controls=[email_field, phone_field],
                ),
            ],
            spacing=12,
        ),
    )

    needed_items_card = ft.Container(
        bgcolor="#F8F8F8",
        border_radius=30,
        padding=30,
        expand=True,
        content=ft.Column(
            controls=[
                ft.Text("Needed Items or Amount", size=24,color="#161616", weight=ft.FontWeight.W_700),
                ft.Text("What you need", size=14,color="#161616", weight=ft.FontWeight.W_600),
                needed_field,
                ft.Container(height=20),
                ft.Container(
                    width=200,
                    height=42,
                    bgcolor="black",
                    border_radius=30,
                    alignment=ft.alignment.center,
                    content=ft.Text("Submit", color="white"),
                    ink=True,
                    on_click=submit_form,
                ),
            ],
            spacing=12,
        ),
    )

    # ---------------------- MAIN LAYOUT -------------------------
    footer = Footer_black()
    nav_bar = NavigationBar(on_nav=lambda r: page.go(r))
    body_grid = ft.Column(
        controls=[
            ft.Row([general_info_card, media_upload_card], 
                spacing=20,
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.START,
            ),
            ft.Container(height=20),
            ft.Row(
                [detail_info_card, needed_items_card],
                spacing=20,
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.START
            ),
            ft.Container(height=40),
        ],
        spacing=0,
    )
    white_container = ft.Container(
        content=body_grid,
        padding=ft.padding.all(32),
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
        route="/donation_request",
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



