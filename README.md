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

As matrizes e os vetores são lidos de arquivos TXT. A precisão utilizada no método iterativo é de **0.0001**.

## Organização dos Arquivos

O projeto foi desenvolvido em Python, utilizando programação orientada a objetos e separando os métodos matemáticos em arquivos diferentes.

### principal.py
Arquivo principal do programa. Faz a leitura dos dados, executa os métodos e apresenta os resultados da simulação.

### leitordedados.py
Contém a classe `LeitorDados`, responsável pela leitura das matrizes e dos vetores armazenados nos arquivos TXT.

### fatoracaolu.py
Contém a classe `FatoracaoLU`, responsável pela resolução do primeiro sistema linear por meio da fatoração LU e das substituições progressiva e regressiva.

### gaussseidel.py
Contém a classe `GaussSeidel`, responsável pela resolução aproximada do segundo sistema linear. Verifica a convergência pelo critério das linhas e utiliza o erro relativo, com a norma infinito, como teste de parada.

### lagrange.py
Contém a classe `Lagrange`, responsável pela organização dos pontos e pela estimativa da poluição na posição central do rio.

### Arquivos de entrada
- `A1.txt`: matriz do primeiro sistema linear.
- `b1.txt`: vetor do primeiro sistema linear.
- `A2.txt`: matriz do segundo sistema linear.
- `b2.txt`: vetor do segundo sistema linear.


## Como Executar o Programa

É necessário ter o Python instalado no computador.

1. Abra no Visual Studio Code (VS Code) a pasta que contém os arquivos do projeto.
2. Confira se `principal.py`, `leitordedados.py`, `fatoracaolu.py`, `gaussseidel.py`, `lagrange.py`, `A1.txt`, `b1.txt`, `A2.txt` e `b2.txt` estão na mesma pasta.
3. Abra o terminal do VS Code nessa pasta.
4. Execute o comando:

   ```bash
   python principal.py
   ```

O programa apresentará as matrizes, as etapas da fatoração LU, as iterações do método de Gauss-Seidel, a interpolação de Lagrange e o resultado final da simulação.

## Resultados Obtidos

### Fatoração LU

O primeiro sistema linear foi resolvido pelo método da Fatoração LU, com substituição progressiva e regressiva.

**Vetor solução:**

```text
x = [23, 7, 30, -50, -12]
```

A verificação `A1 * x = b1` confirmou a solução encontrada.

### Método de Gauss-Seidel

O segundo sistema linear foi resolvido pelo método iterativo de Gauss-Seidel.

**Vetor solução aproximado:**

```text
p = [2.000434, 23.999908, 71.999984, 9.000053, 57.000032]
```

- **Número de iterações:** 7
- **Precisão exigida:** 0.0001
- **Erro relativo na última iteração:** aproximadamente 0.0000201
- **Maior valor do critério das linhas:** 0.8

O critério das linhas foi satisfeito (`0.8 < 1`), garantindo a convergência para o sistema utilizado. O teste de parada empregou o erro relativo calculado com a norma infinito, conforme apresentado nas aulas.

### Interpolação Linear de Lagrange

Os pontos de coleta foram organizados em ordem crescente de posição. Os níveis de poluição abaixo são os valores aproximados retornados pelo programa:

| Posição | Nível de poluição |
|---:|---:|
| -50 | 9.000053 |
| -12 | 57.000032 |
| 7 | 23.999908 |
| 23 | 2.000434 |
| 30 | 71.999984 |

A posição central foi considerada o ponto médio entre a menor e a maior posição de coleta:

```text
Posição central = (-50 + 30) / 2 = -10
```

Para estimar a poluição nessa posição, foi utilizada a interpolação linear de Lagrange entre os pontos de posições **-12** e **7**.

**Poluição estimada na posição central: 53.5263**

Os resultados demonstram a aplicação dos três métodos numéricos na simulação da poluição do rio.
