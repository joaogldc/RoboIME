# Medidas confirmadas do Go2 e do braço

As dimensões estão em milímetros. As medidas do braço foram extraídas do pacote `d1_description` do ZIP da equipe. As dimensões do Go2 e do módulo de expansão são as publicadas pela Unitree. A conferência da unidade física da equipe está pendente.

## Unitree Go2 EDU

| Posição | Comprimento × largura × altura |
| --- | ---: |
| Em pé | 700 × 310 × 400 mm |
| Agachado | 760 × 310 × 200 mm |

[Ficha oficial do Go2, tabela *Mechanical Specifications*](https://www.unitree.com/go2/)

### Trilhos do módulo de expansão

| Cota no desenho da Unitree | Medida |
| --- | ---: |
| Distância entre os eixos dos dois trilhos | **58 mm** |
| Extensão longitudinal cotada dos trilhos | 172,8 mm |
| Distância longitudinal entre os centros dos dois parafusos mostrados em cada trilho | 131 mm |
| Dimensões externas da seção do perfil | 10 × 13 mm |

[Desenho cotado dos trilhos](https://doc-cdn.unitree.com/static/2024/1/23/77c28496348147a4a93103a1822ba812_1580x802.png) · [Guia do módulo de expansão](https://support.unitree.com/home/en/developer/Payload)

## Braço do ZIP

### Base e furação

| Medida em `d1_description/meshes/base_link.STL` | Valor |
| --- | ---: |
| Dimensões externas da base inteira (X × Y × Z) | 118 × 108 × 57,8 mm |
| Diâmetro dos quatro furos externos na face inferior | Ø 4,5 mm |
| Distância entre centros dos furos no eixo X | 108 mm |
| Distância entre centros dos furos no eixo Y | **58 mm** |

Os centros dos quatro furos estão em X = ±54 mm e Y = ±29 mm no sistema de coordenadas da base. [Vista da base com a furação marcada](referencias/guia-visual-base-d1.png)

### Juntas e garra

As distâncias abaixo são entre as origens das juntas, calculadas a partir dos deslocamentos `xyz` em `d1_description/urdf/d1_description.urdf`.

| Referências no URDF | Distância |
| --- | ---: |
| Origem da base a `Joint1`, ao longo de Z | 53,3 mm |
| `Joint1` a `Joint2` | 62,9 mm |
| `Joint2` (ombro) a `Joint3` (cotovelo) | 269,3 mm |
| `Joint3` a `Joint4` | 76,5 mm |
| `Joint4` a `Joint5` | 142,2 mm |
| `Joint5` a `Joint6` | 85,9 mm |

O URDF declara **30 mm de curso por dedo**. A faixa de `Joint7_1` é de 0 a 30 mm. A de `Joint7_2` é de −30 a 0 mm.

### Dimensões externas das peças

Cada coluna registra a diferença entre o menor e o maior valor dos vértices no eixo local do STL. As medidas foram arredondadas a 0,1 mm.

| Arquivo em `d1_description/meshes/` | X (mm) | Y (mm) | Z (mm) |
| --- | ---: | ---: | ---: |
| `base_link.STL` | 118,0 | 108,0 | 57,8 |
| `Link1.STL` | 102,5 | 98,9 | 69,3 |
| `Link2.STL` | 42,2 | 285,3 | 61,0 |
| `Link3.STL` | 77,5 | 75,0 | 64,0 |
| `Link4.STL` | 25,1 | 52,6 | 151,0 |
| `Link5.STL` | 89,5 | 58,0 | 54,2 |
| `Link6.STL` | 56,5 | 132,0 | 76,6 |
| `Link7_1.STL` | 62,0 | 26,0 | 21,0 |
| `Link7_2.STL` | 62,0 | 26,0 | 21,0 |

Com os STLs montados conforme o URDF e todas as juntas na posição zero, o braço ocupa **465,0 × 132,0 × 458,6 mm** nos eixos X × Y × Z da base.
