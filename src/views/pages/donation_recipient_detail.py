import flet as ft
import os
from pathlib import Path
from ..components.navigation_bar import NavigationBar
from ..components.footer_black import Footer_black
from controllers.DonasiBarangManager import DonasiBarangManager
from database.query.penerima_donasi import GetPenerimaById, GetAllPenerima

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
ASSETS_UI = os.path.join(ASSETS_DIR, "ui")
FONT_SFPRO_PATH = os.path.join(ASSETS_DIR, "fonts", "SF-Pro-Display-Regular.otf")
DEFAULT_IMG = os.path.join(ASSETS_UI, "product_sample.jpg")
BASE_DIR = Path(__file__).resolve().parents[2]
ROOT_DIR = Path(__file__).resolve().parents[3]


def resolve(path: str | None):
    if not path:
        return Path(DEFAULT_IMG).resolve().as_posix()
    def as_path(p):
        try:
            return Path(p)
        except Exception:
            return None
    candidates = []
    p = as_path(path)
    if p:
        candidates.append(p)
        if not p.is_absolute():
            candidates.append(BASE_DIR / p)
            candidates.append(ROOT_DIR / p)
    for c in candidates:
        if c and c.exists():
            return c.resolve().as_posix()
    return Path(DEFAULT_IMG).resolve().as_posix()


def DonationRecipientDetailPage(page: ft.Page, idPenerima: int | None = None) -> ft.View:

    page.fonts = {"SFPro": FONT_SFPRO_PATH}

    manager = DonasiBarangManager()
    recipient = None
    if idPenerima:
        try:
            recipient = GetPenerimaById(idPenerima)
        except Exception as e:
            print(f"Recipient detail load error: {e}")
    if recipient is None:
        try:
            all_rec = GetAllPenerima() or []
            recipient = all_rec[0] if all_rec else None
        except Exception as e:
            print(f"Recipient fallback load error: {e}")

    recipient_name = getattr(recipient, "nama", "Recipient")
    desc = getattr(recipient, "alamat", "") or "No address provided."
    deliverable = getattr(recipient, "nomorTelepon", "") or "Contact not provided."
    main_img_src = resolve(getattr(recipient, "foto", None))

    def parse_int_storage(key: str):
        try:
            return int(str(page.client_storage.get(key)))
        except (TypeError, ValueError):
            return None

    current_uid = parse_int_storage("idPengguna")

    def handle_donate(e, route: str):
        if not current_uid:
            page.open(ft.SnackBar(
                ft.Text("Please log in before making a donation."),
                bgcolor="#FFAA00",
            ))
            page.update()
            return

        my_recipient_id = parse_int_storage("idPenerima")
        if my_recipient_id and idPenerima and my_recipient_id == idPenerima:
            page.open(ft.SnackBar(
                content=ft.Text("You cannot donate to your own request."),
                bgcolor="#FFAA00",
            ))
            page.update()
            return
        page.go(route)

    # MAIN PHOTO (big)
    main_photo = ft.Container(
        width=380,
        height=300,
        bgcolor="#EDEDED",
        border_radius=25,
        alignment=ft.alignment.center,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        content=ft.Image(
            src=main_img_src,
            fit=ft.ImageFit.COVER,
            width=380,
            height=300,
        ),
    )

    # SUB PHOTOS (reuse main or placeholders)
    sub_photos = ft.Row(
        controls=[
            ft.Container(
                width=100,
                height=100,
                bgcolor="#EDEDED",
                border_radius=20,
                alignment=ft.alignment.center,
                clip_behavior=ft.ClipBehavior.HARD_EDGE,
                content=ft.Image(src=main_img_src, fit=ft.ImageFit.COVER),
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
                on_click=lambda e, pid=idPenerima: handle_donate(e, f"/donation/funds?idPenerima={pid or 0}"),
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
                on_click=lambda e, pid=idPenerima: handle_donate(e, f"/donation/goods?idPenerima={pid or 0}"),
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

    section_description = create_expandable("Description", desc)
    section_deliverables = create_expandable("Deliverables", deliverable)

    # RECOMMENDED ITEMS - ALGORITMA BARU: 4 RECIPIENT TERBARU
    def recipient_card(item):
        rid = getattr(item, "idPenerima", 0)
        name = getattr(item, "nama", "Recipient")
        thumb = resolve(getattr(item, "foto", None))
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
                    clip_behavior=ft.ClipBehavior.HARD_EDGE,
                    content=ft.Image(src=thumb, fit=ft.ImageFit.COVER),
                    ink=True,
                    on_click=lambda e, pid=rid: page.go(f"/donation_recipient_detail?idPenerima={pid}"),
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

                # "Donate" buttons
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
                            on_click=lambda e, pid=rid: page.go(f"/donation_recipient_detail?idPenerima={pid}"),
                        ),
                        ft.Container(
                            width=90,
                            height=32,
                            border_radius=12,
                            border=ft.border.all(1, "#000000"),
                            alignment=ft.alignment.center,
                            ink=True,
                            content=ft.Text("View", size=11,color = "#161616"),
                            on_click=lambda e, pid=rid: page.go(f"/donation_recipient_detail?idPenerima={pid}"),
                        ),
                    ],
                )
            ]
        )

    def get_latest_recipients():
        try:
            all_recipients = GetAllPenerima() or []
            
            filtered = [
                r for r in all_recipients 
                if getattr(r, "idPenerima", None) != idPenerima
            ]
            
            sorted_recipients = sorted(
                filtered, 
                key=lambda x: getattr(x, "idPenerima", 0), 
                reverse=True
            )
            
            return sorted_recipients[:4]
        except Exception as e:
            print(f"Error getting recipient recommendations: {e}")
            return []

    recommended = get_latest_recipients()
    recommended_grid = ft.Row(
        controls=[recipient_card(r) for r in recommended],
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
