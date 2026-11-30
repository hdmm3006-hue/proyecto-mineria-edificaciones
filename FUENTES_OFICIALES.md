# Fuentes oficiales consultadas
**Autor del trabajo: Henry David Muñoz Molina**  
Consulta: 14 de noviembre de 2026.

Estas fuentes constituyen referencias documentales; no se ha demostrado que originaran los 15.010 registros del CSV ni se han integrado sus registros al modelo. La base analizada continúa siendo de elaboración propia.

| N.º | Fuente y acceso | Aporte al proyecto | Límite |
|---|---|---|---|
| 1 | [DANE, Censo de Edificaciones — CEED](https://microdatos.dane.gov.co/index.php/catalog/873) · [Microdatos](https://microdatos.dane.gov.co/index.php/catalog/873/get-microdata) · [Diccionario](https://microdatos.dane.gov.co/index.php/catalog/873/data-dictionary/F17?file_name=Estructura+CEED) | DPTO_MPIO, DESTINO2, SIS_CONSTR y NRO_PISOS permiten estudiar ubicación, destino, sistema y pisos. | Describe actividad edificadora; no debe tratarse como inventario de todo el parque antiguo. Licenciamiento no equivale a certificación de sismorresistencia. |
| 2 | [SGC, Mapa de Amenaza Sísmica Nacional](https://srvags.sgc.gov.co/arcgis/rest/services/Amenaza_Sismica/Amenaza_Sismica_Nacional/MapServer) · [Sistema de consulta](https://amenazasismica.sgc.gov.co/) | Contexto territorial de amenaza mediante cartografía oficial. | Una capa de amenaza no verifica cumplimiento de un edificio. |
| 3 | [UAECD, capa Construcción de Bogotá](https://sig.catastrobogota.gov.co/arcgis/rest/services/catastro/construccion/MapServer/0) | CONCODIGO, CONNPISOS, CONALTURA y geometría permiten un caso geográfico de contraste. Admite consultas JSON/GeoJSON. | Solo Bogotá; no se ha verificado una correspondencia con los IDs ED-XXXXXX de la base propia. |

