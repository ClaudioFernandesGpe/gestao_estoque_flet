import flet as ft
from ..models.database import get_connection
from passlib.hash import pbkdf2_sha256
from app.views.home_view import HomeView

class LoginView:
    def __init__(self, page: ft.Page):
        self.page = page
        
        self.username= ft.TextField(label= "Usuário", prefix_icon= ft.Icons.PERSON, border=ft.InputBorder.UNDERLINE, filled=True, bgcolor=ft.Colors.GREY_800, color=ft.Colors.LIGHT_GREEN_800, border_color= ft.Colors.LIGHT_GREEN_800, cursor_color= ft.Colors.LIGHT_GREEN_800, width= 350)
        
        self.password= ft.TextField(label= "Senha", prefix_icon= ft.Icons.LOCK, password= True, can_reveal_password= True, border=ft.InputBorder.UNDERLINE, filled=True, bgcolor=ft.Colors.GREY_800, color=ft.Colors.LIGHT_GREEN_800, border_color= ft.Colors.LIGHT_GREEN_800, cursor_color= ft.Colors.LIGHT_GREEN_800, width= 350)
        
        self.page.vertical_alignment = ft.MainAxisAlignment.START
        self.page.horizontal_alignment= ft.CrossAxisAlignment.CENTER

    def build(self):
        self.page.controls.clear()
        
        self.page.controls.append(
            ft.Column(
                
                controls= [
                    ft.Text("Login", size= 24, weight= "bold"),
                    self.username,
                    self.password, 
                    ft.Container(height= 10),
                    ft.Row(
                        controls= [ 
                            ft.FilledButton(
                                    content= "Login",
                                    bgcolor= ft.Colors.LIGHT_GREEN_800,
                                    color= ft.Colors.WHITE,
                                    width= 125,
                                    elevation= 8,
                                    on_click= self._handle_login                    
                                ),                                
                            # ft.Button("Login", bgcolor=ft.Colors.SURFACE, elevation=12, width= 125, on_click=self._handle_login), 
                            ft.OutlinedButton("Cadastrar", width=125,  on_click=self._handle_register
                            )
                        ] , 
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing= 20
                    )
                ],
                expand= True,
                alignment= ft.MainAxisAlignment.CENTER,
                horizontal_alignment= ft.CrossAxisAlignment.CENTER
            )    
        )
        self.page.update()
    
    def _handle_login(self, e):
        user= self.username.value.strip()
        passw= self.password.value.strip()
        
        if not user or not passw:
            print("Preencha todos os campos!")
            return
        
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT password FROM users WHERE username = ?", (user,))
            result= cursor.fetchone()
            
            if result and pbkdf2_sha256.verify(passw, result[0]):
                self.page.show_dialog(ft.SnackBar(ft.Text("Login efetuado com sucesso!", color= ft.Colors.GREEN_800, weight= ft.FontWeight.W_600), duration= 2000, bgcolor= ft.Colors.GREEN_200))
                
                self.username.value = ""
                self.password.value = ""
                self.page.update() 
                
                # Abrir a tela principal
                home_view = HomeView(self.page)
                home_view.build()
            else:
                self.page.page.show_dialog(ft.SnackBar(ft.Text("Usuário ou senha incorretos!", color= ft.Colors.RED_800, weight=ft.FontWeight.W_600), duration= 2000, bgcolor= ft.Colors.RED_200))
            
    def _handle_register(self, e): 
        user= self.username.value.strip()
        passw= self.password.value.strip()
        
        if not user or not passw:
            print("Preencha todos os campos!")
            return
        
        hashed_password = pbkdf2_sha256.hash(passw)
        
        try:
            with get_connection() as conn:
                conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", (user, hashed_password))
                conn.commit()
                
                self.page.show_dialog(ft.SnackBar(ft.Text("Usuário cadastrado com sucesso!", color= ft.Colors.GREEN_800, weight= ft.FontWeight.W_600), duration= 2000, bgcolor= ft.Colors.GREEN_200))
                
                self.username.value = ""
                self.password.value = ""
                self.page.update()  # Atualiza a interface para refletir a mudança
        except Exception as ex: 
            self.page.show_dialog(ft.SnackBar(ft.Text(f"Erro ao cadastrar! {ex}", color=ft.Colors.RED_800, weight= ft.FontWeight.W_600), duration= 2000, bgcolor= ft.Colors.RED_200))