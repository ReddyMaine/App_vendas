from kivy.app import App
from kivy.lang import Builder
from telas import *
from botoes import *
import requests
from bannervenda import BannerVenda

GUI = Builder.load_file("main.kv")
class MainApp(App):
    id_usuario = 2

    def build(self):
        return GUI

    def on_start(self):
        url = f"https://database-appvendas-default-rtdb.firebaseio.com/{self.id_usuario}.json"
        requisicao = requests.get(url)
        if not requisicao.ok:
            print(f"Falha na requisição: {requisicao.status_code} -> {url}")
            return

        requisicao_dic = requisicao.json() or {}
        avatar = requisicao_dic.get('avatar')
        if avatar:
            foto_perfil = self.root.ids["foto_perfil"]
            foto_perfil.source = f"icones/fotos_perfil/{avatar}"
        else:
            print("avatar não encontrado na resposta:", requisicao_dic)

        vendas = requisicao_dic.get('vendas')
        if isinstance(vendas, list) and len(vendas) > 1:
            for venda in vendas[1:]:
                banner = BannerVenda(
                    cliente=venda.get("cliente"),
                    foto_cliente=venda.get("foto_cliente"),
                    produto=venda.get("produto"),
                    foto_produto=venda.get("foto_produto"),
                    data=venda.get("data"),
                    preco=venda.get("preco"),
                    unidade=venda.get("unidade"),
                    quantidade=venda.get("quantidade")
                )
                pagina_homepage = self.root.ids["homepage"]
                print(pagina_homepage)
        else:
            print("Nenhuma venda encontrada ou formato inválido de vendas.")
    def mudar_tela(self, id_tela):
        print(id_tela)
        gerenciador_telas = self.root.ids["screen_manager"]
        gerenciador_telas.current = id_tela

MainApp().run()
