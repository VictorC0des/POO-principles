# STRATEGY la abstracción
# Clase base que define la forma de enviar mensajes

class messageService:
    def send(self, name):
        pass

# STRATEGY (implementaciones concretas)
# Estas son estrategias que pueden cambiarse libremente
class emailService(messageService):
    def send(self, name):
        print("Email para", name)

class smsService(messageService):
    def send(self, name):
        print("Mensaje de texto para: ", name)


# SOLID - S (Single Responsibility)
# Esta clase Solo registra usuarios

# SOLID - D (Dependency Inversion)
# Depende de MessageService (abstracción)

# DEPENDENCY INJECTION
# El servicio se entrega desde afuera, no se crea aquí
class userService:
    def __init__(self, message_service):
        self.message_service = message_service

    def register(self, name):
        print("Usuario registrado", name)   # Inyección de dependencia
        self.message_service.send(name)    # Uso de la estrategia   


#service = emailService()     # strategia elegida
service = smsService()     # Cambias estrategia y funciona igual

user_system = userService(service)  #Dependency Injection
user_system.register("Ana")