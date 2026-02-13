# SimuladorUNAD

## Planteamiento del problema
El director y la Red de Tutores del curso Estructura de Datos desea
conocer el nivel de conocimientos previos en materia de fundamentos de
programación y programación orientada a objetos de los estudiantes
matriculados en el curso
Se requiere que a través de una aplicación desarrollada en lenguaje de
programación Python ya sea en modo consola o con interfaz gráfica, sirva
como simulador sirva como simulador para calcular el valor a pagar por
concepto de la matricula en la Universidad Nacional Abierta y a Distancia
UNAD. Teniendo en cuenta las siguientes tablas:

Cantidad de créditos Valor Total
1 $ 159000
2 $ 318000
3 $ 477000
4 $ 636000
5 $ 795000
6 $ 954000
7 $ 1113000
8 $ 1272000
9 $ 1431000
10 $ 1590000
11 $ 1749000
12 $ 1908000
13 $ 2067000
14 $ 2226000
15 $ 2385000
16 $ 2544000
17 $ 2703000
18 $ 2862000

## Características
- Núcleo de simulación modular
- Escenarios configurables (YAML / JSON)
- Interfaces extensibles para modelos y observadores
- Punto de entrada CLI para ejecuciones rápidas
- Suite de tests y herramientas de desarrollo

## Requisitos
- Python 3.8+
- Ver `requirements.txt` para dependencias de terceros

## Instalación
1. Clonar el repositorio
    ```
    git clone https://github.com/<org>/SimuladorUNAD.git
    cd SimuladorUNAD
    ```
2. Crear y activar un entorno virtual
    ```
    python -m venv .venv
    source .venv/bin/activate   # Windows: .venv\Scripts\activate
    ```
3. Instalar dependencias
    ```
    pip install -r requirements.txt
    ```

## Uso
- Ejecutar el simulador por defecto (reemplazar el módulo de entrada si es distinto)
  ```
  python -m simuladorunad --config configs/example.yml
  ```
- Uso programático
  ```py
  from simuladorunad import Simulator, Scenario

  scenario = Scenario.from_file("configs/example.yml")
  sim = Simulator(scenario)
  sim.run(steps=1000)
  ```

## Estructura del proyecto
- README.md
- simuladorunad/           — código fuente del paquete
  - __init__.py


## Contribuir
- Abrir issues para bugs o solicitudes de funcionalidad
- Crear pull requests contra la rama `main`
- Seguir el estilo de código existente e incluir tests para nuevas funcionalidades

## Licencia
- MIT License — ver archivo LICENSE

Si necesitas ejemplos de uso más concretos, esquema de configuración o detalles de interfaces, proporciona la información y los incluyo en el README.