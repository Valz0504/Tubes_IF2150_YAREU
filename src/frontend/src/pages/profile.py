import flet as ft
import os
from components.footer_black import Footer_black

# Constants
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
ASSETS_UI = os.path.join(ASSETS_DIR, "ui")
FONT_SFPRO_PATH = os.path.join(ASSETS_DIR, "fonts", "SF-Pro-Display-Regular.otf")

LOGO_PATH = os.path.join(ASSETS_UI, "logo.png")
HERO_CURVE = os.path.join(ASSETS_UI, "hero_curve.png")

# dummy user
CURRENT_USER = {
    "name": "Jordhy Branenda",
    "email": "example123456@gmail.com",
    "phone": "+62 0000 0000 0000",
    "city": "Bandung City",
    "address": "Jl. Lorem Ipsum Bla Dolor",
}

def ProfilePage(page: ft.Page, active_tab="general-info") -> ft.View:
    page.fonts = {"SFPro": FONT_SFPRO_PATH}

    #bikin row information
    def create_info_row(label, value):
        return ft.Row(
            controls=[
                ft.Container(
                    width=200,
                    content=ft.Text(
                        label,
                        size=20,
                        weight="w500",
                        color="#000000",
                        font_family="SFPro",
                    ),
                    alignment=ft.alignment.center_right,
                    padding=ft.padding.only(right=57),
                ),
                ft.Container(
                    width=900,
                    height=72,
                    padding=ft.padding.symmetric(horizontal=30, vertical=20),
                    border_radius=35,
                    border=ft.border.all(2, "#000000"),
                    bgcolor="#FFFFFF",
                    content=ft.Container(
                        content=ft.Text(
                            value,
                            size=21,
                            color="#000000",
                            weight="bold",
                            font_family="SFPro",
                        ),
                        padding=ft.padding.only(left=42),
                    ),
                )
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

    #tab function
    def create_profile_tab(label, key):
        is_active = (active_tab == key)
        return ft.Container(
            bgcolor="#000000" if is_active else "#FFFFFF",
            padding=ft.padding.symmetric(horizontal=30, vertical=16),
            border_radius=35,
            border=None if is_active else ft.border.all(2, "#000000"),
            content=ft.Text(
                label,
                color="#FFFFFF" if is_active else "#000000",
                size=16,
                weight=ft.FontWeight.W_700,
                font_family="SFPro",
            ),
            expand=True,
            alignment=ft.alignment.center,
            ink=True,
            on_click=lambda e: page.go(f"/profile/{key}"),
        )
    
    show_password = ft.Ref[bool]()
    show_password.current = False
    password_text = ft.Ref[ft.Text]()
    password_eye = ft.Ref[ft.IconButton]()

    def create_password_display(text_password):
        return ft.Container(
            width=900,
            height=72,
            bgcolor="#FFFFFF",
            border_radius=35,
            border=ft.border.all(2, "#000000"),
            padding=ft.padding.symmetric(horizontal=24),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        content=ft.Text(
                            "*" * len(text_password),
                            size=21,
                            weight="bold",
                            font_family="SFPro",
                            color="#000000",
                            ref=password_text,
                        ),
                        padding=ft.padding.only(left=42),
                    ),
                    ft.IconButton(
                        icon=ft.Icons.VISIBILITY_OFF,
                        icon_size=22,
                        icon_color="#000000",
                        ref=password_eye,
                        on_click=lambda e: toggle_password(text_password),
                    )
                ]
            )
        )

    def toggle_password(actual_password):
        show_password.current = not show_password.current
        password_text.current.value = (
            actual_password if show_password.current else "*" * len(actual_password)
        )
        password_eye.current.icon = (
            ft.Icons.VISIBILITY if show_password.current else ft.Icons.VISIBILITY_OFF
        )
        page.update()

    # Header with back button and title
    header_section = ft.Container(
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Container(
                    content=ft.IconButton(
                        icon=ft.Icons.ARROW_BACK_IOS,
                        icon_size=50,
                        icon_color="#FFFFFF",
                        on_click=lambda e: page.go("/"),
                    ),
                    padding=ft.padding.only(left=50, top=50),
                ),
                ft.Container(
                    content=ft.Text(
                        "Profile",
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

    #kirim tab_content yang sesuai dengan state
    if active_tab == "general-info":
        tab_content = ft.Column(
            spacing=30,
            controls=[
                ft.Container(
                    content=ft.Text(
                        "General\nInformation",
                        size=48,
                        weight=ft.FontWeight.W_700,
                        color="#000000",
                        font_family="SFPro",
                    ),
                    padding=ft.padding.only(left=65),
                ),
                ft.Container(height=10),
                create_info_row("Name", CURRENT_USER["name"]),
                create_info_row("Email", CURRENT_USER["email"]),
                create_info_row("Phone Number", CURRENT_USER["phone"]),
                create_info_row("City / District", CURRENT_USER["city"]),
                create_info_row("Address", CURRENT_USER["address"]),
            ],
        )
    elif active_tab == "security":
        tab_content = ft.Column(
            spacing=30,
            controls=[
                ft.Container(
                    content=ft.Text(
                        "Security &\nAccounts",
                        size=48,
                        weight=ft.FontWeight.W_700,
                        color="#000000",
                        font_family="SFPro",
                    ),
                    padding=ft.padding.only(left=65),
                ),
                ft.Container(height=20),
                create_info_row("Name", CURRENT_USER["email"]),
                ft.Row(
                    controls=[
                        ft.Container(
                            width=200,
                            alignment=ft.alignment.center_right,
                            content=ft.Text(
                                "Password",
                                size=20,
                                weight="w500",
                                font_family="SFPro",
                                color="#000000",
                            ),
                            padding=ft.padding.only(right=57),
                        ),
                        create_password_display("yourpassword123"),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Container(height=20),
                ft.Row(
                    controls=[
                        ft.Container(
                            padding=ft.padding.symmetric(horizontal=40, vertical=18),
                            bgcolor="#000000",
                            border_radius=35,
                            on_click=lambda e: page.go("/register"),
                            content=ft.Text(
                                "Log out",
                                size=20,
                                weight=ft.FontWeight.W_700,
                                color="#FFFFFF",
                                font_family="SFPro",
                            ),
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
            ],
        )
    else:
        tab_content = ft.Container(
            alignment=ft.alignment.center,
            padding=ft.padding.only(top=100, bottom=150),
            content=ft.Text(
                "Coming Soon",
                size=48,
                weight=ft.FontWeight.W_700,
                color="#000000",
                font_family="SFPro",
            ),
        )

    main_section = ft.Container(
        content=ft.Column(
            controls=[
                # foto user, nama, dan email
                ft.Container(
                    content=ft.Row(
                        spacing=65,
                        controls=[
                            ft.Container(
                                width=247,
                                height=254,
                                bgcolor="#F0F0F0",
                                border_radius=76,
                            ),
                            ft.Column(
                                spacing=10,
                                alignment=ft.MainAxisAlignment.CENTER,
                                controls=[
                                    ft.Text(
                                        CURRENT_USER["name"],
                                        size=54,
                                        weight="bold",
                                        color="#000000",
                                        font_family="SFPro",
                                    ),
                                    ft.Text(
                                        CURRENT_USER["email"],
                                        size=22,
                                        color="#000000",
                                        font_family="SFPro",
                                    ),
                                ],
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.START,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    padding=ft.padding.only(left=61, right=61, top=40, bottom=40),
                ),

                #tabs
                ft.Container(
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=15,
                        controls=[
                            create_profile_tab("General Information", "general-info"),
                            create_profile_tab("Orders & Activity", "orders-activity"),
                            create_profile_tab("Security & Account", "security"),
                        ],
                    ),
                    padding=ft.padding.symmetric(horizontal=50, vertical=30),
                ),

                #divider line
                ft.Container(
                    height=1,
                    bgcolor="#000000",
                    margin=ft.margin.symmetric(horizontal=61),
                ),

                #main content (tergantung state)
                ft.Container(
                    padding=ft.padding.only(left=0, right=0, top=40, bottom=200),
                    content=tab_content,
                ),
            ],
        ),
        bgcolor="#FFFFFF",
        border_radius=ft.border_radius.only(top_left=99, top_right=99),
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
        route="/profile",
        controls=[ft.SafeArea(content=scrollable_content, expand=True)],
        bgcolor="#161616",
        padding=0,
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )
