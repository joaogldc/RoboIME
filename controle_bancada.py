"""Protótipo de bancada com Go2 e garra simulados. Requer Python 3.8 ou superior."""

import argparse
from dataclasses import dataclass, field
from enum import Enum, IntEnum
from typing import Protocol


class EstadoGo2(Enum):
    PARADO = "parado"
    EM_MOVIMENTO = "em movimento"
    SEM_ESTADO = "com estado indisponível"


class ComandoGarra(Enum):
    ABRIR = "abrir"
    FECHAR = "fechar"


class Resultado(IntEnum):
    CONCLUIDO = 0
    PARADA_SEM_CONFIRMACAO = 1
    GARRA_SEM_CONFIRMACAO = 2


class Go2(Protocol):
    def solicitar_parada(self) -> None:
        """Pede a parada da locomoção."""
        ...

    def aguardar_parada(self) -> EstadoGo2:
        """Aguarda com prazo limitado. Retorna PARADO só com estado recente."""
        ...


class Garra(Protocol):
    def posicionar(self, comando: ComandoGarra) -> bool:
        """Envia o comando e confirma a posição atingida dentro de um prazo limitado."""
        ...


def executar(go2: Go2, garra: Garra, comando: ComandoGarra) -> Resultado:
    """Coordena a garra com a confirmação de parada do Go2."""
    print("Solicitando a parada do Go2.")
    go2.solicitar_parada()
    estado = go2.aguardar_parada()
    if estado is not EstadoGo2.PARADO:
        print(f"Go2 {estado.value}. Comando da garra bloqueado.")
        return Resultado.PARADA_SEM_CONFIRMACAO

    print(f"Go2 parado. Enviando o comando para {comando.value} a garra.")
    if not garra.posicionar(comando):
        print("Comando enviado à garra. A posição final ficou sem confirmação.")
        return Resultado.GARRA_SEM_CONFIRMACAO

    print("A garra confirmou a posição solicitada.")
    return Resultado.CONCLUIDO


@dataclass
class Go2Simulado:
    estado_apos_parada: EstadoGo2 = EstadoGo2.PARADO
    _parada_solicitada: bool = field(default=False, init=False)

    def solicitar_parada(self) -> None:
        self._parada_solicitada = True

    def aguardar_parada(self) -> EstadoGo2:
        if self._parada_solicitada:
            return self.estado_apos_parada
        return EstadoGo2.SEM_ESTADO


@dataclass
class GarraSimulada:
    confirmar_posicao: bool = True

    def posicionar(self, comando: ComandoGarra) -> bool:
        print(f"Servo simulado recebeu o comando para {comando.value}.")
        return self.confirmar_posicao


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog=(
            "Na integração prevista, o Jetson a bordo do Go2 executa esta sequência. "
            "A garra recebe os comandos pelo driver do atuador."
        ),
    )
    parser.add_argument(
        "comando",
        nargs="?",
        choices=[comando.value for comando in ComandoGarra],
        default=ComandoGarra.FECHAR.value,
        help="Comando simulado da garra. Padrão: %(default)s.",
    )
    parser.add_argument(
        "--cenario",
        choices=("normal", "go2-movendo", "go2-sem-estado", "garra-sem-retorno"),
        default="normal",
        help="Condição simulada de comunicação e movimento.",
    )
    args = parser.parse_args()

    estados = {
        "go2-movendo": EstadoGo2.EM_MOVIMENTO,
        "go2-sem-estado": EstadoGo2.SEM_ESTADO,
    }
    go2 = Go2Simulado(estado_apos_parada=estados.get(args.cenario, EstadoGo2.PARADO))
    garra = GarraSimulada(confirmar_posicao=args.cenario != "garra-sem-retorno")
    print("Simulação de bancada.")
    return executar(go2, garra, ComandoGarra(args.comando))


if __name__ == "__main__":
    raise SystemExit(main())
