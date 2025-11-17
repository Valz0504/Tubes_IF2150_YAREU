import flet as ft
import os
from components.navigation_bar import NavigationBar
from components.footer import Footer

# Constants
# ASSETS_UI = "assets/ui/"
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
ASSETS_UI = os.path.join(ASSETS_DIR, "ui")
FONT_SFPRO_PATH = "assets/fonts/SF-Pro-Display-Regular.otf"

# Image paths
HERO_CURVE_PATH = os.path.join(ASSETS_UI, "hero_curve.png")

def HomePage(page: ft.Page) -> ft.View:
    """
    YAREU Homepage - Apple-like Design
    """
    
    # Register fonts
    page.fonts = {"SFPro": FONT_SFPRO_PATH}
    
    # ==================== COMPONENTS ====================
    
    # Navigation Bar (Fixed Top)
    nav_bar = NavigationBar(on_nav=lambda route: page.go(route))

    # Hero Section
    hero_section = ft.Container(
        content=ft.Column(
            controls=[
                # Top spacing
                ft.Container(height=40),
                
                # Hero Curve Image
                ft.Image(
                    # src=f"{ASSETS_UI}hero_curve.png",
                    src=HERO_CURVE_PATH,
                    width=900,
                    height=300,
                    fit=ft.ImageFit.CONTAIN,
                ),
                
                ft.Container(height=20),
                
                # Hero Text
                ft.Column(
                    controls=[
                        ft.Text(
                            "Your Action to",
                            size=48,
                            weight=ft.FontWeight.W_400,
                            font_family="SFPro",
                            color="#FFFFFF",
                            text_align=ft.TextAlign.CENTER,
                        ),
                        ft.Container(height=-20),
                        ft.Row(
                            controls=[
                                ft.Text(
                                    "Reuse",
                                    size=56,
                                    weight=ft.FontWeight.W_700,
                                    font_family="SFPro",
                                    color="#0088ff",
                                ),
                                ft.Text(
                                    " & ",
                                    size=56,
                                    weight=ft.FontWeight.W_400,
                                    font_family="SFPro",
                                    color="#FFFFFF",
                                ),
                                ft.Text(
                                    "Unite",
                                    size=56,
                                    weight=ft.FontWeight.W_700,
                                    font_family="SFPro",
                                    color="#0088ff",
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.CENTER,
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=0,
                ),
                
                # Bottom spacing
                ft.Container(height=50),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0,
        ),
        width=1200,
        alignment=ft.alignment.center,
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_center,
            end=ft.alignment.bottom_center,
            colors=["#1a1a1a", "#161616"],
        ),
    )
    
    # Shop Card (Dark with Blur)
    shop_card = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "Shop",
                    size=48,
                    weight=ft.FontWeight.W_700,
                    font_family="SFPro",
                    color="#0088ff",
                ),
                ft.Container(height=12),
                ft.Text(
                    "Buy, Sell, and Trade Preloved Items",
                    size=18,
                    weight=ft.FontWeight.W_600,
                    font_family="SFPro",
                    color="#FFFFFF",
                ),
                ft.Container(height=8),
                ft.Text(
                    "Explore a trusted marketplace where users can list items for sale, purchase preloved goods, "
                    "or submit trade-in offers. Integrated chat, secure transactions, and item documentation "
                    "ensure a smooth and transparent experience.",
                    size=14,
                    weight=ft.FontWeight.W_400,
                    font_family="SFPro",
                    color="#BDBDBD",
                ),
            ],
            spacing=0,
        ),
        width=1100,
        height=300,
        padding=ft.padding.all(40),
        margin=ft.margin.only(top=30, bottom=20),
        bgcolor="#2A2A2A",
        border_radius=60,
        shadow=ft.BoxShadow(
            color="#00000066",
            blur_radius=30,
            offset=ft.Offset(0, 10),
        ),
    )
    
    # Donation Card (White Solid)
    donation_card = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "Donation",
                    size=48,
                    weight=ft.FontWeight.W_700,
                    font_family="SFPro",
                    color="#0088ff",
                ),
                ft.Container(height=12),
                ft.Text(
                    "Donate Money or Goods to Verified Recipients",
                    size=18,
                    weight=ft.FontWeight.W_600,
                    font_family="SFPro",
                    color="#000000",
                ),
                ft.Container(height=8),
                ft.Text(
                    "Support meaningful causes by donating funds or sending physical goods. Upload item photos, "
                    "submit details easily, and track donation status — all through a streamlined and "
                    "accountable system.",
                    size=14,
                    weight=ft.FontWeight.W_400,
                    font_family="SFPro",
                    color="#666666",
                ),
            ],
            spacing=0,
        ),
        width=1100,
        height=300,
        padding=ft.padding.all(40),
        margin=ft.margin.only(top=20, bottom=30),
        bgcolor="#FFFFFF",
        border_radius=60,
        shadow=ft.BoxShadow(
            color="#00000033",
            blur_radius=30,
            offset=ft.Offset(0, 10),
        ),
    )
    
    # Footer (Fixed Bottom)
    footer = Footer()
    
    # ==================== LAYOUT ====================
    
    # Scrollable Content Area
    scrollable_content = ft.Container(
        content=ft.Column(
            controls=[
                hero_section,
                shop_card,
                donation_card,
                footer,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=0,
            scroll=ft.ScrollMode.AUTO,
        ),
        expand=True,
        alignment=ft.alignment.top_center,
    )
    
    # Main Page Layout
    page_layout = ft.Column(
        controls=[
            # Fixed Navigation Bar (Top)
            ft.Container(
                content=nav_bar,
                alignment=ft.alignment.center,
                padding=ft.padding.only(top=20, bottom=10),
            ),
            
            # Scrollable Content Area
            scrollable_content,
            
            # # Fixed Footer (Bottom)
            # ft.Container(
            #     content=footer,
            #     alignment=ft.alignment.center,
            #     padding=ft.padding.only(top=10, bottom=20),
            # ),
        ],
        spacing=0,
        expand=True,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )
    
    # Return View
    return ft.View(
        route="/",
        controls=[
            ft.Container(
                content=page_layout,
                width=1440,  # Fixed width to prevent gap
                alignment=ft.alignment.center,
                expand=True,
            )
        ],
        bgcolor="#161616",
        padding=0,
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )