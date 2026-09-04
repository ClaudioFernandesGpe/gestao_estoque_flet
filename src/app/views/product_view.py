import flet as ft
from ..models.database import get_connection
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
        
        self.products_table= ft.DataTable(
            columns= [
                ft.DataColumn(ft.Text("Produto")),
                ft.DataColumn(ft.Text("Preço")),
                ft.DataColumn(ft.Text("Quantidade"))
            ],
            rows= []
        )
        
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
                                ft.FilledButton(
                                        content= "Cadastrar Produto",
                                        bgcolor= ft.Colors.LIGHT_GREEN_800,
                                        color= ft.Colors.WHITE,
                                        elevation= 8,
                                        on_click= self._register_product                      
                                    ),                                    
                                ]),
                            ft.Divider(height= 4, color= "transparent"),
                            
                            ft.Text("Produtos Cadastrados", size= 24, weight= "bold", color= ft.Colors.LIGHT_GREEN_800),
                            
                            ft.Container(
                                content= ft.Column(
                                    controls= [
                                        self.products_table
                                    ],
                                    scroll= ft.ScrollMode.AUTO,
                                ),
                                expand= True
                            )                                    
                        ],
                ),
            )
        )
        
        
        self._load_products()
        
        self.page.update()
        
    def _register_product(self, e):
        name = self.product_name.value.strip()       
        try:
            price = float(self.product_price.value.strip())
            quantity = int(self.product_quantity.value.strip())
        except:
            self.page.show_dialog(ft.SnackBar(ft.Text(f"Os campos preço e quantidade devem ser números!", color=ft.Colors.RED_800, weight= ft.FontWeight.W_600), duration= 2000, bgcolor= ft.Colors.RED_200))
            return
        
        if not name:
            self.page.show_dialog(ft.SnackBar(ft.Text(f"Preencha o nome do produto!", color=ft.Colors.RED_800, weight= ft.FontWeight.W_600), duration= 2000, bgcolor= ft.Colors.RED_200))
            return
            
        with get_connection() as conn:
            cursor = conn.cursor()
            
            cursor.execute(
                    "INSERT INTO products(name, price, quantity) VALUES (?, ?, ?)", (name, price, quantity))
            conn.commit()
            
            self.product_name.value= ""
            self.product_price.value= ""
            self.product_quantity.value= ""
            
            self._load_products()
            
            self.page.update()

            self.page.show_dialog(ft.SnackBar(ft.Text("Produto cadastrado com sucesso!", color= ft.Colors.GREEN_800, weight=ft.FontWeight.W_600), duration= 4000, bgcolor= ft.Colors.GREEN_200))
            
    def get_products_list(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name, price, quantity FROM products")
        results = cursor.fetchall()
        conn.close()
        return results
    
    def _load_products(self):
        products= self.get_products_list()
        
        self.products_table.rows.clear()
        
        for name, price, quantity in products:
            self.products_table.rows.append(
                ft.DataRow(
                    cells= [
                        ft.DataCell(ft.Text(name)),
                        ft.DataCell(ft.Text(f"R$ {price:.2f}")),
                        ft.DataCell(ft.Text(quantity))
                    ]
                )     
            )
            
    def _go_back(self, e):
        home= HomeView(self.page)
        home.build()