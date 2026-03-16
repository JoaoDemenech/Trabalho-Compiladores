class TuringMachine:

    def __init__(self, fita):
        self.fita = list(fita) + ['_']
        self.head = 0
        self.estado = "q0"

    def mostrar(self):
        fita_str = "".join(self.fita)
        print(f"Estado: {self.estado}")
        print(f"Fita:  {fita_str}")
        print(" " * (self.head + 6) + "^")
        print()

    def mover_direita(self):
        self.head += 1
        if self.head >= len(self.fita):
            self.fita.append('_')

    def mover_esquerda(self):
        if self.head > 0:
            self.head -= 1

    def executar(self):

        while True:

            self.mostrar()
            simbolo = self.fita[self.head]

            if self.estado == "q0":

                if simbolo == 'T':
                    self.fita[self.head] = 'X'
                    self.estado = "q1"
                    self.mover_direita()

                elif simbolo in ['X', 'Y', 'Z']:
                    self.mover_direita()

                elif simbolo == '_':
                    self.estado = "ACEITO"
                    break

                else:
                    self.estado = "REJEITADO"
                    break

            elif self.estado == "q1":

                if simbolo == 'N':
                    self.fita[self.head] = 'Y'
                    self.estado = "q2"
                    self.mover_direita()

                elif simbolo in ['T', 'Y']:
                    self.mover_direita()

                else:
                    self.estado = "REJEITADO"
                    break

            elif self.estado == "q2":

                if simbolo == 'G':
                    self.fita[self.head] = 'Z'
                    self.estado = "q3"
                    self.mover_esquerda()

                elif simbolo in ['N', 'Z']:
                    self.mover_direita()

                else:
                    self.estado = "REJEITADO"
                    break

            elif self.estado == "q3":

                if self.head == 0:
                    self.estado = "q0"
                else:
                    self.mover_esquerda()

        print("Resultado:", self.estado)



entrada = input("Digite a sequência (ex: TTNNGG): ").upper()

if not entrada:
    print("Entrada vazia.")
else:
    tm = TuringMachine(entrada)
    tm.executar()
    #Alunos: Breno Antonio da Silva 172416094; Ana Clara Bueno 172320027; João Pedro Brasil 172311360; Gabriel Luiz Orlandini Klein 172312555; João Vitor Demenech 1726111321;