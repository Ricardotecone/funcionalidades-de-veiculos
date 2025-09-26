import tkinter as tk
from tkinter import ttk, messagebox
from abc import ABC, abstractmethod

# --- Classes de lógica do veículo (sem alterações) ---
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

class Motor:
    def __init__(self, potencia, taxa_aceleracao):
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

class Veiculo(VeiculoMotorizado):
    def __init__(self, motor, placa):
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
            return self.motor.ligar()
        return "O veículo já está ligado."

    def acelerar(self):
        if self.motor.get_status() == "ligado":
            self.velocidade += self.motor.taxa_aceleracao
            saida = f"Acelerando... Velocidade atual: {self.velocidade} km/h."
            alerta = self.verificar_cinto()
            if alerta:
                saida += f"\n{alerta}"
            return saida
        return "O veículo está desligado. Ligue-o para acelerar."
            
    def frear(self):
        if self.velocidade > 0:
            self.velocidade -= self.motor.taxa_aceleracao / 2
            if self.velocidade < 0:
                self.velocidade = 0
            return f"Freando... Velocidade atual: {self.velocidade} km/h."
        return "O veículo já está parado."

    def desligar(self):
        if self.velocidade == 0:
            return self.motor.desligar()
        return "Não é possível desligar o veículo em movimento. Freie primeiro."
            
    def colocar_cinto(self):
        self.cinto_de_seguranca = True
        return "Cinto de segurança afivelado."

    def tirar_cinto(self):
        self.cinto_de_seguranca = False
        return "Cinto de segurança desafivelado."

    def verificar_cinto(self):
        if self.velocidade >= 30 and not self.cinto_de_seguranca:
            return "ALERTA: Velocidade igual ou superior a 30 km/h. Por favor, afivele o cinto de segurança."
        return None

    def __str__(self):
        return (f"--- Detalhes do Veículo ---\n"
                f"Placa: {self.placa}\n"
                f"Velocidade: {self.velocidade} km/h\n"
                f"Estado do Motor: {self.motor.get_status()}\n"
                f"Potência do Motor: {self.motor.potencia} HP\n"
                f"Taxa de Aceleração: {self.motor.taxa_aceleracao} km/h\n"
                f"Cinto de Segurança: {'Afivelado' if self.cinto_de_seguranca else 'Desafivelado'}")


# --- Nova classe para a Interface Gráfica (GUI) ---
class VeiculoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Veículo")
        self.root.geometry("450x450")

        # Criação do Veículo
        try:
            motor = Motor(potencia=150, taxa_aceleracao=8)
            self.veiculo = Veiculo(motor=motor, placa="GUI-1234")
        except (ValueError, TypeError) as e:
            messagebox.showerror("Erro de Inicialização", f"Falha ao criar o veículo: {e}")
            self.root.destroy()
            return
            
        self.criar_widgets()
        self.atualizar_status_veiculo()

    def criar_widgets(self):
        # Frame principal para organizar o layout
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Botões de controle do veículo
        ttk.Button(main_frame, text="Ligar", command=self.ligar_veiculo).pack(pady=5, fill=tk.X)
        ttk.Button(main_frame, text="Acelerar", command=self.acelerar_veiculo).pack(pady=5, fill=tk.X)
        ttk.Button(main_frame, text="Frear", command=self.frear_veiculo).pack(pady=5, fill=tk.X)
        ttk.Button(main_frame, text="Desligar", command=self.desligar_veiculo).pack(pady=5, fill=tk.X)
        ttk.Separator(main_frame, orient='horizontal').pack(fill='x', pady=10)
        ttk.Button(main_frame, text="Afivelar Cinto", command=self.afivelar_cinto).pack(pady=5, fill=tk.X)
        ttk.Button(main_frame, text="Desafivelar Cinto", command=self.desafivelar_cinto).pack(pady=5, fill=tk.X)

        # Campo de texto para exibir o status
        self.status_text = tk.Text(main_frame, height=10, width=50, state='disabled')
        self.status_text.pack(pady=10, fill=tk.BOTH, expand=True)

    def atualizar_status_veiculo(self, mensagem=""):
        # Habilita o campo de texto para edição
        self.status_text.config(state='normal')
        
        # Limpa o conteúdo e insere as novas informações
        self.status_text.delete(1.0, tk.END)
        if mensagem:
            self.status_text.insert(tk.END, f"{mensagem}\n\n")
        self.status_text.insert(tk.END, str(self.veiculo))
        
        # Desabilita o campo de texto para que o usuário não possa editá-lo
        self.status_text.config(state='disabled')

    def ligar_veiculo(self):
        saida = self.veiculo.ligar()
        self.atualizar_status_veiculo(saida)

    def acelerar_veiculo(self):
        saida = self.veiculo.acelerar()
        self.atualizar_status_veiculo(saida)

    def frear_veiculo(self):
        saida = self.veiculo.frear()
        self.atualizar_status_veiculo(saida)

    def desligar_veiculo(self):
        saida = self.veiculo.desligar()
        self.atualizar_status_veiculo(saida)
        
    def afivelar_cinto(self):
        saida = self.veiculo.colocar_cinto()
        self.atualizar_status_veiculo(saida)
        
    def desafivelar_cinto(self):
        saida = self.veiculo.tirar_cinto()
        self.atualizar_status_veiculo(saida)

# --- Execução da aplicação ---
if __name__ == "__main__":
    root = tk.Tk()
    app = VeiculoGUI(root)
    root.mainloop()