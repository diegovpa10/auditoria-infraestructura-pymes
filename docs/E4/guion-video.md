# Guion de Video de Portafolio (2 Minutos) — Observatorio PYMES Colima

**Autor:** Diego Vargas Pérez Arce *(Trabajo individual)*
**Duración objetivo:** `2:00` min (`~290 palabras`)
**Producto central:** Tablero Público en Streamlit + Reporte Cliente (2 páginas) + Repositorio Certificado Sello TDL

---

## Escena 1 — El Problema Regional (`0:00 – 0:25`)
**[En pantalla: Portada del Tablero Streamlit y tarjeta de Colima]**
> "En Colima hay **119 empresas químicas registradas en el INEGI**, y casi **ocho de cada diez son microempresas** de cero a cinco trabajadores sin departamento de sistemas. Suelen creer que están seguras porque nunca ven alertas, pero en realidad no cuentan con telemetría para medir su exposición. Para resolverlo desarrollé este **Observatorio de Inteligencia Cibernética**, integrando en tiempo real fuentes oficiales de **NIST NVD**, **CISA KEV** e **INEGI DENUE**."

## Escena 2 — Arquitectura Confiable y Calidad Medida (`0:25 – 0:55`)
**[En pantalla: Diagrama Medallion Bronze → Silver → Gold → Public y Pestaña 1 Sello TDL]**
> "Cada dato sigue una arquitectura **Medallion** reproducible: captura inmutable en **Bronze**, limpieza declarativa con **Pandera** y cuarentena explícita en **Silver** —con **cero datos personales** y seudonimización LFPDPPP—, y transformación analítica en **Gold**. Todo el repositorio está blindado bajo el **Sello TDL**: **95.04 %** de disponibilidad en GitHub Actions, **100 %** de completitud bajo ISO/IEC 25012, **76 %** de cobertura en **39 pruebas automáticas** y cero secretos expuestos."

## Escena 3 — Tres Hallazgos Estadísticos y Optimización (`0:55 – 1:35`)
**[En pantalla: Pestaña 2 Pronóstico, Pestaña 3 ANOVA y Pestaña 4 Mapa Colima + PCA]**
> "Nuestro laboratorio estadístico descubrió tres hechos accionables:
> Primero, el **73.6 % de las fallas** (`1,490` de `2,024`) golpean software cotidiano como **Windows y Office**, no solo sistemas especializados.
> Segundo, un modelo **Holt-Winters** validado con Ljung-Box (`p = 0.927`) proyecta un repunte de **283 a 427 alertas mensuales** en los próximos seis meses.
> Tercero, un experimento factorial **$2^3$** y un **PCA/MANOVA** demostraron con `p < 0.001` que migrar a **Apache Parquet** acelera el procesamiento **3.96 veces**, ahorra **76.7 % en disco**, y distingue con claridad la exposición cotidiana de las olas activas de explotación en municipios clave como Tecomán y Colima."

## Escena 4 — Entregables Abiertos y Cierre (`1:35 – 2:00`)
**[En pantalla: Reporte Cliente PDF de 2 páginas y Pestaña 5 Datos Abiertos CC-BY-4.0]**
> "Todo este rigor técnico se traduce en un **tablero público en Streamlit**, un **reporte ejecutivo de dos páginas** con cuatro medidas de bajo costo para gerencia, y un dataset público bajo licencia **CC-BY-4.0** verificable mediante hashes SHA-256. Soy Diego Vargas Pérez Arce; el código, notebooks y evidencias completas están abiertos en GitHub bajo la etiqueta `e4`."
