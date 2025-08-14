# Comparador de Crecimiento Infantil (OMS)

Este programa permite ingresar datos de altura y peso de niños y niñas de 0 a 5 años, compararlos con las tablas de percentiles de la Organización Mundial de la Salud (OMS) y visualizar los resultados en gráficos.  
Los gráficos muestran los percentiles en escala de grises y azules y los datos ingresados en color rojo.

## Requisitos

- Python 3.10 o superior
- Librerías indicadas en `requirements.txt`

## Instalación

1. Clona o descarga este repositorio en tu computadora.
2. Abre una terminal en la carpeta del proyecto.
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

Coloca los archivos de percentiles (who_height_weight_boys_0_5.csv, who_height_weight_girls_0_5.csv) en la misma carpeta que el script.

Ejecuta el programa:
python crecimiento_oms.py

## Estructura del proyecto

📂 comparador_percentiles
├── crecimiento_oms.py # Código principal
├── requirements.txt # Lista de dependencias
├── README.md # Este archivo de ayuda
├── who_height_weight_boys_0_5.csv # Tablas de percentiles de peso por edad en niños de 0 a 5 años
├── who_height_weight_girls_0_5.csv # Tablas de percentiles de peso por edad en niñas de 0 a 5 años
├── tab_lhfa_boys_p_0_2 # Tablas de percentiles de altura por edad en niños de 0 a 2 años
├── tab_lhfa_boys_p_2_5 # Tablas de percentiles de altura por edad en niños de 2 a 5 años
├── tab_lhfa_girls_p_0_2 # Tablas de percentiles de altura por edad en niñas de 0 a 2 años
├── tab_lhfa_girls_p_2_5 # Tablas de percentiles de altura por edad en niñas de 2 a 5 años
├── LICENSES # Licencias

## Créditos

Autora: Paula Martinez Giraudo

Basado en tablas oficiales de crecimiento infantil de la OMS.

## Licencia

Este proyecto se distribuye bajo la licencia MIT. Consulta el archivo LICENSE para más información.
