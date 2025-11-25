import flet as ft
import os
from ..components.navigation_bar import NavigationBar
from ..components.footer_black import Footer_black
from database.query.penerima_donasi import GetPenerimaById

# Constants
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
ASSETS_UI = os.path.join(ASSETS_DIR, "ui")
FONT_SFPRO_PATH = os.path.join(ASSETS_DIR, "fonts", "SF-Pro-Display-Regular.otf")

LOGO_PATH = os.path.join(ASSETS_UI, "logo.png")
HERO_CURVE = os.path.join(ASSETS_UI, "hero_curve.png")

def DonateGoodsPage(page: ft.Page, idPenerima: int | None = None) -> ft.View:
    
    def parse_int(value):
        try:
            return int(str(value))
        except (TypeError, ValueError):
            return None

    recipient_name = "Recipient"
    recipient_address = ""
    owner_id = None
    rec = None
    if idPenerima:
        try:
            rec = GetPenerimaById(idPenerima)
            if rec:
                recipient_name = getattr(rec, "nama", recipient_name)
                recipient_address = getattr(rec, "alamat", "") or ""
                owner_id = parse_int(getattr(rec, "idPengguna", None))
        except Exception as ex:
            print(f"DonateGoods recipient load error: {ex}")
    current_uid = parse_int(page.client_storage.get("idPengguna"))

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
                        "Donate Goods",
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
    
    def info_card(title, children, border_radius=50, inner_padding=None):
        return ft.Container(
            bgcolor="#F6F6F6",
            border_radius=border_radius,
            padding=inner_padding or ft.padding.all(32),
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

    def text_field(**temp):
        base = {
            "bgcolor": "#FFFFFF",
            "border_radius": 12,
            "border_color": "#161616",
            "focused_border_color": "#161616",
            "text_style": ft.TextStyle(color="#1A1A1A"),
        }
        base.update(temp)
        return ft.TextField(**base)

    def form_field(label, field_control: ft.Control):
        return ft.Column(
            controls=[
                ft.Text(
                    label,
                    size=14,
                    weight=ft.FontWeight.W_600,
                    color="#000000",
                ),
                field_control,
            ],
            spacing=12,
        )

    def thumbnail(is_add=False):
        return ft.Container(
            width=64,
            height=64,
            bgcolor="#FFFFFF" if is_add else "#EDEDED",
            border_radius=20,
            border=ft.border.all(1, "#D9D9D9"),
            alignment=ft.alignment.center,
            content=ft.Icon(
                ft.Icons.ADD,
                color="#1A1A1A",
                size=24,
            )
            if is_add else None
        )

    product_name_field = text_field(
        hint_text="Enter product name",
    )
    description_field = text_field(
        hint_text="Tell us more about the goods",
        multiline=True,
        min_lines=5,
        max_lines=8,
    )
    category_field = text_field(
        hint_text="Select category",
    )
    email_field = text_field(
        hint_text="Enter email",
    )
    phone_field = text_field(
        hint_text="Enter phone number",
    )
    address_field = text_field(
        hint_text="Enter full address",
    )

    def form_data():
        return {
            "product_name": product_name_field.value.strip(),
            "description": description_field.value.strip(),
            "category": category_field.value.strip(),
            "email": email_field.value.strip(),
            "phone": phone_field.value.strip(),
            "address": address_field.value.strip(),
            "idPenerima": idPenerima,
        }

    def submit(payload: dict):
        if current_uid == None:
            page.open(ft.SnackBar(
                ft.Text("Please log in before making a donation."),
                bgcolor="#FF4444",
            ))
            page.update()
            return

        if owner_id and current_uid and owner_id == current_uid:
            page.open(ft.SnackBar(
                ft.Text("You cannot donate to your own request."),
                bgcolor="#FFAA00",
            ))
            page.update()
            return
        print(payload)

    def handle_submit(e):
        data = form_data()
        submit(data)
        page.open(ft.SnackBar(
            ft.Text("Goods submission prepared. Ready to send to controller."),
            bgcolor="#1A1A1A",
        ))
        page.update()

    nav_bar = NavigationBar(on_nav=lambda route: page.go(route), active="/donation", page=page)

    main_section = ft.Container(
        content=ft.Column(
            controls=[
                ft.ResponsiveRow(
                    columns=12,
                    spacing=30,
                    controls=[
                ft.Container(
                    col={"xs": 12, "md": 7},
                    content=info_card(
                        f"General Information\n(Recipient: {recipient_name})",
                        [
                            form_field("Product Name", product_name_field),
                            form_field("Description", description_field),
                            form_field("Category", category_field),
                            ft.Text(
                                f"Deliver to: {recipient_address or 'Recipient address will be shared after confirmation.'}",
                                size=13,
                                color="#555555",
                            ),
                        ],
                    ),
                            border_radius=ft.border_radius.all(50),
                        ),
                        ft.Container(
                            col={"xs": 12, "md": 5},
                            content=ft.Container(
                                bgcolor="#F6F6F6",
                                border_radius=50,
                                padding=ft.padding.all(32),
                                content=ft.Column(
                                    spacing=24,
                                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                                    controls=[
                                        ft.Text(
                                            "Media Upload",
                                            size=22,
                                            weight=ft.FontWeight.W_700,
                                            color="#1A1A1A",
                                            font_family="SFPro",
                                        ),
                                        ft.Container(
                                            height=260,
                                            bgcolor="#E1E1E1",
                                            border_radius=40,
                                            alignment=ft.alignment.center,
                                            content=ft.Icon(
                                                ft.Icons.IMAGE_OUTLINED,
                                                size=80,
                                                color="#B0B0B0",
                                            ),
                                        ),
                                        ft.Row(
                                            spacing=12,
                                            controls=[
                                                thumbnail(),
                                                thumbnail(),
                                                thumbnail(),
                                                thumbnail(is_add=True),
                                            ],
                                        ),
                                    ],
                                ),
                            ),
                        ),
                    ],
                ),
                info_card(
                    "Contact Information",
                    [
                        ft.ResponsiveRow(
                            columns=12,
                            spacing=18,
                            controls=[
                                ft.Container(
                                    col={"xs": 12, "md": 6},
                                    content=form_field("Email", email_field),
                                ),
                                ft.Container(
                                    col={"xs": 12, "md": 6},
                                    content=form_field("Phone Number", phone_field),
                                ),
                            ],
                        )
                    ],
                    border_radius=ft.border_radius.all(50),
                    inner_padding=ft.padding.all(56),
                ),
                info_card(
                    "Shipping & Delivery",
                    [
                        form_field("Address", address_field),
                    ],
                    border_radius=ft.border_radius.all(50),
                    inner_padding=ft.padding.all(56),
                ),
                ft.Container(
                    alignment=ft.alignment.center,
                    padding=ft.padding.only(top=10),
                    content=ft.GestureDetector(
                        on_tap=handle_submit,
                        mouse_cursor=ft.MouseCursor.CLICK,
                        content=ft.Container(
                            bgcolor="#000000",
                            width=320,
                            height=56,
                            border_radius=40,
                            alignment=ft.alignment.center,
                            content=ft.Text(
                                "Submit Approval",
                                color="#FFFFFF",
                                size=16,
                                weight=ft.FontWeight.W_600,
                            ),
                        ),
                    ),
                ),
            ],
            spacing=32,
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
        appbar=nav_bar,
        route="/donation/goods",
        controls=[ft.SafeArea(content=scrollable_content, expand=True)],
        bgcolor="#161616",
        padding=0,
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )
