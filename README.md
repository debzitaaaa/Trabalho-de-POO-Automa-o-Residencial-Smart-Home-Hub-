Opção 5: Automação Residencial (Smart Home Hub)
Um sistema central para controlar uma casa inteligente.
• Encapsulamento: O estado dos dispositivos (ligado/desligado,
temperatura, volume) deve ser protegido. O volume da TV não pode passar
de 100 nem ser menor que 0.
• Herança Simples: Classe DispositivoInteligente. Subclasses
LampadaSmart (tem cor e brilho) e ArCondicionadoSmart (tem
temperatura e modo).
• Herança Múltipla: Crie uma classe AssistenteFalante (ex: Alexa). Ela deve
herdar de DispositivoInteligente e de uma classe CaixaDeSom (que
gerencia áudio).

• Desafio Extra: Criar "Cenas". Ex: Ao ativar a cena "Cinema", o sistema deve
apagar as luzes e ligar o Ar Condicionado em uma temperatura específica
automaticamente.
