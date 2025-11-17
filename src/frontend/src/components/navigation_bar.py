import flet as ft
import os

def NavigationBar(on_nav):
    """
    Fixed Navigation Bar with Apple-like styling
    - Fixed position at top
    - Rounded radius 99 (pill shape)
    - Dark theme #161616
    - Login & Register buttons (placeholder)
    """

    logo_path = os.path.join(os.path.dirname(__file__), "..", "assets", "ui", "logo.png")

    return ft.Container(
        content=ft.Row(
            controls=[
                # Logo
                ft.Image(
                    # src="assets/ui/logo.png",
                    src=logo_path,
                    width=120,
                    height=40,
                    fit=ft.ImageFit.CONTAIN,
                    error_content=ft.Text(
                        "YAREU",
                        size=24,
                        weight=ft.FontWeight.W_700,
                        color="#0088ff",
                    ),
                ),
                
                # Spacer
                ft.Container(expand=True),
                
                # Navigation Menu
                ft.TextButton(
                    "Home",
                    on_click=lambda e: on_nav("/"),
                    style=ft.ButtonStyle(
                        color="#161616",
                    ),
                ),
                ft.TextButton(
                    "Shop",
                    on_click=lambda e: on_nav("/shop"),
                    style=ft.ButtonStyle(
                        color="#B3B3B3",
                    ),
                ),
                ft.TextButton(
                    "Donation",
                    on_click=lambda e: on_nav("/donation"),
                    style=ft.ButtonStyle(
                        color="#B3B3B3",
                    ),
                ),
                
                # Spacer
                ft.Container(expand=True),
                
                # Auth Buttons (Placeholder)
                ft.TextButton(
                    "Login",
                    on_click=lambda e: print("Login clicked - Not implemented yet"),
                    style=ft.ButtonStyle(
                        color="#B3B3B3",
                    ),
                ),
                ft.Container(
                    content=ft.Text(
                        "Register",
                        size=14,
                        weight=ft.FontWeight.W_500,
                        color="#FFFFFF",
                    ),
                    padding=ft.padding.symmetric(horizontal=20, vertical=10),
                    bgcolor="#0088ff",
                    border_radius=20,
                    ink=True,
                    on_click=lambda e: print("Register clicked - Not implemented yet"),
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        width=1200,
        padding=ft.padding.symmetric(horizontal=40, vertical=16),
        bgcolor="#ffffff",
        border_radius=99,
        # shadow=ft.BoxShadow(
        #     color="#00000044",
        #     blur_radius=20,
        #     offset=ft.Offset(0, 4),
        # ),
    )