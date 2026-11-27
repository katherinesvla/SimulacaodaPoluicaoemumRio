# Trabalho 02 - Cálculo Numérico

## Tema 2 - Simulação da Poluição em um Rio

**Professora:** Suzana Matos França de Oliveira  
**Alunas:**
- Katherine Maria Carvalho da Silva
- Geovanna Duarte Nascimento da Silva

**Linguagem utilizada:** Python

## Objetivo do Trabalho

O objetivo deste trabalho é desenvolver um programa em Python para simular os níveis de poluição em um rio, utilizando métodos estudados em Cálculo Numérico.

O programa utiliza três métodos matemáticos:

1. **Fatoração LU:** determina as posições dos pontos de coleta por meio da resolução do primeiro sistema linear (S1).
2. **Gauss-Seidel:** calcula os níveis de poluição por meio da resolução aproximada do segundo sistema linear (S2), verificando a convergência.
3. **Interpolação linear de Lagrange:** estima o nível de poluição na posição central do trecho analisado do rio.

As matrizes e os vetores são lidos de arquivos TXT. A precisão do método iterativo é informada pelo usuário durante a execução. Para o teste padrão, utiliza-se **0.0001**.

## Organização dos Arquivos

O projeto foi desenvolvido em Python, utilizando programação orientada a objetos e separando os métodos matemáticos em arquivos diferentes.

### principal.py

Arquivo principal do programa. Faz a leitura dos dados, solicita a precisão, verifica se ela é positiva e finita e valida as dimensões das matrizes e dos vetores. Em seguida, executa os métodos, verifica a solução do primeiro sistema e apresenta os resultados da simulação, incluindo os pontos amostrais ordenados e suas respectivas poluições.

### leitordedados.py

Contém a classe `LeitorDados`, responsável pela leitura das matrizes e dos vetores armazenados nos arquivos TXT do teste padrão.

### fatoracaolu.py

Contém a classe `FatoracaoLU`, responsável pela resolução do primeiro sistema linear pela fatoração `A1 = L * U`. A matriz L é triangular inferior, com diagonal unitária, e armazena os multiplicadores da eliminação de Gauss. A matriz U é triangular superior.

Os pivôs são percorridos automaticamente por um laço de repetição, permitindo trabalhar com matrizes quadradas de outras dimensões quando a fatoração sem pivotamento é possível. O programa utiliza `Fraction`, da biblioteca padrão do Python, para manter os cálculos em frações exatas. Após a fatoração, resolve `L * y = b1` por substituição progressiva e `U * x = y` por substituição regressiva. Se encontrar um pivô nulo ou um zero na diagonal de U durante a resolução, interrompe a execução.

### gaussseidel.py

Contém a classe `GaussSeidel`, responsável pela resolução aproximada do segundo sistema linear. Verifica a convergência pelo critério das linhas e inicia as iterações com um vetor nulo. Os valores atualizados são utilizados na mesma iteração.

O teste de parada utiliza o erro relativo com a norma infinito, conforme estudado nas aulas 18 e 19. O limite de segurança é de 1.000 iterações. Se a precisão exigida não for atingida dentro desse limite, o programa interrompe a execução, sem prosseguir para a interpolação.

### lagrange.py

Contém a classe `Lagrange`, responsável por associar as posições às respectivas poluições, ordenar os pontos, verificar se os nós são distintos, calcular a posição central do rio e selecionar os dois pontos consecutivos que delimitam essa posição. A estimativa da poluição é calculada pela interpolação linear de Lagrange, conforme as aulas 22 e 23.

### Arquivos de entrada

- `A1.txt`: matriz do primeiro sistema linear.
- `b1.txt`: vetor do primeiro sistema linear.
- `A2.txt`: matriz do segundo sistema linear.
- `b2.txt`: vetor do segundo sistema linear.

As matrizes devem ser quadradas, ter a mesma dimensão e conter pelo menos dois pontos. Cada vetor deve possuir dimensão compatível com sua matriz. A implementação utilizada lê os dados inteiros do teste padrão.

## Como Executar o Programa

É necessário ter o Python 3 instalado no computador. Não é necessário instalar bibliotecas externas.

1. Abra no Visual Studio Code (VS Code) a pasta que contém os arquivos do projeto.
2. Confira se `principal.py`, `leitordedados.py`, `fatoracaolu.py`, `gaussseidel.py`, `lagrange.py`, `A1.txt`, `b1.txt`, `A2.txt` e `b2.txt` estão na mesma pasta.
3. Abra o terminal do VS Code nessa pasta.
4. Execute o comando:

   ```bash
   python principal.py
   ```

5. Quando o programa solicitar a precisão, digite `0.0001` para reproduzir o teste padrão e pressione Enter. Utilize ponto como separador decimal.

   ```text
   Informe a precisao: 0.0001
   ```

O programa apresentará as matrizes, os pivôs e multiplicadores da fatoração LU, as substituições progressiva e regressiva, a verificação da convergência, as iterações do método de Gauss-Seidel, a interpolação de Lagrange e o resultado final da simulação.

**Poluição estimada na posição central: 53.5263**

Os valores de poluição do Gauss-Seidel são utilizados na interpolação sem arredondamento intermediário para exibição. O resultado final é apresentado com quatro casas decimais.

## Resultado Final da Simulação

| Informação | Resultado |
|---|---:|
| Posição central da cidade | -10 |
| Poluição estimada na cidade | 53.5263 |
| Iterações de Gauss-Seidel | 7 |
| Precisão exigida | 0.0001 |

Ao final, o programa exibe os cinco pontos amostrais em ordem crescente, com suas respectivas poluições, e a mensagem `simulacao concluida`.

Os resultados demonstram a aplicação dos três métodos numéricos estudados na simulação da poluição do rio. O teste padrão foi concluído sem erros de execução.