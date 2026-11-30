# Guion Oficial de Pitch · Demo Day (7 Minutos)
## Observatorio de Ciberseguridad e Infraestructura PYME de Colima

* **Ponente:** Diego Vargas  
* **Tiempo asignado:** 7:00 minutos de presentación + 5:00 minutos de preguntas cruzadas  
* **Audiencia:** Jurado Docente de Ingeniería en Sistemas Computacionales / Informática · TecNM Colima  
* **Objetivo:** Demostrar el valor técnico, rigor metodológico, viabilidad de ingeniería y modelo de sostenibilidad del observatorio de datos.

---

### Cronograma de Tiempo (Timing Breakdown)

| Minuto | Bloque Temático | Diapositiva / Elemento Visual | Enfoque Principal |
| :---: | :--- | :--- | :--- |
| **0:00 - 1:00** | 1. El Problema Oculto de las PYMES | Slide 1 & 2 (Portada y Problema) | Contexto de Colima: sector agroquímico, invisibilidad del riesgo digital y falta de equipos TI. |
| **1:00 - 2:15** | 2. La Solución: Arquitectura Medallion | Slide 3 (Arquitectura de Datos) | De Bronze (NVD, KEV, DENUE) a Silver (Pandera, GeoPandas) y Gold (Series temporales). |
| **2:15 - 3:30** | 3. Demostración en Vivo (Live Demo) | Terminal / VS Code / Mapa Leaflet | Ejecución de pipeline, verificación de calidad en tiempo real y visualizador geoespacial. |
| **3:30 - 4:45** | 4. Hallazgos Analíticos y Linaje | Slide 4 & 5 (Hallazgos y Linaje) | 2,019 CVEs, correlación KEV/ransomware, 100 % de linaje criptográfico trazable. |
| **4:45 - 5:45** | 5. Optimización y Publicación Abierta | Slide 6 (Optimización E3) | +65.5 % velocidad (`np.select`), -76.8 % almacenamiento (Parquet) y dataset CC BY 4.0. |
| **5:45 - 7:00** | 6. Modelo de Sostenibilidad y Cierre | Slide 7 (Sostenibilidad y Cierre) | Modelo B2B/B2G: alertas tempranas para CANACINTRA, aseguradoras y gobierno estatal. |

---

### Libreto Palabra por Palabra (Script Detallado)

#### Minuto 0:00 – 1:00 | Bloque 1: El Problema Oculto en las PYMES de Colima
> *(Diapositiva 1 en pantalla: Portada institucional del Observatorio)*
>
> "Buenos días, miembros del jurado y profesores evaluadores. Soy Diego Vargas y hoy presento el **Observatorio de Ciberseguridad e Infraestructura para PYMES de Colima**."
>
> *(Cambio a Diapositiva 2: El Problema)*
>
> "En nuestro estado, el sector agroquímico y de distribución de fertilizantes y plaguicidas representa una columna vertebral de la economía. Sin embargo, el **79.8 % de estas empresas son microempresas** de menos de cinco empleados. No tienen departamento de sistemas ni analistas de seguridad; operan con módems comerciales, cámaras IP básicas, paquetería Office y software contable como CONTPAQi.
>
> El paradigma tradicional asume que si una pyme no reporta ataques, es porque no está en riesgo. La realidad empírica es la opuesta: **no reportan incidentes porque carecen de telemetría para detectarlos**. Ante esta ceguera operativa, creamos una plataforma de ingeniería de datos capaz de diagnosticar y pronosticar la exposición tecnológica continua de nuestro ecosistema empresarial."

---

#### Minuto 1:00 – 2:15 | Bloque 2: Arquitectura Medallion y Rigor de Datos
> *(Cambio a Diapositiva 3: Arquitectura Medallion)*
>
> "¿Cómo resolvemos esto sin invadir las redes privadas de las empresas? Implementando una arquitectura por capas **Medallion**:
>
> 1. En la **Capa Bronce**, integramos tres fuentes institucionales de alta especialización: la base nacional de vulnerabilidades del NIST (**NVD**), el catálogo de explotaciones activas y ransomware de **CISA KEV**, y el censo económico **DENUE de INEGI**. Todo se ingesta de forma incremental con firmas SHA-256.
> 2. En la **Capa Silver**, aplicamos una **Puerta de Calidad Automática con Pandera**. Los registros se validan en modo perezoso; los datos corruptos nunca se eliminan silenciosamente, sino que son segregados a una cuarentena forense. Además, mediante **GeoPandas**, proyectamos las coordenadas geográficas a **UTM Zona 13N** para calcular distancias métricas reales de accesibilidad logística, disociando el 100 % de nombres comerciales bajo una estricta política de **Cero Datos Personales**.
> 3. En la **Capa Oro**, generamos series mensuales estructuradas (2021-2026) tratadas con Winsorización contra atípicos, normalizadas y listas para modelos predictivos."

---

#### Minuto 2:15 – 3:30 | Bloque 3: Demostración en Vivo (Live Demo)
> *(Diego cambia de pantalla y proyecta VS Code / Terminal)*
>
> "Para que vean que esto no es una simulación estática, observemos el pipeline en tiempo real. Ejecutaré nuestro comando de validación y benchmarking:
>
> ```bash
> python src/benchmark/benchmark_optimizacion.py
> ```
>
> *(El script corre en ~12 segundos en la terminal mostrando las métricas)*
>
> "En este momento, el motor lee Capa Bronce, ejecuta la validación con Pandera, calcula el linaje criptográfico y genera las tablas Gold y Parquet. Noten la consola: **0 errores no controlados**.
>
> Ahora abramos el visualizador geoespacial interactivo generado automáticamente:"
>
> *(Diego abre en el navegador `docs/E2/mapa_distribucion.html`)*
>
> "Aquí observamos las **119 unidades económicas de distribución química** en los 10 municipios de Colima. Al interactuar con el mapa, cada punto muestra su seudónimo `PYME-DIST-COL-XXX`, estrato laboral y distancia métrica al centro comercial de la capital, permitiendo cruzar la concentración geográfica de Tecomán y Manzanillo con la criticidad de los dispositivos que operan."

---

#### Minuto 3:30 – 4:45 | Bloque 4: Hallazgos Analíticos y Linaje Criptográfico Total
> *(Regreso a la presentación: Diapositiva 4 y 5: Hallazgos y Trazabilidad)*
>
> "Entre los hallazgos analíticos más reveladores descubrimos que:
>
> * Analizamos **2,019 vulnerabilidades únicas** en las 6 familias tecnológicas de las PYMES.
> * Las mayores amenazas provienen del vector de red en infraestructura perimetral (módems y cámaras IP), donde se detectaron vulnerabilidades críticas catalogadas en CISA KEV con **explotación activa en campañas de ransomware**.
>
> Pero un observatorio de calidad no sirve si los datos no son auditables. Por ello, el **100 % de los registros de la Capa Oro tienen linaje criptográfico verificable**. Cada fila porta su identificador SHA-256 único, su archivo Bronce de origen y su fecha exacta de ingesta UTC. Si un auditor o científico de datos cuestiona una métrica de riesgo del año 2024, podemos rastrearla en segundos hasta el paquete `.json.gz` crudo del cual provino."

---

#### Minuto 4:45 – 5:45 | Bloque 5: Optimización de Ingeniería y Publicación Abierta (E3)
> *(Cambio a Diapositiva 6: Optimización y Dataset Abierto)*
>
> "En la etapa E3 elevamos el pipeline a estándares de producción industrial:
>
> 1. **Vectorización:** Sustituimos bucles fila por fila en Pandas por lógica vectorizada con `np.select`, logrando una aceleración de **3.54x (+65.6 % más veloz)** en el cálculo de riesgo.
> 2. **Huella de Memoria RAM:** Mediante downcasting de precisión y conversión de columnas a tipos categóricos, redujimos el consumo de memoria en **41.4 % en Capa Oro**, conteniendo el pico global del pipeline en apenas **12.4 MB** mediante `tracemalloc`.
> 3. **Almacenamiento Columnar en Apache Parquet:** Redujimos el peso en disco en **76.8 % en Silver** y **59.6 % en Gold**, acelerando las consultas de lectura hasta **2.56 veces**.
>
> Y no nos quedamos los datos: publicamos el conjunto curado en `data/public/` bajo licencia **Creative Commons Attribution 4.0 (CC BY 4.0)**, con catálogo legible por máquina `metadata.json` y una ficha técnica internacional **Datasheet for Datasets** según la metodología de Gebru et al. de ACM."

---

#### Minuto 5:45 – 7:00 | Bloque 6: Modelo de Sostenibilidad, Aprendizaje y Cierre
> *(Cambio a Diapositiva 7: Modelo de Negocio y Cierre)*
>
> "¿Cómo se sostiene este observatorio en el mundo real? Diseñamos un **modelo de sostenibilidad de triple impacto**:
>
> 1. **Suscripción B2B para Cámaras Empresariales:** Convenios con CANACINTRA y COPARMEX Colima para emitir boletines mensuales de alerta temprana sobre equipos que las pymes agremiadas deben parchar de emergencia.
> 2. **Alianzas con Aseguradoras y Proveedores de Internet (ISPs):** Proveer índices actuariales de ciber-riesgo regional y apoyar a ISPs locales (como Totalplay o Telmex) en la detección preventiva de routers residenciales obsoletos asignados a negocios.
> 3. **Fondos de Ciencia Aplicada:** Financiamiento gubernamental para mitigación de riesgo en infraestructura crítica agroindustrial.
>
> En conclusión: este proyecto no fue un simple ejercicio de clase; fue la construcción de un sistema de datos robusto, resiliente, ético y completamente automatizado vía GitHub Actions que protege el valor económico de nuestro estado.
>
> Muchas gracias. Quedo a su entera disposición para la sesión de preguntas cruzadas."

---

### Recomendaciones Tácticas para el Pitch

1. **Postura y Voz:** Mirar a los ojos a los evaluadores docentes. Voz firme y pausada. Evitar muletillas como "ehh", "este".
2. **Control de Tiempo con Cronómetro:** Tener el celular en modo avión con cronómetro a la vista en el atril o mesa.
   - Si al minuto 2:00 no has empezado la demo en vivo, pasa de inmediato a ella.
   - Si al minuto 5:00 vas terminando optimización, estás en tiempo perfecto para rematar con el modelo de negocio.
3. **Manejo de la Demo en Vivo:** Mantener abierta la terminal de VS Code y el navegador con la pestaña lista de `docs/E2/mapa_distribucion.html` para no perder segundos valiosos cargando ventanas.
