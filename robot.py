import urllib.request

class Robot:
    def __init__(self, url):
        self.URL = url
        self.myheaders = None

    def retrieve(self):
        """
        Recibe la cabecera de la pagina web identificada por self.URL.
        La pagina se almacena en self.myheaders.
        """
        print(f"Descargando {self.URL}")
        with urllib.request.urlopen(self.URL) as response:
            self.myheaders = response.headers

    def headers(self):
        """
        Devuelve la cabecera de la pagina web identificada por self.URL.

        Si self.myheaders es None, se llama a retrieve() para obtener la cabecera.
        Luego se devuelve como string.
        """
        if self.myheaders is None:
            self.retrieve()
        return str(self.myheaders)

    def show(self):
        print(self.headers())

if __name__ == "__main__":
    robot = Robot('http://gsyc.urjc.es')
    robot.show()

    robot2 = Robot('http://gsyc.urjc.es')
    robot2.retrieve()
    headers = robot2.headers()
    print(headers)