import flet as ft
from app.views.auth_view import LoginView
from app.models.database import create_table_login


def main(page: ft.Page):
    create_table_login()
    
    page.title= "Sistema de Gestão de Estoque"
    page.bgcolor= ft.Colors.BLUE_GREY_900
    
    login_view = LoginView(page)
    login_view.build()
    

if __name__ == "__main__":
    ft.run(main)
