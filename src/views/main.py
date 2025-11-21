import flet as ft
import os
from pages.home import HomePage
from pages.donate_funds import DonateFundsPage
from pages.donate_goods import DonateGoodsPage
from pages.shop import ShopPage
from pages.login import LoginPage
from pages.register import RegisterPage
from components.layout import Layout

#constants
# ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
# ASSETS_UI = os.path.join(ASSETS_DIR, "ui")
# APP_ICON_PATH = os.path.join(ASSETS_UI, "app_icon.png")

icon_path = os.path.join(os.path.dirname(__file__), "assets", "ui", "app_icon.png")

def main(page: ft.Page):

    # PAGE CONFIGURATION
    page.title = "YAREU - Your Action to Reuse & Unite"
    page.bgcolor = "#161616"
    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO

    page.window.width = 1440
    page.window.height = 900
    page.window.min_width = 1440
    page.window.min_height = 900
    page.window.resizable = True

    # page.window.icon = APP_ICON_PATH
    print("DEBUG ICON PATH:", icon_path)
    print("FILE EXISTS:", os.path.exists(icon_path))
    page.window.icon = icon_path

    page.window.center()

    # Between page transition + font-family
    FONT_SFPRO_PATH = "assets/fonts/SF-Pro-Display-Regular.otf"
    page.fonts = {"SFPro": FONT_SFPRO_PATH}
    page.theme = ft.Theme(
        font_family="SFPro",
        page_transitions=ft.PageTransitionsTheme(
            android=ft.PageTransitionTheme.OPEN_UPWARDS,
            ios=ft.PageTransitionTheme.CUPERTINO,
            macos=ft.PageTransitionTheme.FADE_UPWARDS,
            linux=ft.PageTransitionTheme.ZOOM,
            windows=ft.PageTransitionTheme.NONE
        )
    )

    # ==================== ROUTING ====================
    # ROUTING
    def route_change(e):
        try:
            page.views.clear()

            #route mapping
            if page.route == "/":
                page.views.append(HomePage(page))

            elif page.route == "/shop":
                page.views.append(ShopPage(page))

            elif page.route == "/donation":
                page.views.append(
                    Layout(
                        page=page,
                        route="/donation",
                        children=[
                            ft.Container(
                                content=ft.Text(
                                    "Donation Page - Coming Soon",
                                    size=32,
                                    color="#FFFFFF",
                                ),
                                alignment=ft.alignment.center,
                                expand=True,
                            )
                        ],
                    )
                )
                
            elif page.route == "/login":
                page.views.append(LoginPage(page))

            elif page.route == "/register":
                page.views.append(RegisterPage(page))

            elif page.route == "/donation/funds":
                page.views.append(DonateFundsPage(page))

            elif page.route == "/donation/goods":
                page.views.append(DonateGoodsPage(page))

            else:
                # 404 - Route not found
                page.views.append(
                    ft.View(
                        route="/404",
                        controls=[
                            ft.Container(
                                content=ft.Column(
                                    controls=[
                                        ft.Text(
                                            "404",
                                            size=72,
                                            weight=ft.FontWeight.W_700,
                                            color="#0088ff",
                                        ),
                                        ft.Text(
                                            "Page Not Found",
                                            size=24,
                                            color="#B3B3B3",
                                        ),
                                        ft.Container(height=20),
                                        ft.ElevatedButton(
                                            "Go Home",
                                            bgcolor="#0088ff",
                                            color="#FFFFFF",
                                            on_click=lambda e: page.go("/"),
                                        ),
                                    ],
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                    spacing=10,
                                ),
                                alignment=ft.alignment.center,
                                expand=True,
                            )
                        ],
                        bgcolor="#161616",
                    )
                )

            page.update()

        except Exception as e:
            print(f"Error in route_change: {e}")
            import traceback

            traceback.print_exc()

            # show error page
            page.views.clear()
            page.views.append(
                ft.View(
                    route="/error",
                    controls=[
                        ft.Container(
                            content=ft.Column(
                                controls=[
                                    ft.Text(
                                        "Error Loading Page",
                                        size=32,
                                        color="#FF0000",
                                    ),
                                    ft.Text(
                                        str(e),
                                        size=14,
                                        color="#B3B3B3",
                                    ),
                                    ft.Container(height=20),
                                    ft.ElevatedButton(
                                        "Go Home",
                                        bgcolor="#0088ff",
                                        color="#FFFFFF",
                                        on_click=lambda e: page.go("/"),
                                    ),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=10,
                            ),
                            alignment=ft.alignment.center,
                            expand=True,
                        )
                    ],
                    bgcolor="#161616",
                )
            )
            page.update()

    def view_pop(e):
        if len(page.views) <= 1:
            page.go("/")
            return

        page.views.pop()
        page.go(page.views[-1].route)

    # EVENT HANDLERS
    page.on_route_change = route_change
    page.on_view_pop = view_pop

    # INITIAL ROUTE
    try:
        page.go("/")  # nav ke home page
    except Exception as e:
        print(f"Error in initial navigation: {e}")
        import traceback

        traceback.print_exc()


if __name__ == "__main__":
    ft.app(target=main)