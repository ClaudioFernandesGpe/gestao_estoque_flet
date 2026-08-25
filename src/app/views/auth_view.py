import flet as ft

class LoginView:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.page.horizontal_alignment= ft.CrossAxisAlignment.CENTER

    def build(self):
        self.page.controls.clear()
        
        self.page.controls.append(
            ft.Column([
                        ft.Text("Login", size= 24, weight= "bold"),
                        ft.TextField(label= "Usuário"),
                        ft.TextField(label= "Senha", password= True, can_reveal_password= True),
                        ft.Button(content= "Login")
                        ],
                        expand= True,
                        alignment= ft.MainAxisAlignment.CENTER,
                        horizontal_alignment= ft.CrossAxisAlignment.CENTER,
                        )
                    )           
        
        self.page.update()