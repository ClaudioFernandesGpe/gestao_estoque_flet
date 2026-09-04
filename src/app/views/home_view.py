import flet as ft

class HomeView:
    def __init__(self, page: ft.Page):
        self.page = page
        
    def build(self):
        self.page.controls.clear()
        
        self.page.drawer = ft.NavigationDrawer(
            on_change= self._navigate,
            controls= [
                ft.Container(height= 50),
                ft.NavigationDrawerDestination(icon= ft.Icons.DASHBOARD, label="Dashboard", ),
                ft.NavigationDrawerDestination(icon= ft.Icons.INVENTORY, label="Produtos"),
                ft.NavigationDrawerDestination(icon= ft.Icons.LOCAL_SHIPPING, label="Fornecedores"), 
                ft.NavigationDrawerDestination(icon= ft.Icons.STORAGE, label="Estoque"),
                ft.NavigationDrawerDestination(icon= ft.Icons.LOGOUT, label="Sair do Sistema"),        
            ],
            bgcolor= ft.Colors.BLACK_54
        )
        
        self.page.appbar = ft.AppBar(
            title= ft.Text("Sistema de Gestão de Estoque", size=24, weight= "bold"),
            leading= ft.IconButton(ft.Icons.MENU, on_click= self.handle_show_drawer),
            bgcolor= ft.Colors.BLACK_54,
            color= ft.Colors.LIGHT_GREEN_800
        )
        
        self.page.add(
            ft.SafeArea(
                content= ft.Column([
                        ft.Text("Sistema de Gestão de Estoque", size= 32, weight= "bold", color= ft.Colors.LIGHT_GREEN_800)
                    ])
            )
        )
        
        self.page.update()
    
    async def handle_show_drawer(self):
        await self.page.show_drawer()
        
    async def _navigate(self, e: None):
        from app.views.product_view import ProductsView
        from app.views.suppliers_view import SuppliersView
        from app.views.inventory_view import InventoryView
        self.page.controls.clear()
        index = self.page.drawer.selected_index
        
        if  index == 0:
            ...
        elif index == 1:
            product_view = ProductsView(self.page)
            product_view.build()
        elif index == 2:
            supplier_view = SuppliersView(self.page)
            supplier_view.build()
        elif index == 3:
            inventory_view = InventoryView(self.page)
            inventory_view.build()
        elif index == 4:
            await self.page.window.destroy()
            
        await self.page.close_drawer()