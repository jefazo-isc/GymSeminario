"""Preliminares, Introduccion y Capitulos I a III de la tesina espacioGYM (GROM 21)."""

from __future__ import annotations

from typing import Any


def get_parte1() -> dict[str, Any]:
    """Devuelve metadatos, preliminares, resumenes y capitulos I al III redactados de manera continua."""
    meta = {
        "universidad": "UNIVERSIDAD AUTÓNOMA DE AGUASCALIENTES",
        "centro": "CENTRO DE CIENCIAS BÁSICAS",
        "departamento": "DEPARTAMENTO DE SISTEMAS DE INFORMACIÓN",
        "departamento_titulo": "Departamento de Sistemas de Información",
        "titulo": "Plataforma Web Progresiva con Inteligencia Artificial para la Gestión de un Gimnasio mediante Scrum y DevOps (espacioGYM / GROM 21)",
        "subtitulo": "Documento Recepcional de Tesina — Niveles Macro, Meso y Micro",
        "autores": [
            "Yahir Guevara Cardona · ID 349804",
            "Ricardo Padilla Hernández · ID 352300",
            "Jesús Eduardo Tapia Avalos · ID 243746",
        ],
        "grado": "PARA OPTAR POR EL GRADO DE INGENIERO EN SISTEMAS COMPUTACIONALES",
        "materia": "Seminario de Sistemas Computacionales II · Semestre 9° Grupo B",
        "tutor": "Arturo Elías Ramírez",
        "lugar_fecha": "Aguascalientes, Ags., diciembre de 2026",
        "logo": "06_entrega_final/figuras/UAA_oficial.png",
        "autorizacion_parrafos": [
            "Por medio de la presente se hace constar que el trabajo recepcional titulado «Plataforma Web Progresiva con Inteligencia Artificial para la Gestión de un Gimnasio mediante Scrum y DevOps (espacioGYM / GROM 21)» reúne los requisitos académicos, metodológicos y técnicos establecidos por el Departamento de Sistemas de Información del Centro de Ciencias Básicas de la Universidad Autónoma de Aguascalientes.",
            "El desarrollo documenta integralmente la planeación iterativa, el diseño arquitectónico modular, la persistencia relacional normalizada, las pruebas automatizadas y el despliegue productivo de la plataforma, autorizándose su presentación en modalidad digital para la acreditación de la asignatura Seminario de Sistemas Computacionales II.",
        ],
    }

    agradecimientos = [
        "Se extiende un reconocimiento institucional a la Universidad Autónoma de Aguascalientes y al Centro de Ciencias Básicas por proporcionar la formación profesional, los espacios académicos y el respaldo docente indispensables para concretar este proyecto de ingeniería.",
        "De manera especial se agradece al maestro Arturo Elías Ramírez, tutor de esta tesina, cuya exigencia metodológica y orientación continua en los niveles macro, meso y micro permitieron transformar un prototipo universitario en un sistema verificado bajo criterios formales de ingeniería de software y evidencia verificable.",
        "Se agradece también a los profesores del Departamento de Sistemas de Información por sus observaciones críticas durante las revisiones de avance, a los compañeros que colaboraron en la definición inicial durante Seminario de Sistemas Computacionales I y al personal operativo de GROM 21 por compartir las necesidades reales del establecimiento.",
        "Finalmente, se reconoce el apoyo incondicional de nuestras familias y personas cercanas durante las dieciséis semanas de trabajo intensivo, sin cuya paciencia y acompañamiento no habría sido posible concluir esta etapa formativa.",
    ]

    dedicatorias = [
        "A nuestras familias, por el ejemplo constante de perseverancia, el respaldo en cada semestre de la carrera y la confianza depositada en nuestro esfuerzo académico.",
        "A cada compañero y docente que compartió conocimiento, tiempo y crítica constructiva para llevar este proyecto desde su concepción inicial hasta su entrega final.",
    ]

    acronimos = [
        ("ACID", "Atomicity, Consistency, Isolation, Durability (Atomicidad, Consistencia, Aislamiento y Durabilidad)"),
        ("API", "Application Programming Interface (Interfaz de Programación de Aplicaciones)"),
        ("APK", "Android Package Kit (Paquete de aplicación ejecutable para Android)"),
        ("CD", "Continuous Delivery / Continuous Deployment (Entrega o Despliegue Continuo)"),
        ("CI", "Continuous Integration (Integración Continua)"),
        ("CORS", "Cross-Origin Resource Sharing (Intercambio de Recursos de Origen Cruzado)"),
        ("CRUD", "Create, Read, Update, Delete (Altas, Consultas, Modificaciones y Bajas)"),
        ("CSS", "Cascading Style Sheets (Hojas de Estilo en Cascada)"),
        ("DoD", "Definition of Done (Definición de Terminado)"),
        ("DORA", "DevOps Research and Assessment (Métricas de desempeño de entrega de software)"),
        ("DoR", "Definition of Ready (Definición de Preparado)"),
        ("ESLint", "ECMAScript Linter (Herramienta de análisis estático de código JavaScript/TypeScript)"),
        ("FK", "Foreign Key (Llave Foránea en base de datos relacional)"),
        ("GFM", "GitHub Flavored Markdown (Formato de marcado enriquecido para tablas y texto)"),
        ("GHCR", "GitHub Container Registry (Registro de imágenes de contenedores)"),
        ("HTTP / HTTPS", "Hypertext Transfer Protocol (y su variante cifrada sobre TLS)"),
        ("HU", "Historia de Usuario"),
        ("IA", "Inteligencia Artificial"),
        ("IMC", "Índice de Masa Corporal"),
        ("JSON", "JavaScript Object Notation (Formato de intercambio de datos estructurados)"),
        ("JWT", "JSON Web Token (Token firmado para autenticación sin estado)"),
        ("MoSCoW", "Must have, Should have, Could have, Won't have (Técnica de priorización)"),
        ("MTTR", "Mean Time To Recovery (Tiempo medio de recuperación ante fallos)"),
        ("OAuth / OIDC", "Open Authorization / OpenID Connect (Protocolos federados de identidad)"),
        ("OOXML", "Office Open XML (Estándar abierto para documentos de procesamiento de texto)"),
        ("PWA", "Progressive Web Application (Aplicación Web Progresiva)"),
        ("QR", "Quick Response Code (Código de respuesta rápida para validación de accesos)"),
        ("RBAC", "Role-Based Access Control (Control de Acceso Basado en Roles)"),
        ("REST", "Representational State Transfer (Estilo arquitectónico para servicios web)"),
        ("RF / RNF", "Requisito Funcional / Requisito No Funcional"),
        ("RPO / RTO", "Recovery Point Objective / Recovery Time Objective"),
        ("SDK", "Software Development Kit (Kit de Desarrollo de Software)"),
        ("SPA", "Single Page Application (Aplicación de Página Única)"),
        ("SQL / 3FN", "Structured Query Language / Tercera Forma Normal"),
        ("TLS", "Transport Layer Security (Protocolo criptográfico de transporte seguro)"),
        ("TTS", "Text-to-Speech (Síntesis de voz a partir de texto)"),
        ("UAA", "Universidad Autónoma de Aguascalientes"),
        ("WAL", "Write-Ahead Logging (Modo transaccional de bitácora previa en SQLite)"),
        ("WCAG", "Web Content Accessibility Guidelines (Pautas de Accesibilidad para el Contenido Web)"),
    ]

    # Conteo cuidado del Resumen: ~248 palabras (estrictamente dentro de 150-300)
    resumen = {
        "parrafos": [
            "Esta tesina documenta el diseño, construcción, normalización y validación técnica de espacioGYM (GROM 21), una plataforma web progresiva y aplicación móvil Android orientada a centralizar la operación administrativa y el acompañamiento de entrenamiento en un gimnasio mediante la articulación de Scrum y prácticas DevOps. La problemática abordada comprende tanto la dispersión de registros en mostrador, la verificación manual de membresías y la ausencia de trazabilidad en accesos, como los riesgos habituales de integración tardía y despliegues manuales en equipos universitarios.",
            "El proyecto se organizó en ocho sprints quincenales con tablero trazable bajo priorización MoSCoW y un flujo automatizado en GitHub Actions. La solución final implementa un cliente modular en Angular 19.2 empaquetado también mediante Capacitor 7 para Android, una API REST en Express 5.2.1 con control de acceso por roles, cobros mediante Stripe PaymentIntents, emisión y consumo atómico de códigos QR de un solo uso y una capa de Inteligencia Artificial que combina síntesis de voz con tres especialistas por zona corporal alimentados mediante telemetría JSON real del socio. La persistencia emplea SQLite en modo WAL normalizado en tercera forma normal con diecinueve tablas y llaves foráneas activas.",
            "Los resultados verificados demuestran aprobación integral en doscientas diez pruebas unitarias, cincuenta y dos de integración HTTP y siete suites de servidor, cero secretos expuestos en quinientos noventa y ocho archivos y ocho trabajos continuos en verde. Se delimitan con rigor las mediciones operativas en sitio sujetas a extensión piloto.",
        ],
        "palabras_clave": "gestión de gimnasio, Scrum, DevOps, integración continua, SQLite 3FN, PWA, inteligencia artificial.",
    }

    abstract = {
        "parrafos": [
            "This thesis documents the design, engineering, relational normalization, and technical validation of espacioGYM (GROM 21), a progressive web platform and hybrid Android application built to centralize gym administration and personalized training assistance through the integration of Scrum and DevOps practices. The study addresses both operational fragmentation at the front desk—such as dispersed membership records, unverified access passes, and manual attendance logs—and software engineering risks linked to delayed integration, environment drift, and manual deployments in academic teams.",
            "Development spanned eight two-week sprints governed by MoSCoW prioritization, an enlarged Definition of Done, and automated GitHub Actions gates. The resulting system comprises a modular Angular 19.2 frontend packaged as a Progressive Web App and Capacitor 7 Android application, an Express 5.2.1 REST backend enforcing role-based access control, server-validated Stripe PaymentIntents, single-use ephemeral QR entry tokens, and a dual Artificial Intelligence coach layer pairing voice synthesis with three body-zone specialists fed by real-time user telemetry in JSON format. Persistence runs on SQLite in Write-Ahead Logging mode normalized to Third Normal Form across nineteen tables with enforced foreign keys.",
            "Automated verification confirms full pass rates across 210 unit tests, 52 HTTP integration specs, and seven backend test suites, zero leaked secrets across 598 tracked files, and eight green CI/CD jobs. Remaining field timing observations are transparently framed within pilot-study scope constraints.",
        ],
        "keywords": "gym management, Scrum, DevOps, continuous integration, SQLite 3NF, PWA, artificial intelligence.",
    }

    cuerpo: list[dict[str, Any]] = [
        # INTRODUCCION
        {"type": "h1", "text": "Introducción", "page_break": False},
        {
            "type": "p",
            "text": "La digitalización de establecimientos de acondicionamiento físico de escala local suele oscilar entre dos extremos poco favorables: o bien las operaciones cotidianas continúan apoyándose en libretas de papel y hojas de cálculo inconexas, o bien la administración contrata plataformas comerciales cerradas cuyo costo mensual por sucursal resulta elevado y cuya lógica interna escapa al control del negocio. En ambos escenarios persiste una brecha práctica cuando se pretende articular el control administrativo del mostrador con el seguimiento físico real de cada socio.",
        },
        {
            "type": "p",
            "text": "El presente trabajo desarrolla e integra la plataforma espacioGYM (GROM 21) como respuesta tecnológica y metodológica ante dicha situación. Desde la perspectiva del producto, el sistema reúne autenticación segura, contratación y vigencia de membresías en tiempo real, pasarela de pagos, reservas de clases, validación antifraude mediante códigos QR de un solo uso, inventario comercial y un módulo de orientación física asistida por Inteligencia Artificial. Desde la perspectiva del proceso de ingeniería, la construcción adopta el marco ágil Scrum en mancuerna con prácticas automatizadas de DevOps y DevSecOps.",
        },
        {
            "type": "p",
            "text": "A lo largo de la trayectoria académica del proyecto se produjo una evolución documentada de su alcance y conformación. Lo que inició en Seminario de Sistemas Computacionales I como una propuesta conceptual redactada por seis estudiantes, evolucionó en Seminario de Sistemas Computacionales II hacia una implementación productiva conducida hasta su cierre por tres integrantes, incorporando ajustes arquitectónicos relevantes frente al diseño preliminar. Cada capítulo de esta tesina conserva la trazabilidad entre aquella línea base y las decisiones técnicas que hicieron viable la puesta en marcha real en la nube y en dispositivos Android.",
        },

        # CAPITULO I
        {"type": "h1", "text": "Capítulo I. Introducción y Planteamiento del Problema", "page_break": True},
        {"type": "h2", "text": "1.1 Contexto del proyecto"},
        {
            "type": "p",
            "text": "Un centro de entrenamiento activo gestiona diariamente flujos concurrentes de distinta naturaleza: altas de nuevos clientes, cobros y renovaciones de suscripciones, verificación de vigencia en puerta, programación de clases grupales, ventas de mostrador en tienda de suplementos y atención de dudas técnicas sobre rutinas de ejercicio. Cuando esta información reside en archivos separados o depende de la memoria del personal en turno, cada consulta rutinaria consume tiempo productivo en recepción y abre espacio a discrepancias entre asistencias reales e ingresos registrados.",
        },
        {
            "type": "p",
            "text": "La propuesta espacioGYM (GROM 21) surgió para unificar esos procesos en una arquitectura accesible desde navegadores web, aplicaciones instalables y teléfonos Android. Al mismo tiempo, tratándose de un desarrollo ejecutado por estudiantes de Ingeniería en Sistemas Computacionales bajo restricciones académicas de tiempo, surgió la necesidad de investigar qué mecanismos de organización y verificación continua evitan que un código compartido por varios programadores colapse en las semanas finales previas a la liberación.",
        },
        {"type": "h2", "text": "1.2 Planteamiento del problema"},
        {
            "type": "p",
            "text": "El problema abordado posee una doble dimensión inseparable: una problemática operativa propia del negocio y una problemática de ingeniería vinculada con la construcción colaborativa del software.",
        },
        {
            "type": "p",
            "text": "En el plano operativo, la dispersión de registros impide validar al instante si un usuario mantiene su mensualidad vigente al momento de ingresar, propicia el intercambio indebido de pases o credenciales entre conocidos y dificulta conservar un historial continuo de mediciones antropométricas, asistencias y cargas levantadas. Asimismo, durante horarios de alta afluencia o en ausencia de un entrenador en piso, los socios carecen de una guía inmediata que consulte sus datos reales de progreso y restricciones médicas antes de sugerir ajustes de rutina.",
        },
        {
            "type": "p",
            "text": "En el plano de ingeniería de software, los equipos estudiantiles suelen tropezar con cinco fallas estructurales recurrentes cuando trabajan sin disciplina de integración continua:",
        },
        {
            "type": "list",
            "items": [
                "Planeación rígida o desconectada de entregables verificables, que oculta el avance real del proyecto hasta el cierre del semestre.",
                "Integración tardía entre módulos de frontend, servidor y base de datos desarrollados de forma aislada, acumulando conflictos complejos de fusión.",
                "Pruebas y despliegues ejecutados manualmente, lentos y susceptibles al clásico desajuste de configuración entre el equipo local y el servidor remoto.",
                "Detección tardía de regresiones visuales, fallos de seguridad o ruptura de contratos de interfaz cuando corregirlos resulta más costoso.",
                "Gestión informal de llaves de API, credenciales de pago y variables sensibles dentro del historial de versiones.",
            ],
        },
        {
            "type": "p",
            "text": "Para mantener rigor investigativo, este documento separa de forma explícita las observaciones de partida del establecimiento, las decisiones de diseño adoptadas en código y las mediciones verificadas en repositorio y nube frente a los protocolos de campo que permanecen acotados a muestra piloto.",
        },
        {"type": "h2", "text": "1.3 Preguntas de investigación e hipótesis"},
        {
            "type": "p",
            "text": "Con el propósito de acotar la evaluación empírica del proyecto, se formuló la siguiente pregunta rectora: *¿Cómo se articula Scrum con prácticas DevOps en el desarrollo de una plataforma web progresiva con Inteligencia Artificial para un gimnasio, y qué cambios observables presenta su proceso de entrega y verificación frente a un procedimiento manual equivalente?*",
        },
        {
            "type": "p",
            "text": "De esta interrogante general se desprenden tres preguntas específicas:",
        },
        {
            "type": "list",
            "ordered": True,
            "items": [
                "¿De qué manera se corresponden los eventos y artefactos de Scrum con las compuertas automatizadas de un pipeline de integración y entrega continuas?",
                "¿Qué variaciones verificables en tiempo de entrega, detección temprana de fallos y estabilidad de despliegue produce la automatización continua frente al manejo manual de versiones?",
                "¿Cumple la plataforma construida los requerimientos funcionales, arquitectónicos, de seguridad y de potencial ahorro de carga operativa establecidos para el gimnasio?",
            ],
        },
        {
            "type": "p",
            "text": "A partir de estas preguntas se plantearon tres hipótesis de trabajo que guiaron tanto las pruebas técnicas como el protocolo de validación operativa:",
        },
        {
            "type": "list",
            "items": [
                "H1. Un flujo CI/CD acoplado directamente a la cadencia de *sprints* reduce el tiempo y la intervención humana requeridos para validar y publicar una versión respecto a un despliegue manual equivalente.",
                "H2. La ejecución obligatoria de análisis estático, pruebas unitarias, pruebas de integración y auditoría de secretos ante cada cambio disminuye la probabilidad de introducir regresiones en producción.",
                "H3. La centralización digital de altas, cobros, reservas, validación QR y seguimiento reduce al menos en 40 % la carga de intervención del personal en las tareas administrativas priorizadas.",
            ],
        },
        {
            "type": "p",
            "text": "Se hace constar que H1 y H2 se evalúan con alcance descriptivo y exploratorio sobre el caso estudiado, sin pretender demostrar causalidad estadística universal fuera de las condiciones observadas en el repositorio y la nube del proyecto.",
        },
        {"type": "h2", "text": "1.4 Objetivos del trabajo"},
        {"type": "h3", "text": "1.4.1 Objetivo general"},
        {
            "type": "p",
            "text": "Diseñar, desarrollar e implementar una plataforma web progresiva y móvil híbrida con asistencia de Inteligencia Artificial para la gestión integral de un gimnasio a lo largo de dieciséis semanas distribuidas en ocho *sprints* bajo un enfoque híbrido Scrum-DevOps, verificando su calidad mediante compuertas automatizadas y estableciendo las condiciones medibles para evaluar la reducción de carga operativa en mostrador.",
        },
        {"type": "h3", "text": "1.4.2 Objetivos específicos de producto"},
        {
            "type": "list",
            "ordered": True,
            "items": [
                "Construir un sistema de identidad y control de acceso basado en roles (*RBAC*) con autenticación por contraseña cifrada, Google OAuth 2.0 y separación estricta entre clientes, suscriptores, personal de recepción y administradores.",
                "Desarrollar módulos de gestión comercial que integren catálogo de membresías, cálculo automático de vigencias, pasarela de pagos con Stripe y tienda de productos con control de inventario.",
                "Implementar reservación de clases y emisión/consumo de códigos QR efímeros de un solo uso escaneables desde dispositivos en recepción sin hardware propietario.",
                "Estructurar la persistencia relacional en tercera forma normal con llaves foráneas activas para resguardar historial financiero, bitácora biométrica y registro de cargas levantadas.",
                "Integrar un módulo de Coach Virtual con cuotas de uso y respaldo ante fallos, capaz de sintetizar voz y proveer especialistas por zona corporal alimentados con telemetría JSON real del socio.",
            ],
        },
        {"type": "h3", "text": "1.4.3 Objetivos específicos de proceso"},
        {
            "type": "list",
            "ordered": True,
            "items": [
                "Organizar el ciclo completo en ocho *sprints* quincenales aplicando priorización MoSCoW, tablero de flujo y una Definición de Terminado ampliada con criterios de arquitectura y seguridad.",
                "Implementar un flujo automatizado de integración y despliegue continuo en GitHub Actions que ejecute compilación, análisis estático, pruebas automatizadas, contenerización y publicación web y móvil.",
                "Establecer gobierno de configuración mediante mensajes convencionales, paridad entre entornos local y nube y escaneo automatizado contra exposición de secretos.",
                "Registrar métricas verificables de entrega DORA y desempeño de pruebas para sustentar conclusiones objetivas al término del proyecto.",
            ],
        },
        {"type": "h2", "text": "1.5 Justificación"},
        {
            "type": "p",
            "text": "Desde el punto de vista metodológico, combinar Scrum con prácticas DevOps evita que la agilidad quede reducida a reuniones periódicas carentes de soporte técnico; cada historia de usuario solo alcanza el estado terminado cuando supera comprobaciones reproducibles de código y seguridad. En el ámbito académico, la experiencia documenta decisiones concretas de evolución —desde un boceto conceptual hasta un sistema desplegado con pruebas reales— útiles como referencia reproducible para otros grupos universitarios de ingeniería de software.",
        },
        {
            "type": "p",
            "text": "En el plano operativo, sustituir bitácoras dispersas por una aplicación accesible desde mostrador, navegadores personales y teléfonos Android elimina capturas redundantes, cierra la puerta al uso duplicado de pases de acceso y dota tanto al socio como a la administración de información consolidada para tomar decisiones.",
        },
        {"type": "h2", "text": "1.6 Alcance, delimitaciones y evolución frente a la línea base"},
        {
            "type": "p",
            "text": "El proyecto abarca la construcción completa del cliente web progresivo, la aplicación empaquetada para Android, el servidor REST, la base de datos relacional normalizada, las pasarelas de cobro y las integraciones de Inteligencia Artificial, junto con los flujos automatizados de prueba y despliegue. Por criterio económico y de diseño, el sistema excluye deliberadamente la compra de molinetes electrónicos o hardware RFID propietario —resolviendo el acceso físico mediante lectores de cámara web en recepción— y tampoco entrena modelos lingüísticos desde cero, aprovechando proveedores externos protegidos por cuotas y respaldos.",
        },
        {
            "type": "p",
            "text": "Es pertinente precisar cómo maduraron ciertas delimitaciones entre los documentos iniciales de Seminario I (octubre de 2026) y la versión productiva alcanzada al cierre de Seminario II en diciembre de 2026. Mientras que en la planeación temprana se había pospuesto el cobro electrónico en línea y se preveía entregar únicamente una página web responsiva apoyada en PostgreSQL, durante los *sprints* finales resultó viable y conveniente incorporar pagos con Stripe *PaymentIntents* sin resguardo local de tarjetas, empaquetar la aplicación Android nativa híbrida mediante Capacitor 7 y consolidar SQLite WAL en tercera forma normal para garantizar autonomía completa del servidor en alojamiento en nube. La Tabla 1 resume esta correspondencia evolutiva con transparencia.",
        },
        {
            "type": "table",
            "title": "Comparativa entre la delimitación inicial de Seminario I y el estado productivo de cierre",
            "headers": ["Dimensión del sistema", "Propuesta inicial (Niveles 1–2)", "Implementación verificada al cierre", "Justificación técnica de evolución"],
            "rows": [
                ["Cobros en línea", "Diferidos fuera del alcance inicial; registro manual de pagos.", "Integración completa de Stripe PaymentIntents con validación de cupones en servidor.", "Automatiza activaciones de membresía y compras sin almacenar tarjetas ni exigir cumplimiento PCI complejo en servidor propio."],
                ["Cliente móvil", "Aplicación web responsiva sin paquete instalable nativo.", "PWA en Angular 19.2 más aplicación Android APK generada con Capacitor 7 (API 23–35).", "Habilita instalación en teléfonos y tabletas de recepción compartiendo el mismo código base y WebView HTTPS."],
                ["Control de acceso físico", "Sin hardware propietario de torniquetes; lector con cámara web.", "Mantenido: tokens QR efímeros de un solo uso (used_at) escaneados en /scanner.", "Evita inversión en cerraduras propietarias y bloquea fraude por reenvío de capturas de pantalla."],
                ["Motor relacional", "PostgreSQL planteado en la arquitectura preliminar.", "SQLite WAL con better-sqlite3 normalizado en 3FN (19 tablas, 4 llaves foráneas y 1 vista).", "Brinda atomicidad ACID e integridad referencial sin costos ni latencia de red hacia un gestor separado en entorno gratuito."],
                ["Asistente de IA", "Chatbot informativo básico y consultas frecuentes locales.", "Orquestador con cuotas, caché, síntesis/clonación vocal y 3 especialistas por zona con telemetría JSON.", "Aprovecha los registros reales de asistencia, peso y biometría almacenados en SQLite para personalizar tablas Markdown."],
                ["Alcance de estudio", "Un establecimiento piloto; conclusiones descriptivas sin extrapolación estadística.", "Mantenido: evidencia medida en nube, pruebas automatizadas y pruebas funcionales controladas.", "Mantiene coherencia científica al no generalizar sin muestreo multisede."],
            ],
            "source": "Elaboración propia a partir de la trazabilidad entre los documentos de Seminario I y la revisión final del repositorio.",
            "widths": [2.8, 3.6, 4.4, 4.79],
        },
        {"type": "h2", "text": "1.7 Organización general de la tesina"},
        {
            "type": "p",
            "text": "El resto del documento se estructura de la siguiente manera: el Capítulo II fundamenta los principios de Scrum, DevOps, DevSecOps y métricas de entrega junto con el estado del arte comercial y tecnológico; el Capítulo III detalla la metodología híbrida de trabajo, la priorización del *backlog*, el cronograma de ocho *sprints*, la matriz de riesgos y los requisitos medibles; el Capítulo IV expone la arquitectura implementada en nivel micro, el modelo de datos 3FN, el pipeline CI/CD y los flujos productivos; el Capítulo V concentra los resultados cuantitativos de pruebas, auditorías y límites de validez; y el Capítulo VI sintetiza las conclusiones frente a objetivos e hipótesis y delinea el trabajo futuro.",
        },

        # CAPITULO II
        {"type": "h1", "text": "Capítulo II. Marco Teórico, Estado del Arte y Marco Tecnológico", "page_break": True},
        {"type": "h2", "text": "2.1 Fundamentos teóricos de Scrum y DevOps"},
        {"type": "h3", "text": "2.1.1 Marco ágil Scrum"},
        {
            "type": "p",
            "text": "Desde la formulación del Manifiesto por el Desarrollo Ágil de Software, el énfasis en entregas tempranas de software funcional, la colaboración con el cliente y la capacidad de adaptación frente a requisitos cambiantes desplazó a los esquemas estrictamente secuenciales (Beck et al., 2001). Sobre esa base, Scrum opera como un marco liviano que permite a equipos pequeños abordar problemas complejos de forma adaptativa mediante transparencia, inspección frecuente y adaptación continua (Schwaber y Sutherland, 2020).",
        },
        {
            "type": "p",
            "text": "En Scrum, el trabajo se organiza alrededor de tres responsabilidades claramente delimitadas —Product Owner, Scrum Master y Developers— que colaboran en ciclos de duración fija denominados *sprints*. Cada iteración inicia con la planificación del alcance comprometido (*Sprint Planning*), se coordina diariamente mediante inspecciones breves, culmina con la demostración de un incremento verificable (*Sprint Review*) y cierra con una revisión crítica de proceso (*Sprint Retrospective*). Conforme señalan Schwaber y Sutherland (2020), el incremento solo adquiere valor real cuando satisface una Definición de Terminado explícita que asegure calidad uniforme.",
        },
        {"type": "h3", "text": "2.1.2 Cultura y prácticas de DevOps y DevSecOps"},
        {
            "type": "p",
            "text": "Mientras Scrum ordena la gestión del producto y la interacción humana, DevOps derriba las barreras tradicionales entre quienes construyen el código y quienes lo despliegan y operan (Faustino et al., 2022). Su núcleo técnico descansa en la integración continua, entendida no como la mera compilación nocturna de ramas aisladas, sino como la práctica cotidiana de fusionar cambios pequeños hacia la línea principal verificándolos mediante compilación y baterías automáticas de pruebas (Fowler, 2024). Complementariamente, la entrega continua asegura que cada versión aprobada quede lista en un artefacto reproducible para pasar a producción bajo decisión controlada.",
        },
        {
            "type": "p",
            "text": "Para cuantificar el desempeño objetivo de este flujo de ingeniería sin caer en métricas subjetivas de volumen de líneas escritas, la investigación de Forsgren et al. (2018) y la guía vigente de DORA consolidan indicadores centrados en estabilidad y velocidad de entrega: frecuencia de despliegue, tiempo de entrega de cambios (*lead time*), tasa de fallos tras un cambio, tasa de retrabajo y tiempo medio de recuperación ante incidentes (Harvey, 2026).",
        },
        {
            "type": "p",
            "text": "Al incorporar controles de seguridad desde las etapas tempranas del ciclo de vida —enfoque conocido como DevSecOps—, el pipeline deja de delegar la seguridad a una auditoría tardía al final del proyecto. Revisiones recientes advierten que en entornos pequeños la integración temprana de análisis de dependencias, revisión automatizada de secretos, pruebas negativas de autorización y protección de secretos en variables de entorno reduce drásticamente el costo de remediación frente a vulnerabilidades detectadas en producción (Rajapakse et al., 2022; Bautista Ramos y Yoo, 2025; Sinan et al., 2025).",
        },
        {"type": "h3", "text": "2.1.3 Sinergia operativa entre Scrum y DevOps"},
        {
            "type": "p",
            "text": "La articulación conjunta de Scrum y DevOps crea un ciclo de retroalimentación bidireccional: Scrum decide qué historia de usuario aporta mayor valor en el *sprint* actual y fija sus criterios de aceptación funcional, en tanto que las compuertas DevOps comprueban objetivamente cada entrega de código antes de autorizar la demostración en la *Sprint Review* (Pastrana et al., 2025; El Aouni et al., 2025). En esta tesina dicha sinergia se concretó, como resume la Tabla 2, exigiendo que toda historia vinculada en el tablero contara con pruebas unitarias o de integración, auditoría arquitectónica, verificación de diseño accesible y ejecución limpia en el flujo remoto antes de marcarse como terminada.",
        },
        {
            "type": "table",
            "title": "Correspondencia entre elementos de Scrum y mecanismos DevOps",
            "headers": ["Dimensión metodológica", "Práctica en Scrum", "Instrumentación técnica en DevOps"],
            "rows": [
                ["Selección del incremento", "Refinamiento y Sprint Planning con criterios medibles.", "Asociación de cada historia a pruebas automáticas y contratos de API en el repositorio."],
                ["Integración diaria", "Seguimiento cotidiano de bloqueos en tablero.", "Ramas breves por tarea y validación obligatoria mediante pipeline en cada push o pull request."],
                ["Aseguramiento de calidad", "Definición de Terminado (DoD) compartida.", "Compilación, linter estático, pruebas Karma/Node, chequeo de arquitectura y escaneo de secretos."],
                ["Inspección y aprendizaje", "Sprint Review y Sprint Retrospective.", "Demostración sobre entorno vivo y revisión de métricas DORA, coberturas y fallos de ejecución."],
            ],
            "source": "Elaboración propia fundamentada en Schwaber y Sutherland (2020), Fowler (2024) y Pastrana et al. (2025).",
            "widths": [3.5, 5.5, 6.59],
        },
        {"type": "h2", "text": "2.2 Estado del arte académico y comercial"},
        {"type": "h3", "text": "2.2.1 Evidencia empírica sobre CI/CD y educación en DevOps"},
        {
            "type": "p",
            "text": "La literatura especializada respalda las ventajas de automatizar la integración y entrega de software, aunque matiza sus condiciones en equipos pequeños o contextos académicos. Por una parte, la revisión sistemática de Soares et al. (2022) sobre ciento un estudios empíricos muestra que la integración continua mejora la visibilidad de defectos y acelera las liberaciones, pero exige disciplina en el mantenimiento de las pruebas para que el pipeline no pierda confiabilidad. De manera concordante, Ccallo y Quispe-Quispe (2024) analizaron trece implementaciones en entidades de desarrollo muy pequeñas y concluyeron que las herramientas elegidas deben dimensionarse a la capacidad real del equipo.",
        },
        {
            "type": "p",
            "text": "En el contexto universitario, Fernandes et al. (2022) entrevistaron a catorce docentes de ingeniería de software y documentaron que la principal dificultad estudiantil radica en articular la configuración de contenedores, pipelines y pruebas dentro de calendarios semestrales apretados. A su vez, estudios empíricos recientes sobre evolución de flujos en GitHub Actions confirman que los repositorios activos tienden a madurar gradualmente desde scripts simples de compilación hacia trabajos paralelos especializados de seguridad y publicación de contenedores (Rostami Mazrae et al., 2026). Finalmente, la revisión de Arani et al. (2024) sugiere distinguir claramente entre el empleo de modelos inteligentes para asistir el propio pipeline frente a la integración de Inteligencia Artificial como prestación funcional del producto final, siendo este segundo enfoque el objeto principal de espacioGYM.",
        },
        {"type": "h3", "text": "2.2.2 Plataformas comerciales de gestión de gimnasios"},
        {
            "type": "p",
            "text": "En el mercado comercial existen plataformas consolidadas de administración para centros deportivos y estudios de acondicionamiento físico, entre las que destacan Mindbody y ABC Glofox. Según su documentación comercial consultada en octubre de 2026, Mindbody ofrece gestión de clientes, agenda de clases, pagos y reportes con planes desde 79 USD mensuales por ubicación más módulos complementarios como *AI Concierge* (Mindbody, s. f.), mientras que ABC Glofox comercializa control de membresías, reservas, cobros y automatización comercial desde 99 USD mensuales según región y paquete contratado (ABC Glofox, s. f.).",
        },
        {
            "type": "p",
            "text": "Aunque dichas soluciones comerciales poseen madurez operativa multisede, presentan dos limitantes relevantes para un gimnasio independiente y para un proyecto formativo: imponen tarifas recurrentes en moneda extranjera por sucursal y operan como cajas negras sin apertura hacia el código, la estructura normalizada de datos o la personalización directa del asistente técnico con telemetría de cargas levantadas. La brecha atendida por espacioGYM consiste precisamente en proveer una plataforma abierta, trazable, de costo marginal en infraestructura y con control completo sobre datos y algoritmos, tal como contrasta la Tabla 3.",
        },
        {
            "type": "table",
            "title": "Comparativo documental entre soluciones comerciales y la plataforma espacioGYM",
            "headers": ["Criterio de análisis", "Mindbody", "ABC Glofox", "espacioGYM (GROM 21)"],
            "rows": [
                ["Modelo económico", "Suscripción desde 79 USD/mes por sede y complementos.", "Suscripción desde 99 USD/mes según paquete regional.", "Software propio sin costo de licencia; despliegue en niveles gratuitos o VPS económico."],
                ["Acceso y control QR", "Incluido en suites comerciales; integraciones cerradas.", "Check-in móvil y gestión comercial integrada.", "Tokens efímeros firmados en servidor con consumo atómico de un solo uso (used_at)."],
                ["Inteligencia Artificial", "Asistencia comercial orientativa según plan contratado.", "Automatización de seguimiento comercial y retención.", "Doble modalidad: coaches con voz sintetizada y 3 especialistas por zona con JSON real."],
                ["Auditabilidad técnica", "Código cerrado; sin acceso al esquema interno ni al CI/CD.", "Plataforma SaaS propietaria sin acceso a código fuente.", "Repositorio completo en GitHub, base SQLite 3FN auditable y pipeline de 8 trabajos."],
            ],
            "source": "Elaboración propia con información pública de Mindbody (s. f.) y ABC Glofox (s. f.) contrastada con el repositorio del proyecto.",
            "widths": [3.2, 3.8, 3.8, 4.79],
        },
        {"type": "h2", "text": "2.3 Marco tecnológico y decisiones arquitectónicas"},
        {
            "type": "p",
            "text": "La selección de herramientas tecnológicas priorizó madurez del ecosistema, tipado estricto, facilidad de contenerización y ausencia de costos forzosos de licenciamiento. En la capa visual se adoptó Angular 19.2 con TypeScript 5.7 y componentes *standalone* organizados por dominio funcional, permitiendo compilación optimizada, carga diferida por rutas, capacidades de aplicación web progresiva mediante Service Worker y empaquetado híbrido para Android con Capacitor 7.",
        },
        {
            "type": "p",
            "text": "Para los servicios REST se seleccionó Node.js 22 en entornos de integración continua con Express 5.2.1 en módulos ECMAScript, apoyado en `bcryptjs` para cifrado unidireccional con sal criptográfica, `jsonwebtoken` para tokens JWT de sesión, `google-auth-library` para verificación de tokens federados basados en OpenID Connect (OpenID Foundation, s. f.) y el SDK oficial de Stripe para procesar cobros mediante `PaymentIntents` con validación de cupones del lado del servidor.",
        },
        {
            "type": "p",
            "text": "En persistencia de datos se registró la evolución más importante respecto al boceto de Seminario I: si bien inicialmente se había considerado PostgreSQL sobre un servidor separado, las condiciones de despliegue unificado en Render llevaron a consolidar SQLite mediante `better-sqlite3` configurado con bitácora previa (`WAL`) e integridad referencial activada (`PRAGMA foreign_keys = ON`). En noviembre de 2026 dicha base fue normalizada hasta tercera forma normal, alcanzando diecinueve tablas en catálogo, cuatro restricciones de llave foránea activas, cinco índices de rendimiento y la vista relacional `v_membership_catalog`. La orquestación portátil emplea Docker y Docker Compose (Docker, s. f.) junto con GitHub Actions para compilar, probar y publicar automáticamente artefactos e imágenes en GHCR (GitHub, s. f.).",
        },
        {"type": "h2", "text": "2.4 Inteligencia Artificial y reglas de seguridad del dominio"},
        {
            "type": "p",
            "text": "El aprovechamiento de modelos generativos dentro de un establecimiento deportivo requiere salvaguardas precisas para evitar alucinaciones peligrosas o fugas de información confidencial. En espacioGYM se implantaron tres reglas arquitectónicas no negociables: primero, las decisiones sobre vigencia de suscripciones, saldos de inventario y permisos de acceso se resuelven exclusivamente de manera determinista en SQLite, nunca mediante inferencia probabilística del modelo; segundo, la capa de IA aplica limitación de peticiones (`rate limiting`) y cuotas diarias por usuario almacenadas en base de datos para acotar costos; tercero, las recomendaciones de rutina advierten expresamente que no sustituyen diagnóstico clínico ni valoración médica profesional.",
        },
        {
            "type": "p",
            "text": "Adicionalmente, siguiendo patrones de resiliencia con disyuntores (*circuit breakers*) y mecanismos de respaldo documentados en arquitecturas modernas de servicios (Argakoesoemah y Candra, 2024), el subsistema conversacional separa la generación de texto del motor vocal: cuando los cinco coaches de personalidad requieren audio y el nodo local de clonación Chatterbox no se encuentra en línea, el servicio conmuta automáticamente hacia Gemini TTS o síntesis del navegador, mientras que los tres especialistas personalizados por zona corporal (`torso`, `pierna`, `core`) prescinden por diseño de audio introductorio para concentrar toda su salida en tablas analíticas Markdown basadas en los datos reales del usuario.",
        },

        # CAPITULO III
        {"type": "h1", "text": "Capítulo III. Metodología y Propuesta de Solución", "page_break": True},
        {"type": "h2", "text": "3.1 Diseño metodológico del estudio"},
        {
            "type": "p",
            "text": "La investigación corresponde a un estudio de caso aplicado de carácter tecnológico y descriptivo, siguiendo los lineamientos institucionales para la estructuración mesometodológica y microestructural de proyectos de software (Elías, 2026). El estudio distingue dos unidades de análisis complementarias: por un lado, el flujo de tareas administrativas del gimnasio como medida potencial de eficiencia operativa; por otro, cada integración o cambio en el repositorio como unidad observable del proceso técnico de entrega.",
        },
        {
            "type": "p",
            "text": "Como fuente objetiva de verificación se conservaron el historial íntegro de *commits* en Git, los registros públicos de ejecución de GitHub Actions, los reportes de cobertura de pruebas unitarias e integración, los resultados de las suites de servidor y los esquemas SQL ejecutados en la base de datos. Las comparaciones entre tiempos manuales t_{0} y asistidos t_{1} en mostrador quedaron formalizadas mediante el protocolo del Anexo A con estricto apego a la separación entre evidencia ejecutada y pilotaje de campo.",
        },
        {"type": "h2", "text": "3.2 Estructura organizacional y articulación mesometodológica"},
        {
            "type": "p",
            "text": "Tras la transición desde el equipo inicial de seis estudiantes de Seminario I hacia los tres integrantes responsables del desarrollo integral en Seminario II, las responsabilidades Scrum y DevOps se distribuyeron sin puntos únicos de bloqueo en el flujo de trabajo, tal como detalla la Tabla 4.",
        },
        {
            "type": "table",
            "title": "Asignación de responsabilidades Scrum y operativas DevOps en el cierre del equipo",
            "headers": ["Responsable / Rol", "Foco en gestión Scrum", "Responsabilidad técnica y DevOps", "Acuerdos de operación"],
            "rows": [
                ["Yahir Guevara Cardona (Product Ownership y Backend)", "Priorización MoSCoW del backlog, refinamiento de criterios y enlace con requerimientos del gimnasio.", "API REST en Express, esquema SQLite 3FN, pagos Stripe, orquestación IA, voz TTS y despliegue en Render.", "Todo endpoint nuevo incorpora pruebas Node y mantiene paridad espejo entre server/ y back/."],
                ["Ricardo Padilla Hernández (Scrum Master y CI/CD)", "Seguimiento del tablero de flujo, control de trabajo en curso y facilitación de retrospectivas.", "Mantenimiento del pipeline en GitHub Actions, baterías Karma/Jasmine, compilación y publicación en GHCR.", "Bloqueo inmediato ante fallos de pipeline en rama main; revisión de métricas de corrida."],
                ["Jesús Eduardo Tapia Avalos (Frontend PWA y Seguridad)", "Validación de experiencia de usuario, accesibilidad en móvil y aceptación visual de entregas.", "Arquitectura modular Angular 19, empaquetado Android Capacitor 7, contraste WCAG y auditoría de secretos.", "Cero credenciales en código fuente; verificación estricta de tipos y fronteras arquitectónicas."],
            ],
            "source": "Elaboración propia a partir de la bitácora organizacional de Seminario de Sistemas Computacionales II.",
            "widths": [3.5, 4.0, 4.3, 3.79],
        },
        {
            "type": "p",
            "text": "Cada historia ingresó al tablero bajo una Definición de Preparado (*DoR*) que exigía descripción clara del rol beneficiado, prioridad MoSCoW y criterios de comprobación verificables. Una vez en desarrollo, el ciclo cotidiano enlazó la codificación local con las compuertas remotas mostradas en la Figura 1, garantizando que la revisión humana del *Sprint Review* operara siempre sobre incrementos previamente validados en la nube.",
        },
        {
            "type": "figure",
            "path": "06_entrega_final/figuras/fig_02_scrum_devops_ciclo.png",
            "caption": "Articulación mesometodológica entre eventos de Scrum, compuertas automatizadas de CI/CD y retroalimentación DORA.",
            "source": "Elaboración propia basada en el flujo operativo documentado en el repositorio del proyecto.",
            "width_cm": 15.0,
        },
        {"type": "h2", "text": "3.3 Planificación iterativa de los ocho sprints y trazabilidad del backlog"},
        {
            "type": "p",
            "text": "El horizonte de trabajo de dieciséis semanas se dividió en ocho *sprints* de dos semanas cada uno. La Tabla 5 sintetiza la progresión real desde la etapa fundacional del producto mínimo viable hasta la estabilización final de diciembre de 2026.",
        },
        {
            "type": "table",
            "title": "Cronograma consolidado e incrementos verificados a lo largo de ocho sprints",
            "headers": ["Sprint", "Objetivo principal", "Módulos y prácticas incorporadas", "Evidencia consolidada"],
            "rows": [
                ["S1–S2", "Línea base MVP y acceso inicial.", "Sitio informativo, mapa, horarios, autenticación inicial, tablero e infraestructura Git.", "Repositorio inicializado y vistas navegables."],
                ["S3–S4", "Núcleo funcional web y reservas.", "Catálogo de planes y ejercicios, reservas (/f2), asistencias (/f3) y primer servidor Express.", "Despliegue estático inicial y endpoints REST en nube."],
                ["S5", "Rediseño visual y frontera de datos.", "Tokens de diseño accesible claro/oscuro, desacoplamiento por InjectionToken y carga diferida.", "Verificación WCAG (check:design) y 27 páginas conformes."],
                ["S6", "Automatización CI/CD y SQLite WAL.", "Flujo continuo en GitHub Actions, JWT + Google OAuth y unificación relacional en SQLite WAL.", "Corridas CI automatizadas, auditoría de secretos e imágenes OCI."],
                ["S7", "Resiliencia, PWA y pruebas amplias.", "QR determinista/efímero, IA con cuotas y respaldos, correo HTTPS y Service Worker PWA.", "Baterías unitarias e integración y capturas en entorno vivo."],
                ["S8", "Consolidación productiva final.", "Stripe PaymentIntents, APK Android Capacitor 7, normalización SQLite 3FN y 3 coaches con telemetría JSON.", "210 unit + 52 int + 7 backend tests y 8 jobs CI/CD en verde."],
            ],
            "source": "Elaboración propia con base en el historial de versiones de Git y entregas acumuladas de Seminario I y II.",
            "widths": [1.8, 3.6, 5.4, 4.79],
        },
        {
            "type": "p",
            "text": "Para ordenar el alcance ante restricciones semestrales de tiempo se aplicó la técnica MoSCoW (*Must have, Should have, Could have, Won't have*), priorizando la columna vertebral de autenticación, membresías y control de acceso antes de incorporar analítica y capacidades avanzadas de Inteligencia Artificial. La Tabla 6 concentra la trazabilidad entre las historias principales del *backlog* y sus implementaciones comprobables.",
        },
        {
            "type": "table",
            "title": "Matriz resumida de trazabilidad del Product Backlog priorizado bajo MoSCoW",
            "headers": ["Identificador", "Elemento del backlog", "Prioridad", "Sprint", "Estado e implementación verificada"],
            "rows": [
                ["HU-01..04", "Sitio institucional, ubicación, horarios y arquitectura base + CI.", "Must", "S1", "Terminada; vistas públicas responsivas y pipeline activo en GitHub."],
                ["HU-05..09", "Registro, login seguro (bcryptjs/JWT), recuperación, RBAC y Google OAuth.", "Must / Should", "S2–S6", "Terminada; auth.routes.js y 5 guardias en route.guards.ts."],
                ["HU-10..13", "Catálogo de cursos, horarios, videos y diseño responsivo WCAG.", "Must", "S3–S5", "Terminada; verificación automática claro/oscuro y carga diferida."],
                ["HU-14..18", "Gestión de membresías, vigencia en tiempo real, inventario y cobros Stripe.", "Must / Should", "S4–S8", "Terminada; planes normalizados en 3FN, 40 productos y Stripe PaymentIntents."],
                ["HU-20..21", "Capa IA con cuotas, fallbacks, síntesis TTS y coaches personalizados.", "Must", "S5–S8", "Terminada; 5 coaches con voz + 3 especialistas torso/pierna/core con JSON."],
                ["HU-23..26", "Reservas, bitácora de actividad, emisión QR y validación única en acceso.", "Must", "S4–S7", "Terminada; tokens efímeros con marca atómica used_at en /scanner."],
                ["HU-27..30", "Tablero de métricas, pruebas integrales, Docker/GHCR y empaquetado Android.", "Must / Should", "S6–S8", "Terminada; Chart.js sobre SQLite, 8 trabajos CI y APK Capacitor 7."],
            ],
            "source": "Elaboración propia a partir del catálogo de historias SCRUM y auditoría directa del código fuente.",
            "widths": [2.2, 4.9, 2.0, 1.6, 4.89],
        },
        {"type": "h2", "text": "3.4 Definición de Terminado ampliada y gestión de riesgos"},
        {
            "type": "p",
            "text": "La Definición de Terminado (*DoD*) adoptada por el equipo superó el criterio meramente visual de las interfaces. Ninguna funcionalidad se aceptó en la rama principal sin comprobar simultáneamente compilación estricta de TypeScript (`npm run typecheck`), cumplimiento de reglas arquitectónicas sin tipos `any` (`check:architecture`), contraste accesible (`check:design`), análisis ESLint en integración continua, aprobación completa de las suites automatizadas de frontend y servidor, escaneo negativo de secretos (`check-secrets.cjs` y *TruffleHog*) y paridad sincronizada entre la carpeta de servidor local y la carpeta de despliegue en Render.",
        },
        {
            "type": "p",
            "text": "Dado que Scrum carece por sí mismo de un registro formal de riesgos técnicos (Azañedo y Dávila, 2025; Tavares et al., 2021), el proyecto mantuvo una matriz viva revisada al cierre de cada retrospectiva. La Tabla 7 resume los riesgos críticos atendidos y las salvaguardas implementadas directamente en código o proceso.",
        },
        {
            "type": "table",
            "title": "Matriz de riesgos metodológicos, técnicos y operativos mitigados",
            "headers": ["Código y riesgo", "Impacto", "Mecanismo preventivo y mitigación implementada"],
            "rows": [
                ["R1. Corrupción o pérdida de integridad referencial en BD", "Crítico", "Activación física de PRAGMA foreign_keys = ON, modo WAL y esquema normalizado en 3FN."],
                ["R2. Caída o agotamiento de cuotas en API externa de IA", "Alto", "Limitación de 20 req/min en IA, cuotas en user_quotas, caché en ia_cache y respaldo Gemini TTS."],
                ["R3. Manipulación de precios o cupones desde el navegador", "Crítico", "Cálculo exclusivo de importes, descuentos Stripe y saldos de inventario del lado del servidor."],
                ["R4. Acceso indebido por roles o reutilización de pases QR", "Crítico", "Guardias RBAC estrictos (noReceptionExerciseGuard) y consumo atómico de qr_tokens mediante used_at."],
                ["R5. Regresiones al integrar código entre múltiples autores", "Alto", "Compuerta obligatoria con 210 pruebas unitarias, 52 de integración y 7 suites backend en GitHub Actions."],
                ["R6. Exposición accidental de llaves privadas o secretos en Git", "Crítico", "Escaneo automatizado con check-secrets.cjs (598 archivos) y TruffleHog previo a publicación."],
            ],
            "source": "Elaboración propia basada en la gestión ágil de riesgos (Tavares et al., 2021) y controles implementados.",
            "widths": [4.3, 2.0, 9.29],
        },
        {"type": "h2", "text": "3.5 Requisitos medibles y protocolo de evaluación operativa"},
        {
            "type": "p",
            "text": "Para contrastar objetivamente las hipótesis y el cumplimiento del producto, se operacionalizaron requisitos funcionales (`RF-01` a `RF-09`) y no funcionales (`RNF-01` a `RNF-07`). Entre los criterios medibles destacan la exigencia de latencia acotada, disponibilidad monitoreada, protección criptográfica en tránsito HTTPS, integridad transaccional ante peticiones concurrentes de acceso o compra, accesibilidad verificada por contraste y trazabilidad completa en repositorio.",
        },
        {
            "type": "p",
            "text": "Finalmente, el protocolo para evaluar la hipótesis H3 sobre reducción de carga operativa define para cada tarea administrativa j un tiempo representativo manual t_{0j} y un tiempo asistido por la plataforma t_{1j} sobre un volumen fijo mensual de operaciones v_{j}, computando la reducción porcentual agregada mediante la expresión:",
        },
        {"type": "eq", "formula": "R = 100 × [ Σ(v_{j} · t_{0j}) − Σ(v_{j} · t_{1j}) ] / Σ(v_{j} · t_{0j})", "number": "1"},
        {
            "type": "p",
            "text": "En dicha formulación, las cargas totales C_{0} = Σ(v_{j} · t_{0j}) y C_{1} = Σ(v_{j} · t_{1j}) permiten verificar la meta R ≥ 40 % sin confundir mejoras de usabilidad superficial con trabajo trasladado de forma oculta hacia hojas de cálculo paralelas.",
        },
    ]

    return {
        "meta": meta,
        "agradecimientos": agradecimientos,
        "dedicatorias": dedicatorias,
        "acronimos": acronimos,
        "resumen": resumen,
        "abstract": abstract,
        "cuerpo_parte1": cuerpo,
    }
