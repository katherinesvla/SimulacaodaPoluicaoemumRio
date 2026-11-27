class GaussSeidel:

    def __init__(self, A2, b2, epsilon):

        self.A2 = A2
        self.b2 = b2
        self.epsilon = epsilon

    def resolver(self):

        n2 = len(self.A2)

        print("metodo gauss-seidel")

        print("matriz A2:")
        for linha in self.A2:
            print(linha)

        print("vetor b2:")
        print(self.b2)

        print("precisao:", self.epsilon)

        # criterio das linhas para verificar a convergencia
        # alfa_i = soma dos modulos fora da diagonal / modulo da diagonal
        # Se o maior alfa for menor que 1, a convergencia esta garantida
        print("verificacao da convergencia - criterio das linhas")

        convergencia = True
        alfa_maior = 0.0

        for i in range(n2):
            diagonal = abs(self.A2[i][i])

            if diagonal == 0:
                raise ValueError("Elemento zero na diagonal de A2.")

            soma = 0
            for j in range(n2):
                if i != j:
                    soma = soma + abs(self.A2[i][j])

            alfa = soma / diagonal
            if alfa > alfa_maior:
                alfa_maior = alfa

            print("linha", i + 1, "alfa =", round(alfa, 6))

            if alfa < 1:
                print("condicao satisfeita")
            else:
                print("condicao insatisfeita")
                convergencia = False

        print("maior alfa:", round(alfa_maior, 6))

        if convergencia:
            print("criterio das linhas satisfeito (alfa < 1)")
            print("convergencia garantida para gauss-seidel")
        else:
            print("criterio das linhas nao satisfeito")
            print("o criterio e suficiente, mas nao necessario para convergir")

        # ponto de partida x(0) = vetor nulo
        # A cada passo, os valores novos ja sao usados na mesma iteracao
        p = [0.0 for i in range(n2)]
        print("vetor inicial:", p)

        iteracao = 0
        max_iteracoes = 1000

        while iteracao < max_iteracoes:
            p_anterior = p.copy()

            for i in range(n2):
                soma = 0.0
                for j in range(n2):
                    if i != j:
                        soma = soma + self.A2[i][j] * p[j]

                p[i] = (self.b2[i] - soma) / self.A2[i][i]

            iteracao = iteracao + 1

            # Teste de parada da aula:
            # d = max(|p_novo - p_anterior|) / max(|p_novo|) < epsilon
            diferenca_maxima = 0.0
            valor_maximo = 0.0

            for i in range(n2):
                diferenca = abs(p[i] - p_anterior[i])
                if diferenca > diferenca_maxima:
                    diferenca_maxima = diferenca

                valor = abs(p[i])
                if valor > valor_maximo:
                    valor_maximo = valor

            if valor_maximo == 0:
                # Evita divisao por zero caso o vetor inteiro seja nulo
                if diferenca_maxima == 0:
                    erro = 0.0
                else:
                    erro = float("inf")
            else:
                erro = diferenca_maxima / valor_maximo

            print("iteracao", iteracao)
            print("vetor:", [round(valor, 6) for valor in p])
            print("erro relativo:", round(erro, 8))

            if erro < self.epsilon:
                print("precisao atingida")
                break
        else:
            raise ValueError(
                "Limite de iteracoes atingido "
                "sem alcancar a precisao exigida."
            )

        print("solucao aproximada:")
        print([round(valor, 6) for valor in p])

        print("verificacao do sistema A2 * p = b2")

        resultado = []

        for i in range(n2):

            soma = 0.0

            for j in range(n2):
                soma = soma + self.A2[i][j] * p[j]

            resultado.append(soma)

            print("Linha", i + 1, "=", round(soma, 6))

        print("resultado calculado:")
        print([round(valor, 6) for valor in resultado])

        print("vetor original b2:")
        print(self.b2)

        erro_residual = 0.0

        for i in range(n2):

            diferenca = abs(resultado[i] - self.b2[i])

            if diferenca > erro_residual:
                erro_residual = diferenca

        print("maior erro residual:")
        print(round(erro_residual, 8))

        return p, iteracao