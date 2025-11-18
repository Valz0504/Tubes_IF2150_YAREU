import flet as ft
from pages.home import HomePage
from pages.donate_funds import DonateFundsPage
from pages.donate_goods import DonateGoodsPage
from components.layout import Layout


def main(page: ft.Page):
    """
    Main application entry point
    Handles routing and page configuration
    """

    # ==================== PAGE CONFIGURATION ====================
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

    # Center window on screen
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
    def route_change(e):
        """
        Handle route changes
        Clears existing views and loads the appropriate page
        """
        try:
            page.views.clear()

            # Route mapping
            if page.route == "/":
                page.views.append(HomePage(page))

            elif page.route == "/shop":
                page.views.append(
                    Layout(
                        page=page,
                        route="/shop",
                        children=[
                            ft.Container(
                                content=ft.Text(
                                    "Shop Page - Coming Soon",
                                    size=32,
                                    color="#FFFFFF",
                                ),
                                alignment=ft.alignment.center,
                                expand=True,
                            )
                        ],
                    )
                )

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

            # Show error page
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
        """
        Handle back navigation
        """
        if len(page.views) <= 1:
            page.go("/")
            return

        page.views.pop()
        page.go(page.views[-1].route)

    # ==================== EVENT HANDLERS ====================
    page.on_route_change = route_change
    page.on_view_pop = view_pop

    # ==================== INITIAL ROUTE ====================
    try:
        page.go("/")  # Navigate to home page
    except Exception as e:
        print(f"Error in initial navigation: {e}")
        import traceback

        traceback.print_exc()


# ==================== APP ENTRY POINT ====================
if __name__ == "__main__":
    ft.app(target=main)
