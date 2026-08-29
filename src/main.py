import flet as ft
from app.views.auth_view import LoginView
from app.models.database import init_database


def main(page: ft.Page):
    init_database()
    
    page.title= "Sistema de Gestão de Estoque"
    page.bgcolor= ft.Colors.GREY_900
    page.dark_theme = ft.Theme(color_scheme_seed=ft.Colors.LIGHT_GREEN)
    # page.window.maximized = True
    login_view = LoginView(page)
    login_view.build()
    

if __name__ == "__main__":
    ft.run(main)
