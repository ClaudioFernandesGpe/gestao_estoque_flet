import flet as ft


def main(page: ft.Page):
    page.title= "Sistema de Gestão de Estoque"
    page.bgcolor= ft.Colors.BLUE_GREY_900
    
    page.add(
        ft.Text("Sistema de Gestão de Estoque", align= ft.Alignment.CENTER, color=ft.Colors.WHITE_70, size= 36, weight=ft.FontWeight.W_700)
        )

if __name__ == "__main__":
    ft.run(main)
