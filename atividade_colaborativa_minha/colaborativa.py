from abc import ABC, abstractmethod

# --- Interface: Define um contrato de comportamento ---
class VeiculoMotorizado(ABC):
    @abstractmethod
    def ligar(self):
        pass

    @abstractmethod
    def acelerar(self):
        pass
    
    @abstractmethod
    def frear(self):
        pass
        
    @abstractmethod
    def desligar(self):
        pass
        
    def __str__(self):
        pass

# --- Composição: A classe Motor é parte da classe Veiculo ---
class Motor:
    def __init__(self, potencia, taxa_aceleracao):
        # Obriga que o motor tenha potência e taxa de aceleração
        if not isinstance(potencia, (int, float)) or potencia <= 0:
            raise ValueError("A potência do motor deve ser um número positivo.")
        if not isinstance(taxa_aceleracao, (int, float)) or taxa_aceleracao <= 0:
            raise ValueError("A taxa de aceleração do motor deve ser um número positivo.")
            
        self.potencia = potencia
        self.taxa_aceleracao = taxa_aceleracao
        self.__ligado = False

    def ligar(self):
        self.__ligado = True
        return f"Motor com {self.potencia} HP ligado."

    def desligar(self):
        self.__ligado = False
        return "Motor desligado."
    
    def get_status(self):
        return "ligado" if self.__ligado else "desligado"

# --- Herança e Polimorfismo: Veiculo implementa a interface VeiculoMotorizado ---
class Veiculo(VeiculoMotorizado):
    def __init__(self, motor, placa):
        # Obriga um motor e uma placa no construtor
        if not isinstance(motor, Motor):
            raise TypeError("O veículo deve ter um motor válido.")
        if not isinstance(placa, str) or not placa:
            raise ValueError("O veículo deve ter uma placa válida.")
        
        self.motor = motor
        self.placa = placa
        self.velocidade = 0
        self.cinto_de_seguranca = False

    def ligar(self):
        if self.motor.get_status() == "desligado":
            print(self.motor.ligar())
        else:
            print("O veículo já está ligado.")

    def acelerar(self):
        if self.motor.get_status() == "ligado":
            self.velocidade += self.motor.taxa_aceleracao
            print(f"Acelerando... Velocidade atual: {self.velocidade} km/h.")
            self.verificar_cinto()
        else:
            print("O veículo está desligado. Ligue-o para acelerar.")
            
    def frear(self):
        if self.velocidade > 0:
            self.velocidade -= self.motor.taxa_aceleracao / 2  # Freia mais lentamente que acelera
            if self.velocidade < 0:
                self.velocidade = 0
            print(f"Freando... Velocidade atual: {self.velocidade} km/h.")
        else:
            print("O veículo já está parado.")

    def desligar(self):
        if self.velocidade == 0:
            print(self.motor.desligar())
        else:
            print("Não é possível desligar o veículo em movimento. Freie primeiro.")
            
    def colocar_cinto(self):
        self.cinto_de_seguranca = True
        print("Cinto de segurança afivelado.")

    def tirar_cinto(self):
        self.cinto_de_seguranca = False
        print("Cinto de segurança desafivelado.")

    def verificar_cinto(self):
        if self.velocidade >= 30 and not self.cinto_de_seguranca:
            print("ALERTA: Velocidade igual ou superior a 30 km/h. Por favor, afivele o cinto de segurança.")

    def __str__(self):
        return (f"--- Detalhes do Veículo ---\n"
                f"Placa: {self.placa}\n"
                f"Velocidade: {self.velocidade} km/h\n"
                f"Estado do Motor: {self.motor.get_status()}\n"
                f"Potência do Motor: {self.motor.potencia} HP\n"
                f"Taxa de Aceleração: {self.motor.taxa_aceleracao} km/h por 'acelerada'\n"
                f"Cinto de Segurança: {'Afivelado' if self.cinto_de_seguranca else 'Desafivelado'}")

# --- Exemplo de uso ---
if __name__ == "__main__":
    # Criação de um motor e um veículo
    motor_padrao = Motor(potencia=150, taxa_aceleracao=8)
    carro_do_ze = Veiculo(motor=motor_padrao, placa="XYZ5678")

    print(carro_do_ze)
    print("\n--- Teste de funcionalidades ---")
    carro_do_ze.ligar()
    carro_do_ze.acelerar()
    carro_do_ze.acelerar()
    carro_do_ze.acelerar()
    carro_do_ze.acelerar() # Alerta de cinto
    
    carro_do_ze.colocar_cinto()
    carro_do_ze.acelerar()
    
    carro_do_ze.desligar() # Não desliga pois está em movimento
    
    print("\n--- Freando até parar ---")
    carro_do_ze.frear()
    carro_do_ze.frear()
    carro_do_ze.frear()
    carro_do_ze.frear()
    carro_do_ze.frear()
    
    print("\n--- Desligando o veículo parado ---")
    carro_do_ze.desligar()
    
    print("\n--- Detalhes Finais do Veículo ---")
    print(carro_do_ze)

    print("\n--- Testando criação com valores inválidos ---")
    try:
        motor_invalido = Motor(potencia=0, taxa_aceleracao=-5)
    except ValueError as e:
        print(f"Erro ao criar motor: {e}")
        
    try:
        carro_sem_placa = Veiculo(motor_padrao, "")
    except ValueError as e:
        print(f"Erro ao criar veículo: {e}")
        
    try:
        carro_sem_motor = Veiculo("não é um motor", "ABC1234")
    except TypeError as e:
        print(f"Erro ao criar veículo: {e}")