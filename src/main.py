import flet as ft
from app.views.auth_view import LoginView
from app.models.database import init_database


def main(page: ft.Page):
    init_database()
    
    page.title= "Sistema de Gestão de Estoque"
    page.bgcolor= ft.Colors.BLUE_GREY_900
    
    login_view = LoginView(page)
    login_view.build()
    

if __name__ == "__main__":
    ft.run(main)
