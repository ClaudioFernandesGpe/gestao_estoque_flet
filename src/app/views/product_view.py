import flet as ft
# from ..models.database import get_connection
from app.views.home_view import HomeView

class ProductsView:
    def __init__(self, page: ft.Page):
        self.page = page
        
        self.product_name= ft.TextField(label= "Produto", width= 450, border=ft.InputBorder.UNDERLINE, filled=True, bgcolor=ft.Colors.GREY_800, color=ft.Colors.LIGHT_GREEN_800, border_color= ft.Colors.LIGHT_GREEN_800, cursor_color= ft.Colors.LIGHT_GREEN_800)
        self.product_price= ft.TextField(label= "Preço", width= 150, border=ft.InputBorder.UNDERLINE, filled=True, bgcolor=ft.Colors.GREY_800, color=ft.Colors.LIGHT_GREEN_800, border_color= ft.Colors.LIGHT_GREEN_800, cursor_color= ft.Colors.LIGHT_GREEN_800)
        self.product_quantity = ft.TextField(label= "Quantidade", width= 150, border=ft.InputBorder.UNDERLINE, filled=True, bgcolor=ft.Colors.GREY_800, color=ft.Colors.LIGHT_GREEN_800, border_color= ft.Colors.LIGHT_GREEN_800, cursor_color= ft.Colors.LIGHT_GREEN_800)
        
        self.page.padding= 20
        
        self.page.vertical_alignment = ft.MainAxisAlignment.START
        self.page.horizontal_alignment= ft.CrossAxisAlignment.CENTER
        
    def build(self):
        self.page.controls.clear()
        
        self.page.appbar = ft.AppBar(
            title= ft.Text("Produtos", size=24, weight= "bold"),
            leading= ft.IconButton(ft.Icons.ARROW_BACK, on_click= lambda e: self._go_back(e)),
            bgcolor= ft.Colors.GREY_900,
            color= ft.Colors.LIGHT_GREEN_800
        )
        
        self.page.add(
            ft.SafeArea(  
                expand= True,              
                content= ft.Column(
                        expand= True,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing= 12,
                        controls= [
                            ft.Row(
                                alignment= ft.CrossAxisAlignment.CENTER,
                                controls= [
                                self.product_name,
                                self.product_price,
                                self.product_quantity,
                                ]
                            ),
                            ft.Row(
                                alignment= ft.CrossAxisAlignment.CENTER,
                                controls= [
                                    ft.Button("Cadastrar Produto", bgcolor=ft.Colors.SURFACE, elevation= 12, on_click= lambda e: self._register_product(e)) 
                                ])                      
                        ]
                ),
            )
        )
        
        self.page.update()
        
    def _register_product(self, e):
        name = self.product_name.value.strip()       
        try:
            price = float(self.product_price.value.strip())
            quantity = int(self.quantity.value.strip())
        except:
            print("O preço e a quantidade devem ser números.")
        
    def _go_back(self, e):
        home= HomeView(self.page)
        home.build()