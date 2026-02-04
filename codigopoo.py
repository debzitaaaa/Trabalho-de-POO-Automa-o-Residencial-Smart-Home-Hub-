'''
-- TRABALHO DE POO - CASA INTELIGENTE
DISCENTES: Lídia, Débora e Séffora
SÉRIE: 2º INTIN
'''
class DispositivoInteligente:
    def __init__(self, ligado, temperatura, volume): #inicializando os atributos da classe
        self._ligado = ligado
        self._temperatura = temperatura
        self._volume = volume

    def definir_estado(self, estado):#verifica o estado do dispositivo(ligado/desligado)e também lógica de validação.
        estado = estado.lower() #Converte o texto para minúsculas para evitar erro

        if estado not in ("ligado", "desligado"):
            print("Digite um estado válido. [ligado/desligado]")
            return
        # Verifica se o valor digitado é diferente das opções estabelecidas
      
        if estado == "ligado": #se o estado for ligado
            self.ligar() #chame o método ligar
        else: #se não for
            self.desligar()#chame o método desligar
       
    def ligar(self):
        self._ligado = True #atribui true para indicar que o dispositivo está ligado
        print("O dispositivo foi ligado.")

    def desligar(self):
        self._ligado = False #Atribui false para indicar que o dispositivo está desligado
        print("O dispositivo foi desligado.")

    def status_liga_desliga(self):
        return "Ligado" if self._ligado else "Desligado"  # Retorna uma string de acordo com o estado atual
   
    @property
    def temperatura(self): #criei um property(get) para leitura da temperatura
        return self._temperatura
   
    @temperatura.setter #criei um setter para verificação e alteração dessa temperatura
    def temperatura(self, nova_temperatura):  # Celsius
        if nova_temperatura < -273: #limite mínimo(zero absoluto) para temperatura em celcius
            print("Digite uma temperatura válida em celsius.") #lógica de validação
            return
       
        self._temperatura = nova_temperatura #aqui não usei um else porque se a primeira condição não for verdadeira, automaticamente rodará essa parte do código
        print(f"Temperatura: {self._temperatura} graus celsius.")
           
    @property #property para fazer a leitura do volume
    def volume(self):
        return self._volume
   
    @volume.setter #setter para verificação e modificação do volume
    def volume(self, novo_volume):
        if novo_volume < 0 or novo_volume > 100:
            print("Informe um volume válido.")
            return #lógica de validação
       
        self._volume = novo_volume #se a primeira condição for falsa, rodará essa parte do código, atribuindo um novo volume.
        print(f"Volume: {self._volume}")

class LampadaSmart(DispositivoInteligente): #subclasse do Dispositivo Inteligente
    def __init__(self, ligado, temperatura, volume, cor, brilho): #inicializando atributos da classe
        super().__init__(ligado, temperatura, volume) #atributos da classe mãe
        self._cor = cor #característica específica da classe filha
        self._brilho = brilho #característica específica da classe filha
       
    @property #property para ler a cor da Lâmpada
    def cor(self):
        return self._cor
       
    @cor.setter #setter para atribuir nova cor a essa lâmpada
    def cor(self, nova_cor):
        self._cor = nova_cor #atribuindo
        print(f"A cor da lâmpada é: {self._cor}")
       
    @property #property para ler brilho da Lâmpada
    def brilho(self):
        return self._brilho
       
    @brilho.setter #setter para validação e atribuição
    def brilho(self, novo_brilho):
        if novo_brilho < 0 or novo_brilho > 100: #lógica de validação
            print("Digite um brilho válido.")
            return
       
        self._brilho = novo_brilho #atribuindo novo brilho caso a primeira condição não seja verdadeira
        print(f"Brilho: {self._brilho}%")
       
    def ligar(self):  # sobrescrita do método ligar da classe mãe
        super().ligar()  # chamando método da classe mãe
        print(f"Lâmpada acesa! Cor: {self._cor}, Brilho: {self._brilho}%")

    def desligar(self): # sobrescrita do método desligar da classe mãe
        super().desligar() #chamando método da classe mãe
        print("Lâmpada desligada!") #print da classe filha
      
class ArCondicionadoSmart(DispositivoInteligente): #subclasse de DispositivoInteligente. e volume definido como 0 por padrão, pois o Ar Condicionado não utiliza esse atributo.
    def __init__(self, ligado, temperatura, modo, volume=0): #inicializando os atributos da classe
        super().__init__(ligado, temperatura, volume) #atributos da classe mãe
        self._modo = modo #característica específica do Ar Condicionado
       
    @property #property para leitura do modo
    def modo(self):
        return self._modo
       
    @modo.setter #setter para lógica de validação e atribuição de modo
    def modo(self, novo_modo):
        modos_validos = ("frio", "quente", "desumidificar", "automático", "ventilação")
        if novo_modo.lower() not in modos_validos:
            print("Digite um modo válido. (frio, quente, desumidificar, automático, ventilação)") #lógica de validação
            return      
        self._modo = novo_modo #atribui novo modo se a condição anterior for falsa
        print(f"Modo do ArCondicionado: {self._modo}")

    def ligar(self):  # sobrescrita do método ligar da classe mãe
        super().ligar() #chamando método da classe mãe
        print(f"Arcondicionado ligado! Modo: {self._modo}")
     
    def desligar(self):  # sobrescrita do método ligar da classe mãe
        super().desligar() #chamando método da classe mãe
        print(f"Arcondicionado desligado!")
   
class TvSmart(DispositivoInteligente): #subclasse do Dispositivo inteligente
    def __init__(self, ligado, volume, temperatura=0): #inicializando os atributos da classe, e temperatura definida como 0 por padrão, pois a TV não utiliza esse atributo.
        super().__init__(ligado, temperatura, volume) #atributos da classe mãe
       
    def ligar(self):  # sobrescrita do método ligar da classe mãe
        super().ligar()#chamando método da classe mãe
        print("A TV Smart está ligada!")
   
    def desligar(self):  # sobrescrita do método desligar da classe mãe
        super().desligar()#chamando método da classe mãe
        print("A TV Smart foi desligada!")
      
class CaixaDeSom: #Cria uma classe para a Caixa de Som
    def __init__(self, volume):
        self._volume = volume #Volume inicial da caixa de som

    @property
    def volume(self):
        return self._volume #Retorna o volume atual da caixa de som

    @volume.setter
    def volume(self, novo_volume):
        if novo_volume < 0 or novo_volume > 100: #Verifica se o volume está dentro do limite permitido (0 a 100)
            print("Volume inválido. Use valores entre 0 e 100.")
            return
       
        self._volume = novo_volume #Se o volume for válido ele é atualizado
        print(f"Volume ajustado para {self._volume}")

    def tocar_som(self, som): #Simula a reprodução de um som escolhido pelo usuário
        print(f"Tocando som: {som}")

class AssistenteFalante(DispositivoInteligente, CaixaDeSom): #Cria uma classe para o Assistente, ele herda os atributos do Dispositivo Inteligente e da Caixa de Som
    def __init__(self, ligado, temperatura, volume, nome):
        DispositivoInteligente.__init__(self, ligado, temperatura, volume) #Inicializa os atributos da classe DispositivoInteligente
        CaixaDeSom.__init__(self, volume) #Inicializa os atributos da classe CaixaDeSom
        self._nome = nome #Nome do assistente

    def falar(self, mensagem):
        if not self._ligado: #Verifica se o assistente está ligado antes de falar
            print("O assistente está desligado.")
            return
       
        print(f"{self._nome} diz: {mensagem}") #Se estiver ligado o assistente fala uma mensagem da escolha do usuário

    def ligar(self): #Usa o método ligar da classe pai (DispositivoInteligente)
        super().ligar()
        print(f"{self._nome} está ligado e pronto para ouvir você!")

class Cena:
    def __init__(self, nome, lampada, ar_condicionado, temperatura):
        self.nome = nome
        self.lampada = lampada
        self.ar_condicionado = ar_condicionado
        self.temperatura = temperatura

    def ativar(self):
        print(f"\nAtivando a cena: {self.nome}")
        self.lampada.desligar()
        self.ar_condicionado.ligar()
        self.ar_condicionado.temperatura = self.temperatura

lampada_sala = LampadaSmart(
    ligado=True,
    temperatura=0,
    volume=0,
    cor="branca",
    brilho=100
)

ar_sala = ArCondicionadoSmart(
    ligado=False,
    temperatura=25,
    volume=0,
    modo="frio"
)

cena_cinema = Cena("Cinema", lampada_sala, ar_sala, 24)
cena_cinema.ativar()

#-- TESTANDO:
print("\nTESTE: DispositivoInteligente\n")
disp = DispositivoInteligente(False, 20, 50)
print(disp.status_liga_desliga())
disp.definir_estado("ligado")
disp.definir_estado("DESLIGADO")
disp.temperatura = -300
disp.temperatura = 25
disp.volume = 150
disp.volume = 80

print("\nTESTE: LampadaSmart\n")
lamp = LampadaSmart(True, 0, 0, "branca", 100)
lamp.ligar()
lamp.brilho = 120
lamp.brilho = 70
lamp.cor = "azul"
lamp.desligar()

print("\nTESTE: ArCondicionadoSmart\n")
ar = ArCondicionadoSmart(False, 25, 0, "frio")
ar.ligar()
ar.modo = "lava"
ar.modo = "quente"
ar.temperatura = 22

print("\nTESTE: TvSmart\n")
tv = TvSmart(False, 30)
tv.ligar()
tv.desligar()

print("\nTESTE: CaixaDeSom\n")
caixa = CaixaDeSom(10)
caixa.volume = -5
caixa.volume = 60
caixa.tocar_som("Rock")

print("\nTESTE: AssistenteFalante\n")
alexa = AssistenteFalante(False, 25, 0, "Alexa")
alexa.falar("Oi")
alexa.ligar()
alexa.volume = 80
alexa.temperatura = 30
alexa.falar("Bom dia <3")

print("\nTESTE: Cena\n")
lampada_sala = LampadaSmart(ligado=True, temperatura=0, volume=0, cor="branca", brilho=100)
ar_sala = ArCondicionadoSmart(ligado=False, temperatura=25, volume=0, modo="frio")
cena_cinema = Cena("Cinema", lampada_sala, ar_sala, 24)
cena_cinema.ativar()
