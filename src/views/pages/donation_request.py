import flet as ft
import os
from components.navigation_bar import NavigationBar
from components.footer_black import Footer_black
from utils.maps_service import MapsService

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
FONT_SFPRO_PATH = os.path.join(ASSETS_DIR, "fonts", "SF-Pro-Display-Regular.otf")


# ========================= PAGE =========================
def DonationRequestPage(page: ft.Page) -> ft.View:

    page.fonts = {"SFPro": FONT_SFPRO_PATH}

    # State management
    form_data = {
        "title": "",
        "description": "",
        "search_address": "",
        "address": "",
        "additional_detail": "",
        "email": "",
        "phone": "",
        "needed_items": "",
        "coordinates": None,
        "city": "",
    }

    def on_search_address_change(e):
        search_query = e.control.value.strip()
        form_data["search_address"] = search_query
        
        if not search_query:
            return
        
        #loading state
        dummy_map.content = ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.ProgressRing(width=40, height=40, color="#0066FF"),
                ft.Text(
                    "Searching location...",
                    size=12,
                    color="#666666",
                    font_family="SFPro",
                ),
            ],
        )
        page.update()
        
        # Geocode address
        result = MapsService.geocode_address(search_query)
        
        if result:
            lat, lon = result["lat"], result["lon"]
            form_data["coordinates"] = (lat, lon)
            form_data["city"] = result.get("city", "")
            
            address_field.value = result["display_name"]
            form_data["address"] = result["display_name"]
            
            map_url = None
            
            # OSM tiles
            try:
                map_url = MapsService.get_static_map_url(lat, lon, zoom=15, width=500, height=250)
                print(f"[INFO] Using primary map URL: {map_url}")
            except Exception as e:
                print(f"[ERROR] Primary map failed: {e}")
            
            # alternative service
            if not map_url:
                try:
                    map_url = MapsService.get_static_map_url_alternative(lat, lon, zoom=15, width=500, height=250)
                    print(f"[INFO] Using alternative map URL: {map_url}")
                except Exception as e:
                    print(f"[ERROR] Alternative map failed: {e}")
            
            if map_url:
                dummy_map.content = ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                    controls=[
                        ft.Image(
                            src=map_url,
                            width=500,
                            height=250,
                            fit=ft.ImageFit.COVER,
                            border_radius=20,
                            error_content=ft.Column(
                                alignment=ft.MainAxisAlignment.CENTER,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Icon(ft.Icons.MAP, size=40, color="#0066FF"),
                                    ft.Text(
                                        f"Location found:",
                                        size=14,
                                        weight="bold",
                                        color="#161616",
                                        font_family="SFPro",
                                    ),
                                    ft.Text(
                                        f"Lat: {lat:.6f}, Lon: {lon:.6f}",
                                        size=12,
                                        color="#666666",
                                        font_family="SFPro",
                                    ),
                                    ft.Text(
                                        f"Zoom: 15",
                                        size=10,
                                        color="#999999",
                                        font_family="SFPro",
                                    ),
                                ],
                            ),
                        ),
                    ],
                )
            else:
                dummy_map.content = ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.LOCATION_ON, size=40, color="#0066FF"),
                        ft.Text(
                            "Location found!",
                            size=14,
                            weight="bold",
                            color="#0066FF",
                            font_family="SFPro",
                        ),
                        ft.Text(
                            f"Latitude: {lat:.6f}",
                            size=12,
                            color="#666666",
                            font_family="SFPro",
                        ),
                        ft.Text(
                            f"Longitude: {lon:.6f}",
                            size=12,
                            color="#666666",
                            font_family="SFPro",
                        ),
                        ft.Text(
                            "(Map preview unavailable)",
                            size=10,
                            color="#999999",
                            font_family="SFPro",
                            italic=True,
                        ),
                    ],
                )
            
            page.update()
        else:
            dummy_map.content = ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.LOCATION_OFF, size=40, color="#FF0000"),
                    ft.Text(
                        "Address not found. Try again.",
                        size=12,
                        color="#FF0000",
                        font_family="SFPro",
                    ),
                ],
            )
            page.update()

    # ------------------- Dummy Handlers -------------------
    def upload_image(e):
        print("UPLOAD IMAGE CLICKED")

    def submit_form(e):
        print("SUBMIT FORM CLICKED")
        print(f"Form data: {form_data}")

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
        on_change=lambda e: form_data.update({"title": e.control.value}),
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
        on_change=lambda e: form_data.update({"description": e.control.value}),
    )

    address_search = ft.TextField(
        hint_text="Search your address (e.g., Jl. Merdeka, Bandung)",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        prefix_icon=ft.Icons.SEARCH,
        height=48,
        text_size=14,
        text_style=ft.TextStyle(color="#161616"),
        hint_style=ft.TextStyle(color="#9E9E9E"),
        content_padding=15,
        on_submit=on_search_address_change,
    )

    address_field = ft.TextField(
        hint_text="Will be auto-filled from search above",
        bgcolor="#FAFAFA",
        border_color="#D4D4D4",
        border_radius=30,
        height=48,
        text_size=14,
        text_style=ft.TextStyle(color="#161616"),
        hint_style=ft.TextStyle(color="#9E9E9E"),
        content_padding=15,
        on_change=lambda e: form_data.update({"address": e.control.value}),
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
        on_change=lambda e: form_data.update({"additional_detail": e.control.value}),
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
        on_change=lambda e: form_data.update({"email": e.control.value}),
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
        on_change=lambda e: form_data.update({"phone": e.control.value}),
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
        on_change=lambda e: form_data.update({"needed_items": e.control.value}),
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

    # ----------------------- Map Container -------------------------
    dummy_map = ft.Container(
        width=500,
        height=250,
        bgcolor="#EAEAEA",
        border_radius=20,
        alignment=ft.alignment.center,
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.MAP_OUTLINED, size=40, color="#999999"),
                ft.Text(
                    "Search an address to view map",
                    size=12,
                    color="#999999",
                    font_family="SFPro",
                ),
            ],
        ),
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
                ft.Container(height=10),
                dummy_map,
                ft.Container(height=10),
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