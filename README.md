# RoboIME - Go2 EDU-U1 e garra

Protótipo de bancada para coordenar o Unitree Go2 EDU-U1 e a garra do braço impresso em 3D. A integração prevista roda no Jetson a bordo do Go2. O programa conversa com a locomoção pelo SDK2 e com a garra pelo driver do servo escolhido.

## Rodar a simulação

Requer Python 3.8 ou superior. Abra a pasta do projeto no VS Code e execute `controle_bancada.py`. Sem argumentos, a simulação fecha a garra. Os comandos abaixo funcionam no terminal aberto na raiz do projeto.

```powershell
python -X utf8 controle_bancada.py
python -X utf8 controle_bancada.py abrir
python -X utf8 controle_bancada.py fechar --cenario go2-sem-estado
```

O programa pede a parada do Go2 e aguarda a confirmação antes de enviar o comando à garra. Use `--cenario go2-movendo` para simular movimento após o pedido de parada ou `--cenario garra-sem-retorno` para simular a ausência de confirmação da posição final. Nesta versão, tanto o Go2 quanto a garra são simulados.

## Próximos testes

1. Quando escolherem o servo, registrar tensão, corrente, protocolo e leitura de posição. Usar esses dados para montar o teste de abertura e fechamento na bancada.
2. Quando o U1 chegar, rodar primeiro um teste de leitura de estado pelo SDK2 a partir do Jetson.
3. Integrar o driver da garra à sequência e verificar a posição e o comportamento em caso de perda de comunicação, com o Go2 parado.

## Material do projeto

- [`controle_bancada.py`](controle_bancada.py) — simulação e sequência de controle.
- [Medidas confirmadas](docs/medidas-confirmadas.md) — dimensões do Go2, dos trilhos e do braço do ZIP, com as fontes.
- [Proposta de integração eletrônica](docs/integracao-eletronica-go2-u1.pdf) — arquitetura, ensaio de bancada e cálculo preliminar de torque baseado no ZIP da equipe.
- [Guia visual da base do D1](docs/referencias/guia-visual-base-d1.png) — referência mecânica.
- [`work/`](work/) — fontes das demonstrações interativas usadas no chat.
