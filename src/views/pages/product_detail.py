import flet as ft
import os
import time
from components.navigation_bar import NavigationBar
from components.footer_black import Footer_black

# Constants
ASSETS_DIR = os.path.join(os.path.dirname(__file__), "..", "assets")
ASSETS_UI = os.path.join(ASSETS_DIR, "ui")
FONT_SFPRO_PATH = os.path.join(ASSETS_DIR, "fonts", "SF-Pro-Display-Regular.otf")

# Extended dummy product data with full details
DUMMY_PRODUCTS_DETAIL = [
    {
        "id": 1,
        "name": "Loose Fit Jacket with Detail Pocket",
        "price": 699000,
        "category": "Jacket",
        "seller": "Jason Edward",
        "images": ["placeholder1", "placeholder2", "placeholder3"],
        "description": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Phasellus ac accumsan quam. Praesent tincidunt molestie tellus, vitae vestibulum nibh molestie ac. Morbi sodales posuere justo, sed consectetur risus faucibus sed. Nullam id velit vel lacus aliquet porttitor euis et nulla. Aliquam volutpat ut augue ac ultrices. In et tempor mauris, sit amet vulputate dolor. Quisque porttitor ex nec porttitor ultum corporet.",
        "shipping_info": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Phasellus ac accumsan quam. Praesent tincidunt molestie tellus, vitae vestibulum nibh molestie ac. Morbi sodales posuere justo, sed consectetur risus faucibus sed. Nullam id velit vel lacus aliquet porttitor euis et nulla. Aliquam volutpat ut augue ac ultrices. In et tempor mauris, sit amet vulputate dolor. Quisque porttitor ex nec porttitor ultum corporet."
    },
    {
        "id": 2,
        "name": "Jacket Holder lorem ipsum bla bla",
        "price": 49000,
        "category": "Laptop",
        "seller": "Sarah Mitchell",
        "images": ["placeholder1", "placeholder2", "placeholder3"],
        "description": "High-quality laptop holder with ergonomic design. Perfect for your workspace setup. Durable materials ensure long-lasting use.",
        "shipping_info": "Free shipping for orders over IDR100.000. Standard delivery takes 3-5 business days. Express shipping available at checkout."
    },
    {
        "id": 3,
        "name": "Phone Holder lorem ipsum bla bla",
        "price": 49000,
        "category": "Shoes",
        "seller": "Michael Chen",
        "images": ["placeholder1", "placeholder2", "placeholder3"],
        "description": "Comfortable and stylish shoes for everyday wear. Made with premium materials. Available in multiple sizes.",
        "shipping_info": "Ships within 24 hours. Free returns within 30 days. International shipping available."
    },
    {
        "id": 4,
        "name": "Phone Holder lorem ipsum bla bla",
        "price": 49000,
        "category": "Book",
        "seller": "Emma Johnson",
        "images": ["placeholder1", "placeholder2", "placeholder3"],
        "description": "A fascinating book that will keep you engaged from start to finish. Well-preserved condition, perfect for collectors and readers alike.",
        "shipping_info": "Careful packaging to ensure book arrives in perfect condition. Delivery within 5-7 business days."
    },
    {
        "id": 5,
        "name": "Phone Holder lorem ipsum bla bla",
        "price": 49000,
        "category": "Pants",
        "seller": "David Wilson",
        "images": ["placeholder1", "placeholder2", "placeholder3"],
        "description": "Comfortable pants with modern fit. Suitable for casual and semi-formal occasions. Easy to care for and maintain.",
        "shipping_info": "Standard shipping included. Try at home with our 14-day return policy."
    },
]

# Extend with more products for recommendations
for i in range(6, 22):
    DUMMY_PRODUCTS_DETAIL.append({
        "id": i,
        "name": f"Product {i} lorem ipsum bla bla",
        "price": 49000,
        "category": ["Jacket", "Laptop", "Shoes", "Book", "Pants"][i % 5],
        "seller": ["Jason Edward", "Sarah Mitchell", "Michael Chen", "Emma Johnson", "David Wilson"][i % 5],
        "images": ["placeholder1", "placeholder2", "placeholder3"],
        "description": f"Quality product number {i}. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Great condition and ready to use.",
        "shipping_info": "Fast and reliable shipping. Free delivery for orders above IDR100.000."
    })


def ProductDetailPage(page: ft.Page, product_id: int, from_page: int = 1, from_category: str = "All") -> ft.View:
    page.fonts = {"SFPro": FONT_SFPRO_PATH}
    
    # Find product by ID
    product = next((p for p in DUMMY_PRODUCTS_DETAIL if p["id"] == product_id), None)
    
    if not product:
        # Product not found, redirect to shop
        page.go("/shop")
        return
    
    # State management
    current_image_index = ft.Ref[int]()
    current_image_index.current = 0
    description_expanded = ft.Ref[bool]()
    description_expanded.current = False
    shipping_expanded = ft.Ref[bool]()
    shipping_expanded.current = False
    
    # Auto-carousel timer
    carousel_interval = 3.5
    
    # IMAGE GALLERY
    def create_main_image():
        return ft.Container(
            content=ft.Icon(
                name=ft.Icons.IMAGE_OUTLINED,
                size=120,
                color="#CCCCCC",
            ),
            width=400,
            height=480,
            bgcolor="#E8E8E8",
            border_radius=54,
            alignment=ft.alignment.center,
        )
    
    main_image = ft.Ref[ft.Container]()
    
    def create_thumbnail(index):
        is_active = current_image_index.current == index
        return ft.Container(
            content=ft.Icon(
                name=ft.Icons.IMAGE_OUTLINED,
                size=30,
                color="#999999" if is_active else "#CCCCCC",
            ),
            width=100,
            height=100,
            bgcolor="#F5F5F5" if is_active else "#E8E8E8",
            border_radius=30,
            border=ft.border.all(3, "#0088ff" if is_active else "transparent"),
            alignment=ft.alignment.center,
            ink=True,
            on_click=lambda e, idx=index: change_image(idx),
        )
    
    thumbnails_row = ft.Ref[ft.Row]()
    
    def change_image(index):
        current_image_index.current = index
        update_thumbnails()
        page.update()
    
    def update_thumbnails():
        thumbnails_row.current.controls = [
            create_thumbnail(i) for i in range(len(product["images"]))
        ]
    
    def auto_carousel(e):
        while True:
            time.sleep(carousel_interval)
            if current_image_index.current < len(product["images"]) - 1:
                current_image_index.current += 1
            else:
                current_image_index.current = 0
            update_thumbnails()
            page.update()
    
    # Start auto-carousel in background
    import threading
    carousel_thread = threading.Thread(target=auto_carousel, daemon=True)
    carousel_thread.start()
    
    image_gallery = ft.Column(
        controls=[
            ft.Container(
                ref=main_image,
                content=create_main_image(),
            ),
            ft.Container(height=15),
            ft.Row(
                ref=thumbnails_row,
                controls=[create_thumbnail(i) for i in range(len(product["images"]))],
                spacing=10,
            ),
        ],
        spacing=0,
    )
    
    # PRODUCT INFO SECTION
    product_info = ft.Column(
        controls=[
            # Category badge
            ft.Container(height=30),
            ft.Container(
                content=ft.Text(
                    product["category"],
                    size=14,
                    weight=ft.FontWeight.W_600,
                    color="#000000",
                ),
                padding=ft.padding.symmetric(horizontal=15, vertical=3),
                border=ft.border.all(1, "#000000"),
                border_radius=30,
                width=None,
            ),
            # Product name
            ft.Text(
                product["name"],
                size=42,
                weight=ft.FontWeight.W_700,
                font_family="SFPro",
                color="#000000",
                max_lines=3,
            ),
            ft.Container(height=10),
            # Seller info
            ft.Text(
                f"by {product['seller']}",
                size=14,
                weight=ft.FontWeight.W_400,
                font_family="SFPro",
                color="#666666",
            ),
            ft.Container(height=20),
            # Price
            ft.Text(
                f"IDR{product['price']:,}".replace(',', '.'),
                size=32,
                weight=ft.FontWeight.W_700,
                font_family="SFPro",
                color="#0088ff",
            ),
            ft.Container(height=170),
            # Action buttons
            ft.Row(
                controls=[
                    ft.OutlinedButton(
                        content=ft.Text(
                            "Add to Cart",
                            size=14,
                            weight=ft.FontWeight.W_500,
                            color="#161616",
                        ),
                        width=170,
                        height=40,
                        style=ft.ButtonStyle(
                            shape=ft.RoundedRectangleBorder(radius=54),
                            side=ft.BorderSide(1.5, "#000000"),
                        ),
                        on_click=lambda e: print(f"Add to cart: {product['name']}"),
                    ),
                    ft.OutlinedButton(
                        content=ft.Text(
                            "Trade In",
                            size=14,
                            weight=ft.FontWeight.W_500,
                            color="#161616",
                        ),
                        width=170,
                        height=40,
                        style=ft.ButtonStyle(
                            shape=ft.RoundedRectangleBorder(radius=54),
                            side=ft.BorderSide(1.5, "#000000"),
                        ),
                        on_click=lambda e: print(f"Trade in: {product['name']}"),
                    ),
                ],
                spacing=15,
            ),
            ft.Container(height=15),
            ft.ElevatedButton(
                content=ft.Text(
                    "Checkout",
                    size=14,
                    weight=ft.FontWeight.W_600,
                    color="#FFFFFF",
                ),
                width=355,
                height=40,
                bgcolor="#161616",
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=54),
                ),
                on_click=lambda e: page.go("/checkout"),
            ),
        ],
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.START,
    )
    
    # COLLAPSIBLE SECTIONS
    description_content = ft.Ref[ft.Container]()
    shipping_content = ft.Ref[ft.Container]()
    description_icon = ft.Ref[ft.Icon]()
    shipping_icon = ft.Ref[ft.Icon]()
    
    def toggle_description(e):
        description_expanded.current = not description_expanded.current
        description_content.current.height = None if description_expanded.current else 0
        description_content.current.visible = description_expanded.current
        description_icon.current.name = ft.Icons.KEYBOARD_ARROW_UP if description_expanded.current else ft.Icons.KEYBOARD_ARROW_DOWN
        page.update()
    
    def toggle_shipping(e):
        shipping_expanded.current = not shipping_expanded.current
        shipping_content.current.height = None if shipping_expanded.current else 0
        shipping_content.current.visible = shipping_expanded.current
        shipping_icon.current.name = ft.Icons.KEYBOARD_ARROW_UP if shipping_expanded.current else ft.Icons.KEYBOARD_ARROW_DOWN
        page.update()
    
    description_section = ft.Container(
        content=ft.Column(
            controls=[
                # Header
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Text(
                                "Description",
                                size=18,
                                weight=ft.FontWeight.W_700,
                                font_family="SFPro",
                                color="#000000",
                            ),
                            ft.Container(expand=True),
                            ft.Icon(
                                ref=description_icon,
                                name=ft.Icons.KEYBOARD_ARROW_DOWN,
                                size=24,
                                color="#000000",
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    padding=ft.padding.all(20),
                    ink=True,
                    on_click=toggle_description,
                ),
                # Content
                ft.Container(
                    ref=description_content,
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                product["description"],
                                size=14,
                                weight=ft.FontWeight.W_400,
                                font_family="SFPro",
                                color="#666666",
                            ),
                        ],
                        spacing=0,
                    ),
                    padding=ft.padding.only(left=20, right=20, bottom=20),
                    height=0,
                    visible=False,
                ),
            ],
            spacing=0,
        ),
        border=ft.border.all(1, "#E0E0E0"),
        border_radius=30,
    )
    
    shipping_section = ft.Container(
        content=ft.Column(
            controls=[
                # Header
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Text(
                                "Shipping & Delivery",
                                size=18,
                                weight=ft.FontWeight.W_700,
                                font_family="SFPro",
                                color="#000000",
                            ),
                            ft.Container(expand=True),
                            ft.Icon(
                                ref=shipping_icon,
                                name=ft.Icons.KEYBOARD_ARROW_DOWN,
                                size=24,
                                color="#000000",
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    padding=ft.padding.all(20),
                    ink=True,
                    on_click=toggle_shipping,
                ),
                # Content
                ft.Container(
                    ref=shipping_content,
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                product["shipping_info"],
                                size=14,
                                weight=ft.FontWeight.W_400,
                                font_family="SFPro",
                                color="#666666",
                            ),
                        ],
                        spacing=0,
                    ),
                    padding=ft.padding.only(left=20, right=20, bottom=20),
                    height=0,
                    visible=False,
                ),
            ],
            spacing=0,
        ),
        border=ft.border.all(1, "#E0E0E0"),
        border_radius=30,
    )
    
    # RECOMMENDATIONS
    def get_recommendations():
        same_category = [p for p in DUMMY_PRODUCTS_DETAIL 
                        if p["category"] == product["category"] and p["id"] != product_id]
        
        if len(same_category) >= 4:
            return same_category[:4]
        
        recommendations = same_category.copy()
        product_words = set(product["name"].lower().split())
        
        similar_products = []
        for p in DUMMY_PRODUCTS_DETAIL:
            if p["id"] != product_id and p not in recommendations:
                p_words = set(p["name"].lower().split())
                if product_words & p_words:
                    similar_products.append(p)
        
        recommendations.extend(similar_products[:4 - len(recommendations)])
        
        if len(recommendations) < 4:
            other_products = [p for p in DUMMY_PRODUCTS_DETAIL 
                            if p["id"] != product_id and p not in recommendations]
            recommendations.extend(other_products[:4 - len(recommendations)])
        
        return recommendations[:4]
    
    def create_recommendation_card(rec_product):
        return ft.Container(
            content=ft.Column(
                controls=[
                    # Product image
                    ft.Container(
                        content=ft.Icon(
                            name=ft.Icons.IMAGE_OUTLINED,
                            size=60,
                            color="#CCCCCC",
                        ),
                        width=250,
                        height=200,
                        bgcolor="#E8E8E8",
                        border_radius=15,
                        alignment=ft.alignment.center,
                        ink=True,
                        on_click=lambda e, p=rec_product: page.go(f"/product/{p['id']}"),
                    ),
                    ft.Container(height=12),
                    # Product name
                    ft.Container(
                        content=ft.Text(
                            rec_product["name"],
                            size=16,
                            weight=ft.FontWeight.W_600,
                            font_family="SFPro",
                            color="#000000",
                            max_lines=2,
                            overflow=ft.TextOverflow.ELLIPSIS,
                        ),
                        ink=True,
                        on_click=lambda e, p=rec_product: page.go(f"/product/{p['id']}"),
                    ),
                    ft.Container(height=4),
                    # Price
                    ft.Text(
                        f"IDR{rec_product['price']:,}".replace(',', '.'),
                        size=18,
                        weight=ft.FontWeight.W_700,
                        font_family="SFPro",
                        color="#0088ff",
                    ),
                    ft.Container(height=12),
                    # Buttons
                    ft.Row(
                        controls=[
                            ft.OutlinedButton(
                                content=ft.Text(
                                    "Add to Cart",
                                    size=12,
                                    weight=ft.FontWeight.W_500,
                                    color="#161616",
                                ),
                                width=115,
                                style=ft.ButtonStyle(
                                    shape=ft.RoundedRectangleBorder(radius=15),
                                    side=ft.BorderSide(1, "#000000"),
                                    padding=ft.padding.symmetric(horizontal=8, vertical=10),
                                ),
                                on_click=lambda e, p=rec_product: print(f"Add to cart: {p['name']}"),
                            ),
                            ft.ElevatedButton(
                                content=ft.Text(
                                    "Checkout",
                                    size=12,
                                    weight=ft.FontWeight.W_600,
                                    color="#FFFFFF",
                                ),
                                width=115,
                                bgcolor="#000000",
                                style=ft.ButtonStyle(
                                    shape=ft.RoundedRectangleBorder(radius=15),
                                    padding=ft.padding.symmetric(horizontal=8, vertical=10),
                                ),
                                on_click=lambda e: page.go("/checkout"),
                            ),
                        ],
                        spacing=10,
                        alignment=ft.MainAxisAlignment.START,
                    ),
                ],
                spacing=0,
                horizontal_alignment=ft.CrossAxisAlignment.START,
            ),
            padding=ft.padding.all(15),
            width=280,
        )
    
    recommendations = get_recommendations()
    recommendations_section = ft.Column(
        controls=[
            ft.Text(
                "You might also like",
                size=32,
                weight=ft.FontWeight.W_700,
                font_family="SFPro",
                color="#000000",
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Container(height=30),
            ft.Row(
                controls=[create_recommendation_card(p) for p in recommendations],
                spacing=20,
                alignment=ft.MainAxisAlignment.CENTER,
            ),
        ],
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )
    
    # BACK BUTTON - Always go to /shop
    back_button = ft.Container(
        content=ft.Icon(
            name=ft.Icons.CHEVRON_LEFT,
            size=60,
            color="#161616",
        ),
        # width=50,
        # height=50,
        # border_radius=25,
        # bgcolor="#F5F5F5",
        alignment=ft.alignment.center,
        ink=True,
        on_click=lambda e: page.go("/shop"),
        # margin=ft.margin.only(left=20),
    )
    
    footer = Footer_black()
    nav_bar = NavigationBar(on_nav=lambda route: page.go(route), active="/shop")
    
    product_detail_section = ft.Container(
        content=ft.Row(
            controls=[
                image_gallery,
                ft.Container(width=50),
                product_info,
            ],
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.START,
            spacing=0,
        ),
        width=1150,
    )
    
    info_sections = ft.Container(
        content=ft.Column(
            controls=[
                description_section,
                ft.Container(height=20),
                shipping_section,
            ],
            spacing=0,
        ),
        width=1150,
    )
    
    recommendations_container = ft.Container(
        content=recommendations_section,
        width=1400,
        padding=ft.padding.symmetric(vertical=60),
    )
    
    scrollable_content = ft.Column(
        controls=[
            ft.Container(height=30),
            product_detail_section,
            ft.Container(height=40),
            info_sections,
            ft.Container(height=20),
            recommendations_container,
            ft.Container(height=40),
        ],
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )
    
    main_content = ft.Stack(
        controls=[
            ft.Column(
                controls=[
                    ft.Container(
                        content=scrollable_content,
                        expand=True,
                    ),
                    footer,
                ],
                spacing=0,
                scroll=ft.ScrollMode.AUTO,
                expand=True,
            ),
            ft.Container(
                content=back_button,
                left=40,
                top=40,
            ),
        ],
        expand=True,
    )
    
    return ft.View(
        route=f"/product/{product_id}",
        appbar=nav_bar,
        controls=[ft.SafeArea(content=main_content, expand=True)],
        bgcolor="#FFFFFF",
        padding=0,
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )