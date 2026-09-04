import flet as ft
from ..models.database import get_connection
from app.views.home_view import HomeView

class InventoryView:
    def __init__(self, page:ft.Page):
        self.page = page
        
        self.product_name= ft.Dropdown(label= "Produto", options= [], width= 400, border=ft.InputBorder.UNDERLINE, filled=True, bgcolor=ft.Colors.GREY_800, color=ft.Colors.LIGHT_GREEN_800, border_color= ft.Colors.LIGHT_GREEN_800)
        self.product_quantity_field= ft.TextField(label="Qtde.", width= 100, border=ft.InputBorder.UNDERLINE, filled=True, bgcolor=ft.Colors.GREY_800, color=ft.Colors.LIGHT_GREEN_800, border_color= ft.Colors.LIGHT_GREEN_800, cursor_color= ft.Colors.LIGHT_GREEN_800)
        
    def build(self):
        self.page.controls.clear()
        
        self.page.appbar = ft.AppBar(
            title= ft.Text("Estoque", size=24, weight= "bold"),
            leading= ft.IconButton(ft.Icons.ARROW_BACK, on_click= lambda e: self._go_back(e)),
            bgcolor= ft.Colors.GREY_900,
            color= ft.Colors.LIGHT_GREEN_800
        )
        
        self.page.add(
            ft.SafeArea(
                ft.Column(
                    controls= [
                        ft.Row(
                            alignment= ft.MainAxisAlignment.CENTER,
                            spacing= 16,
                            controls= [
                                self.product_name,
                                self.product_quantity_field
                            ],
                        ),
                        ft.Row(
                            alignment= ft.MainAxisAlignment.CENTER,
                            spacing= 16,
                            controls= [
                                ft.FilledButton(
                                    content= "Cadastrar Entrada",
                                    bgcolor= ft.Colors.GREEN_500,
                                    color= ft.Colors.WHITE,
                                    on_click= self._input_product                      
                                    ),
                                ft.FilledButton(
                                    content= "Cadastrar Saída",
                                    bgcolor= ft.Colors.RED_500,
                                    color= ft.Colors.WHITE,
                                    on_click= self._output_product 
                                )
                            ]
                        ),
                    ],
                ),
            ),
        )
            
        
        self.page.update()
        
    def _input_product(self):
        pass
    
    def _output_product(self):
        pass
        
    def _go_back(self, e):
        home= HomeView(self.page)
        home.build()