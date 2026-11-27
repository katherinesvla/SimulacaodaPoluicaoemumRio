from fractions import Fraction

class FatoracaoLU:
    # Sistema S1: resolver Ax = b pela fatoracao A = L * U.

    def __init__(self, A1, b1):

        self.A1 = A1
        self.b1 = b1

    def resolver(self):

        n = len(self.A1)

        # U comeca como copia de A1; L comeca nula e tera diagonal 1.
        U = [[Fraction(valor) for valor in linha] for linha in self.A1]

        L = [[Fraction(0) for j in range(n)]
             for i in range(n)]

        for i in range(n):
            L[i][i] = Fraction(1)

        print("matriz L:")

        for linha in L:
            print([str(valor) for valor in linha])

        
        # Eliminacao de Gauss e montagem da matriz L

        for k in range(n - 1):

            pivo = U[k][k]

            print("Pivo", k + 1, "=", pivo)

            if pivo == 0:
                raise ValueError("Pivo zero.")

            for i in range(k + 1, n):

                multiplicador = U[i][k] / pivo

                L[i][k] = multiplicador

                print("Multiplicador m:",
                      i + 1, k + 1, "=", multiplicador)

                for j in range(k, n):

                    U[i][j] = U[i][j] - multiplicador * U[k][j]

                print("Linha", i + 1, "atualizada:")
                print([str(valor) for valor in U[i]])

            print("Matriz U apos o pivo", k + 1)

            for linha in U:
                print([str(valor) for valor in linha])

            print("Matriz L apos o pivo", k + 1)

            for linha in L:
                print([str(valor) for valor in linha])

        print("\nMATRIZ U FINAL:")

        for linha in U:
            print([str(valor) for valor in linha])

        print("\nMATRIZ L FINAL:")

        for linha in L:
            print([str(valor) for valor in linha])

        # L * y = b1 (substituicao progressiva)
        print("substituicao progressiva")

        y = [Fraction(0) for i in range(n)]

        for i in range(n):

            soma = Fraction(0)

            for j in range(i):
                soma = soma + L[i][j] * y[j]

            y[i] = (Fraction(self.b1[i]) - soma) / L[i][i]

            print("y", i + 1, "=", y[i])

        print("vetor y:")

        print([str(valor) for valor in y])

        # U * x = y (substituicao regressiva)
        print("substituicao regressiva")

        x = [Fraction(0) for i in range(n)]

        for i in range(n - 1, -1, -1):

            soma = Fraction(0)

            for j in range(i + 1, n):
                soma = soma + U[i][j] * x[j]

            if U[i][i] == 0:
                raise ValueError("zero na diagonal de U")

            x[i] = (y[i] - soma) / U[i][i]

            print("x", i + 1, "=", x[i])

        print("vetor solucao:")
        print([str(valor) for valor in x])

        return x