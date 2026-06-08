from kivy.lang import Builder
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label

from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen

from kivy_garden.mapview import MapView, MapMarkerPopup

from kivy.graphics import Color, RoundedRectangle
from kivy.uix.boxlayout import BoxLayout

from data.pontos import PONTOS_COLETA


KV = """
MDScreenManager:

    SplashScreen:
    HomeScreen:
    MainScreen:


<SplashScreen>

    name: "splash"

    MDBoxLayout:
        orientation: "vertical"

        md_bg_color: 0.90,0.97,0.90,1

        spacing: "20dp"
        padding: "20dp"

        Image:
            source: "image\ecorecicla1.png"
            pos_hint:{"center_x": 0.50, "center_y": 0.8}
            size_hint_x: 30
            size_hint_y: 30


<HomeScreen>

    name: "home"

    MDBoxLayout:
        orientation: "vertical"

        spacing: "20dp"
        padding: "20dp"

        Image:
            source: "image\ecorecicla2.png"
            size_hint_y: 200

        MDRaisedButton:
            text: "Entrar"

            pos_hint: {"center_x": .5}

            on_release:
                app.root.current = "main"


<MainScreen>

    name: "main"

    MDBottomNavigation:

        MDBottomNavigationItem:

            name: "reciclagem"

            text: "APRENDA SOBRE RECICLAGEM"

            icon: "recycle"

            ScrollView:

                MDBoxLayout:

                    orientation: "vertical"

                    adaptive_height: True

                    spacing: "15dp"

                    padding: "20dp"

                    MDLabel:
                        text: "VOCÊ CONHECE QUAIS SÃO AS CORES DA COLETA SELETIVA?"
                        halign: "center"
                        font_style: "H5"

                    MDCard:
                        size_hint_y: None
                        height: "110dp"
                        md_bg_color: 0.90,0.97,0.90,1

                        MDLabel:
                            text: "AZUL\\n\\nA lixeira de cor azul é destinada à coleta de papel e papelão. Nele, devem ser descartados jornais, revistas, embalagens de papelão, caixas e outros materiais similares."
                            theme_text_color: "Custom"
                            text_color: 0, 0, 1, 1
                            
                    MDCard:
                        size_hint_y: None
                        height: "110dp"
                        md_bg_color: 0.90,0.97,0.90,1

                        MDLabel:
                            text: "VERMELHO\\n\\nA lixeira de cor vermelha é utilizada para o descarte de plásticos. Garrafas PET, embalagens plásticas, sacolas, potes e tampas são alguns exemplos de materiais que devem ser colocados nesse recipiente."
                            theme_text_color: "Custom"
                            text_color: 1, 0, 0, 1

                    MDCard:
                        size_hint_y: None
                        height: "110dp"
                        md_bg_color: 0.90,0.97,0.90,1

                        MDLabel:
                            text: "VERDE\\n\\nA lixeira de cor verde é destinada exclusivamente ao descarte de vidro. Exemplos incluem garrafas, potes e frascos de vidros que podem ser reciclados e transformados em novos produtos."
                            theme_text_color: "Custom"
                            text_color: 0, 0.18, 0.02, 1
                            
                    MDCard:
                        size_hint_y: None
                        height: "110dp"
                        md_bg_color: 0.90,0.97,0.90,1

                        MDLabel:
                            text: "AMARELO\\n\\nA lixeira de cor amarela é destinada aos metais. Latas de alumínio, latas de aço, tampas metálicas e outros objetos feitos de metal devem ser descartados nesse recipiente."
                            theme_text_color: "Custom"
                            text_color: 0.721, 0.525, 0.043, 1.0
                            
                    MDCard:
                        size_hint_y: None
                        height: "110dp"
                        md_bg_color: 0.90,0.97,0.90,1

                        MDLabel:
                            text: "MARROM\\n\\nA lixeira de cor marrom é destinada para os resíduos orgânicos, como restos de alimentos, cascas de frutas e legumes, podas de plantas e outros materiais biodegradáveis."
                            theme_text_color: "Custom"
                            text_color: 0.588, 0.294, 0, 1
                            
                    MDCard:
                        size_hint_y: None
                        height: "110dp"
                        md_bg_color: 0.90,0.97,0.90,1

                        MDLabel:
                            text: "LIXEIRA COMUM\\n\\nAs lixeiras comuns, geralmente de cor cinza é destinada aos resíduos não recicláveis e rejeitos, ou seja, aqueles que não podem ser reciclados ou reutilizados, seja devido à contaminação, mistura de materiais ou falta de viabilidade técnica e econômica. Exemplos incluem papel higiênico, fraldas descartáveis e outros materiais similares."


        MDBottomNavigationItem:

            name: "mapa"

            text: "PONTOS DE COLETA SELETIVA"

            icon: "map-marker"

            BoxLayout:

                id: mapa_container

"""



class SplashScreen(MDScreen):
    pass


class HomeScreen(MDScreen):
    pass


class MainScreen(MDScreen):
    pass

class PopupInfo(BoxLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"
        self.padding = 10
        self.spacing = 5

        with self.canvas.before:
            Color(0.90,0.97,0.90,1)  # branco
            
            self.rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[10]
            )

        self.bind(
            pos=self.update_rect,
            size=self.update_rect
        )

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size

class EcoReciclaApp(MDApp):

    def build(self):
        self.theme_cls.primary_palette = "Green"

        screen = Builder.load_string(KV)

        Clock.schedule_once(self.ir_para_home, 3)

        return screen

    def ir_para_home(self, *args):
        self.root.current = "home"

    def on_start(self):

        mapa = MapView(
            zoom=12,
            lat=-8.0476,
            lon=-34.8770
        )

        for ponto in PONTOS_COLETA:

            marcador = MapMarkerPopup(
                lat=ponto["lat"],
                lon=ponto["lon"]
            )

            popup = PopupInfo(
               size_hint=(None, None),
               size=(350, 150)
            )

            popup.add_widget(
                Label(
                    text=f"[color=ff0000][b]{ponto['nome']}[/b][/color]",
                    markup=True
                )
            )

            popup.add_widget(
                Label(
                    text=f"[color=ff0000][b]{ponto['endereco']}[/b][/color]",
                    markup=True
                )
            )

            popup.add_widget(
                Label(
                    text=f"[color=ff0000][b]{ponto['horario']}[/b][/color]",
                    markup=True
                )
            )

            marcador.add_widget(popup)

            mapa.add_marker(marcador)

        tela_principal = self.root.get_screen("main")

        mapa_container = tela_principal.ids.mapa_container

        mapa_container.add_widget(mapa)


if __name__ == "__main__":
    EcoReciclaApp().run()