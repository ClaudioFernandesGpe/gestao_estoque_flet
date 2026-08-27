import flet as ft
# from ..models.database import get_connection
from app.views.home_view import HomeView

class ProductsView:
    def __init__(self, page: ft.Page):
        self.page = page
        
        self.product_name= ft.TextField(label= "Produto")
        self.product_price= ft.TextField(label= "Preço")
        self.product_quantity = ft.TextField(label= "Quantidade")
        
        self.page.padding= 20
        
        self.page.vertical_alignment = ft.MainAxisAlignment.START
        self.page.horizontal_alignment= ft.CrossAxisAlignment.CENTER
        
    def build(self):
        self.page.controls.clear()
        
        self.page.appbar = ft.AppBar(
            title= ft.Text("Produtos", size=24, weight= "bold"),
            leading= ft.IconButton(ft.Icons.ARROW_BACK, on_click= lambda e: self._go_back(e))
        )
        
        self.page.add(
            ft.SafeArea(  
                expand= True,              
                content= ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing= 12,
                        controls= [
                            self.product_name,
                            self.product_price,
                            self.product_quantity,
                            ft.Button("Cadastrar", on_click= lambda e: self._register_product(e))                       
                    ],
                )               
            )
        )
        
        self.page.update()
        
    def _register_product(self, e):
        ...
        
    def _go_back(self, e):
        home= HomeView(self.page)
        home.build()