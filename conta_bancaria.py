#Foi feita com a ajuda do Copilot


class ContaBancaria:
    """
    Classe que demonstra Encapsulamento em Python.
    O atributo saldo é protegido e acessado apenas através de métodos.
    """
    
    def __init__(self, titular, saldo_inicial=0):
        """
        Inicializa a conta bancária.
        
        Args:
            titular (str): Nome do titular da conta
            saldo_inicial (float): Saldo inicial da conta (padrão: 0)
        """
        self.titular = titular
        self._saldo = saldo_inicial  # Atributo privado (convenção com _)
    
    def depositar(self, valor):
        """
        Método público para depositar dinheiro na conta.
        
        Args:
            valor (float): Valor a ser depositado
            
        Raises:
            ValueError: Se o valor for negativo ou zero
        """
        if valor <= 0:
            raise ValueError("O valor do depósito deve ser positivo!")
        
        self._saldo += valor
        print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")
        return self._saldo
    
    def sacar(self, valor):
        """
        Método público para sacar dinheiro da conta.
        
        Args:
            valor (float): Valor a ser sacado
            
        Raises:
            ValueError: Se o valor for negativo, zero ou maior que o saldo
        """
        if valor <= 0:
            raise ValueError("O valor do saque deve ser positivo!")
        
        if valor > self._saldo:
            raise ValueError(f"Saldo insuficiente! Saldo disponível: R$ {self._saldo:.2f}")
        
        self._saldo -= valor
        print(f"Saque de R$ {valor:.2f} realizado com sucesso!")
        return self._saldo
    
    def obter_saldo(self):
        """
        Método público para consultar o saldo da conta.
        
        Returns:
            float: O saldo atual da conta
        """
        return self._saldo
    
    def obter_extrato(self):
        """
        Método público para obter informações da conta.
        
        Returns:
            str: Informações formatadas da conta
        """
        return f"Titular: {self.titular}\nSaldo: R$ {self._saldo:.2f}"


# Exemplo de uso
if __name__ == "__main__":
    # Criando uma conta bancária
    conta = ContaBancaria("João Silva", 1000)
    
    print("=== DEMONSTRAÇÃO DE ENCAPSULAMENTO ===\n")
    
    # Usando o método depositar
    print("1. Depositando R$ 500:")
    conta.depositar(500)
    
    # Consultando o saldo através do método
    print(f"\n2. Saldo atual: R$ {conta.obter_saldo():.2f}")
    
    # Realizando um saque
    print("\n3. Sacando R$ 300:")
    conta.sacar(300)
    
    # Exibindo extrato
    print("\n4. Extrato da conta:")
    print(conta.obter_extrato())
    
    # Demonstrando proteção - tentando acessar diretamente (não recomendado)
    print("\n5. Tentando acessar o atributo privado diretamente:")
    print(f"   Acesso direto a _saldo: R$ {conta._saldo:.2f}")
    print("   (Possível, mas não é a forma recomendada!)")
    
    # Exemplo de erro - tentando depositar valor negativo
    print("\n6. Tentando depositar um valor negativo:")
    try:
        conta.depositar(-100)
    except ValueError as e:
        print(f"   Erro capturado: {e}")
