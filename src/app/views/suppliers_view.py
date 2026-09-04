import flet as ft
from ..models.database import get_connection
from app.views.home_view import HomeView

class SuppliersView:
    def __init__(self, page: ft.Page):
        self.page = page
        
        self.supplier_name= ft.TextField(label= "Fornecedor", width= 450, border=ft.InputBorder.UNDERLINE, filled=True, bgcolor=ft.Colors.GREY_800, color=ft.Colors.LIGHT_GREEN_800, border_color= ft.Colors.LIGHT_GREEN_800, cursor_color= ft.Colors.LIGHT_GREEN_800)
        self.supplier_email= ft.TextField(label= "Email", width= 400, border=ft.InputBorder.UNDERLINE, filled=True, bgcolor=ft.Colors.GREY_800, color=ft.Colors.LIGHT_GREEN_800, border_color= ft.Colors.LIGHT_GREEN_800, cursor_color= ft.Colors.LIGHT_GREEN_800)
        self.supplier_phone = ft.TextField(label= "Telefone", width= 150, border=ft.InputBorder.UNDERLINE, filled=True, bgcolor=ft.Colors.GREY_800, color=ft.Colors.LIGHT_GREEN_800, border_color= ft.Colors.LIGHT_GREEN_800, cursor_color= ft.Colors.LIGHT_GREEN_800)
        
        self.page.padding= 20
        
        self.page.vertical_alignment = ft.MainAxisAlignment.START
        self.page.horizontal_alignment= ft.CrossAxisAlignment.CENTER
        
        self.suppliers_table= ft.DataTable(
            columns= [
                ft.DataColumn(ft.Text("Fornecedor")),
                ft.DataColumn(ft.Text("Email")),
                ft.DataColumn(ft.Text("Contato"))
            ],
            rows= []
        )
        
    def build(self):
        self.page.controls.clear()
        
        self.page.appbar = ft.AppBar(
            title= ft.Text("Fornecedores", size=24, weight= "bold"),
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
                                self.supplier_name,
                                self.supplier_email,
                                self.supplier_phone,
                                ]
                            ),
                            ft.Row(
                                alignment= ft.CrossAxisAlignment.CENTER,
                                controls= [
                                    ft.FilledButton(
                                        content= "Cadastrar Fornecedor",
                                        bgcolor= ft.Colors.LIGHT_GREEN_800,
                                        color= ft.Colors.WHITE,
                                        elevation= 8,
                                        on_click= self._register_supplier                      
                                    ),
                                ]),
                            ft.Divider(height= 4, color= "transparent"),
                            
                            ft.Text("Fornecedores Cadastrados", size= 24, weight= "bold", color= ft.Colors.LIGHT_GREEN_800),
                            
                            ft.Container(
                                content= ft.Column(
                                    controls= [
                                        self.suppliers_table
                                    ],
                                    scroll= ft.ScrollMode.AUTO,
                                ),
                                expand= True
                            )                                    
                        ],
                ),
            )
        )
        
        
        self._load_suppliers()
        
        self.page.update()
        
    def _register_supplier(self, e):
        name = self.supplier_name.value.strip()  
        email = self.supplier_email.value.strip()     
        phone = self.supplier_phone.value.strip()
        # try:
        #     price = float(self.supplier_price.value.strip())
        #     quantity = int(self.supplier_quantity.value.strip())
        # except:
        #     self.page.show_dialog(ft.SnackBar(ft.Text(f"Os campos preço e quantidade devem ser números!", color=ft.Colors.RED_800, weight= ft.FontWeight.W_600), duration= 2000, bgcolor= ft.Colors.RED_200))
        #     return
        
        if not name or not email or not phone:
            self.page.show_dialog(ft.SnackBar(ft.Text(f"Preencha todos os campos!", color=ft.Colors.RED_800, weight= ft.FontWeight.W_600), duration= 2000, bgcolor= ft.Colors.RED_200))
            return
            
        with get_connection() as conn:
            cursor = conn.cursor()
            
            cursor.execute(
                    "INSERT INTO suppliers(name, email, phone) VALUES (?, ?, ?)", (name, email, phone))
            conn.commit()
            
            self.supplier_name.value= ""
            self.supplier_email.value= ""
            self.supplier_phone.value= ""
            
            self._load_suppliers()
            
            self.page.update()

            self.page.show_dialog(ft.SnackBar(ft.Text("Fornecedor cadastrado com sucesso!", color= ft.Colors.GREEN_800, weight=ft.FontWeight.W_600), duration= 4000, bgcolor= ft.Colors.GREEN_200))
            
    def get_suppliers_list(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name, email, phone FROM suppliers")
        results = cursor.fetchall()
        conn.close()
        return results
    
    def _load_suppliers(self):
        suppliers= self.get_suppliers_list()
        
        self.suppliers_table.rows.clear()
        
        for name, email, phone in suppliers:
            self.suppliers_table.rows.append(
                ft.DataRow(
                    cells= [
                        ft.DataCell(ft.Text(name)),
                        ft.DataCell(ft.Text(email)),
                        ft.DataCell(ft.Text(phone))
                    ]
                )     
            )
            
    def _go_back(self, e):
        home= HomeView(self.page)
        home.build()