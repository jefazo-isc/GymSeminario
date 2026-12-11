"""Capitulos IV a VI, Referencias APA 7 y Anexos A-D de la tesina espacioGYM (GROM 21)."""

from __future__ import annotations

from typing import Any


def get_parte2() -> dict[str, Any]:
    """Devuelve los bloques estructurados de los capitulos IV al VI, referencias y anexos."""
    cuerpo: list[dict[str, Any]] = [
        # CAPITULO IV
        {"type": "h1", "text": "Capítulo IV. Implementación y Desarrollo en Nivel Micro", "page_break": True},
        {"type": "h2", "text": "4.1 Arquitectura modular en tres capas y cliente Angular 19.2"},
        {
            "type": "p",
            "text": "La plataforma espacioGYM (GROM 21) opera sobre una arquitectura desacoplada de tres capas diseñada para separar la presentación interactiva, la lógica de negocio con estado y la persistencia relacional autónoma (Elías, 2026). Como ilustra la Figura 2, toda comunicación desde el navegador o la aplicación móvil viaja cifrada hacia los enrutadores REST de Express, los cuales autentican cada solicitud mediante tokens JWT y aplican reglas deterministas antes de consultar SQLite o invocar servicios externos.",
        },
        {
            "type": "figure",
            "path": "06_entrega_final/figuras/fig_01_arquitectura_tres_capas.png",
            "caption": "Arquitectura desacoplada de tres capas, canales seguros y servicios integrados de espacioGYM.",
            "source": "Elaboración propia a partir de la inspección del código fuente en server/ y src/app/.",
            "width_cm": 15.2,
        },
        {
            "type": "p",
            "text": "En la capa cliente, el código se organizó con Angular 19.2 y componentes *standalone* cargados de manera diferida desde `src/app/app.routes.ts`. Mediante la convención de fronteras impuesta por `scripts/check-architecture.cjs`, ninguna de las veintisiete páginas productivas distribuidas en trece módulos funcionales bajo `src/app/features/` invoca directamente `HttpClient` ni manipula datos sensibles de almacenamiento sin pasar por servicios de dominio y repositorios inyectables (`InjectionToken`). Dicha verificación estática garantiza además cero ocurrencias explícitas del tipo inseguro `any` en código productivo.",
        },
        {
            "type": "p",
            "text": "El acceso a cada ruta se regula mediante cinco guardias combinables definidos en `route.guards.ts`: `authGuard` exige sesión válida; `subscriptionGuard` restringe los módulos exclusivos a socios con membresía vigente; `receptionOrAdminGuard` habilita operaciones de mostrador; `adminGuard` reserva el tablero analítico financiero al perfil administrador; y `noReceptionExerciseGuard` impide explícitamente que las cuentas operativas de recepción ingresen a pantallas de entrenamiento personal o compra comercial. La Tabla 8 concentra el mapa funcional completo.",
        },
        {
            "type": "table",
            "title": "Distribución de rutas, módulos funcionales y guardias RBAC en Angular 19.2",
            "headers": ["Ruta", "Módulo", "Guardias asignados", "Responsabilidad principal"],
            "rows": [
                ["/home y /auth/*", "home, auth", "Pública", "Portada institucional, registro, correo, recuperación y Google OAuth."],
                ["/membresias y /estado-cuenta", "memberships, billing", "noReception / authGuard", "Comparativa de 4 planes, cupones, checkout Stripe e historial de vigencia."],
                ["/productos y /videos", "products, training", "noReceptionExerciseGuard", "Catálogo de 40 artículos con compra Stripe y biblioteca audiovisual."],
                ["/micuenta", "profile", "authGuard", "Perfil biométrico del socio, cálculo de IMC y serie histórica corporal."],
                ["/actividad, /f2 y /f3", "activity, training", "auth + subscriptionGuard", "Bitácora de cargas levantadas, reservación de turnos y pase QR dinámico."],
                ["/coach-ia", "coach", "auth + subscriptionGuard", "Generador de rutinas semanales y chat con especialistas por zona o voz."],
                ["/scanner, /editar1 y /editar2", "training, admin", "receptionOrAdminGuard", "Lector QR en recepción con consumo único y administración operativa."],
                ["/graficos", "admin", "adminGuard", "Analítica financiera, ocupación y asistencias con Chart.js."],
            ],
            "source": "Elaboración propia basada en src/app/app.routes.ts y auditoría arquitectónica del cliente.",
            "widths": [3.1, 2.6, 4.6, 5.29],
        },
        {
            "type": "p",
            "text": "En materia visual y de accesibilidad, el sistema incorpora un selector de tema claro y oscuro con persistencia segura previa al pintado inicial (*pre-paint*), verificado automáticamente mediante `scripts/check-design.cjs` sobre veinticinco combinaciones cromáticas de texto, superficies y botones.",
        },
        {"type": "h2", "text": "4.2 Aplicación móvil híbrida para Android con Capacitor 7"},
        {
            "type": "p",
            "text": "Con objeto de facilitar tanto el uso personal de los socios como la operación en tabletas de mostrador sin duplicar el desarrollo en un lenguaje separado, el cliente web compilado (`ng build --configuration production --base-href /`) se integró con Capacitor 7 (`@capacitor/core` y `@capacitor/android` versión `7.6.10`) bajo el identificador de paquete `mx.uaa.espaciogym.grom21` y nombre visible *GROM 21 espacioGYM*.",
        },
        {
            "type": "p",
            "text": "Según consta en `android/variables.gradle` y `capacitor.config.ts`, la compilación Android admite dispositivos desde `minSdkVersion = 23` (Android 6.0) hasta `compileSdkVersion = 35` y `targetSdkVersion = 35` (Android 15), sirviendo los recursos dentro de un WebView configurado obligatoriamente con esquema seguro (`androidScheme: \"https\"`), bloqueo de contenido mixto e integración nativa de identidad mediante *GoogleAuth*, *SplashScreen* y *StatusBar*.",
        },
        {"type": "h2", "text": "4.3 Servicios web REST, pagos Stripe y control QR antifraude"},
        {
            "type": "p",
            "text": "El servidor backend en `server/index.js` —mantenido en paridad exacta con el directorio `back/` destinado a Render— ejecuta Express `5.2.1` sobre Node.js con limitación perimetral de tráfico (`express-rate-limit` fijado en `120` peticiones por minuto en rutas generales y `20` por minuto en rutas de Inteligencia Artificial vía `limiterIA`). Los enrutadores se dividen en siete dominios (`auth`, `membership`, `stripe`, `qr`, `profile`, `training` y `products`), apoyados en siete servicios especializados (`db`, `aiProvider`, `routineCoach`, `coachChat`, `coachVoice`, `email` y `quota`).",
        },
        {
            "type": "p",
            "text": "Dos flujos críticos ilustran la solidez de los contratos implementados en servidor frente a manipulaciones del cliente:",
        },
        {
            "type": "list",
            "ordered": True,
            "items": [
                "Pasarela Stripe y validación de cupones (`stripe.routes.js`): al confirmar la contratación de una membresía o compra de tienda, el navegador envía únicamente identificadores de plan, artículos y código promocional opcional. El servidor consulta los precios autorizados en SQLite, aplica porcentajes de descuento vigentes, genera o verifica el `PaymentIntent` a través del SDK `stripe ^23.2.0` y registra de manera atómica el comprobante en `stripe_transactions` junto con el movimiento en `memberships` y `membership_history`.",
                "Emisión y consumo único de códigos QR (`qr.routes.js`): al solicitar acceso desde `/f3` o confirmar reserva, el servidor genera un token temporal vinculado al correo del socio y con marca de expiración. Cuando el personal autorizado escanea dicho código desde `/scanner`, el backend verifica vigencia de membresía en base de datos, impide el doble uso revisando si `used_at` ya posee marca temporal y ejecuta la actualización atómica del consumo junto con el alta de asistencia en `attendances`.",
            ],
        },
        {"type": "h2", "text": "4.4 Normalización relacional en 3FN sobre SQLite WAL"},
        {
            "type": "p",
            "text": "Uno de los refinamientos técnicos de mayor impacto en el cierre del proyecto consistió en normalizar el esquema SQLite configurado en `server/services/db.js` con modo transaccional `journal_mode = WAL`, `synchronous = NORMAL` y cumplimiento físico de llaves foráneas activado mediante `PRAGMA foreign_keys = ON`. Anteriormente, las prestaciones incluidas en cada membresía se repetían como cadenas JSON dentro de las suscripciones individuales. Para alcanzar la tercera forma normal (3FN), se extrajo el catálogo maestro en `membership_plans` y sus beneficios atómicos en `membership_plan_benefits` mediante una relación uno a muchos con propagación automática (`ON DELETE CASCADE ON UPDATE CASCADE`).",
        },
        {
            "type": "p",
            "text": "De manera paralela, se creó la tabla maestra `muscle_groups` para normalizar los ocho grupos musculares vinculados con cada zona corporal (`torso`, `pierna`, `core`, `general`) y su especialista asignado, conectándola mediante llave foránea hacia `workout_logs`. En conjunto, el catálogo `sqlite_master` quedó conformado por diecinueve tablas (dieciocho de negocio más `sqlite_sequence`), cuatro restricciones `FOREIGN KEY` verificables en tiempo de ejecución, cinco índices de consulta sobre membresías, planes, asistencias y bitácoras, además de la vista `v_membership_catalog`. La Figura 3 representa estas relaciones y el Listado técnico 1 reproduce la definición DDL efectiva.",
        },
        {
            "type": "figure",
            "path": "06_entrega_final/figuras/fig_04_modelo_relacional_3fn.png",
            "caption": "Esquema normalizado en Tercera Forma Normal (3FN), llaves foráneas activas y vista unificada en SQLite WAL.",
            "source": "Elaboración propia a partir del archivo server/services/db.js.",
            "width_cm": 15.2,
        },
        {
            "type": "code",
            "title": "Definición de tablas normalizadas en 3FN, integridad referencial y vista en server/services/db.js",
            "code": (
                "PRAGMA journal_mode = WAL;\n"
                "PRAGMA synchronous = NORMAL;\n"
                "PRAGMA foreign_keys = ON;\n\n"
                "CREATE TABLE IF NOT EXISTS membership_plans (\n"
                "  id TEXT PRIMARY KEY, nombre TEXT UNIQUE NOT NULL, precio REAL NOT NULL,\n"
                "  periodo TEXT NOT NULL, duracion_dias INTEGER NOT NULL DEFAULT 30, activo INTEGER NOT NULL DEFAULT 1\n"
                ");\n"
                "CREATE TABLE IF NOT EXISTS membership_plan_benefits (\n"
                "  id INTEGER PRIMARY KEY AUTOINCREMENT, plan_id TEXT NOT NULL, beneficio TEXT NOT NULL,\n"
                "  orden INTEGER NOT NULL DEFAULT 0, UNIQUE(plan_id, orden),\n"
                "  FOREIGN KEY (plan_id) REFERENCES membership_plans(id) ON DELETE CASCADE ON UPDATE CASCADE\n"
                ");\n"
                "CREATE TABLE IF NOT EXISTS muscle_groups (\n"
                "  id TEXT PRIMARY KEY, nombre TEXT UNIQUE NOT NULL,\n"
                "  zona_corporal TEXT NOT NULL CHECK (zona_corporal IN ('torso', 'pierna', 'core', 'general')),\n"
                "  coach_id TEXT NOT NULL\n"
                ");\n"
                "CREATE VIEW IF NOT EXISTS v_membership_catalog AS\n"
                "  SELECT p.id AS plan_id, p.nombre AS plan_nombre, p.precio, p.periodo, p.duracion_dias,\n"
                "         b.orden, b.beneficio\n"
                "  FROM membership_plans p LEFT JOIN membership_plan_benefits b ON b.plan_id = p.id\n"
                "  WHERE p.activo = 1 ORDER BY p.precio ASC, b.orden ASC;"
            ),
            "source": "Fragmento verificado directamente en server/services/db.js y back/services/db.js.",
        },
        {
            "type": "p",
            "text": "Sobre este catálogo relacional quedaron sembrados de fábrica cuatro planes oficiales (*Básico* a $499 MXN mensuales, *Pro Fitness* a $799 MXN mensuales, *Black Elite* a $1,200 MXN trimestrales y *Estudiante* a $399 MXN mensuales) con doce beneficios atómicos normalizados, cuarenta productos en inventario de tienda y ocho grupos musculares mapeados a los coaches inteligentes.",
        },
        {"type": "h2", "text": "4.5 Subsistema de Coach IA en doble modalidad y telemetría JSON"},
        {
            "type": "p",
            "text": "El módulo conversacional `/coach-ia` se consolidó en `server/services/coachChat.service.js` y `coachVoice.service.js` bajo dos modalidades diferenciadas según el objetivo del usuario dentro del gimnasio:",
        },
        {
            "type": "list",
            "items": [
                "Coaches de personalidad con síntesis y clonación de voz: cinco perfiles (`patricio`, `temach`, `arnold`, `barbara` y `chavo`) provistos de pista introductoria pregrabada (`hasIntroAudio: true`) y locución bajo demanda en `POST /api/coach/tts`. La arquitectura vocal prioriza un servicio local de clonación vía Chatterbox y, en caso de no hallar el nodo vocal activo, conmuta automáticamente hacia Gemini TTS previa limpieza de marcado Markdown en `limpiarTextoParaVoz`.",
                "Coaches personalizados por zona corporal con enfoque analítico: tres especialistas orientados a precisión técnica (`torso` — Héctor «Titan» Morales; `pierna` — Valeria «Apex» Navarro; y `core` — Mateo «Pulse» Vega) marcados con `personalizado: true`, `hasIntroAudio: false` y `hasVoice: false`. Sus instrucciones de sistema (*prompts*) obligan a diagnosticar las cifras reales del socio y responder con tablas estructuradas en Markdown GFM renderizadas nativamente en la vista.",
            ],
        },
        {
            "type": "p",
            "text": "Cada consulta al chat ejecuta la función `buildUserJsonContext`, la cual consolida los datos almacenados en SQLite junto con el historial reciente enviado por el cliente en un objeto JSON unificado (`DATOS_REALES_USUARIO_JSON`) mostrado de forma resumida en el Listado técnico 2.",
        },
        {
            "type": "code",
            "title": "Estructura JSON consolidada en buildUserJsonContext (server/services/coachChat.service.js)",
            "code": (
                "{\n"
                "  \"socio\": { \"nombre\", \"edad\", \"objetivo\", \"nivel\", \"pesoCorporalkg\", \"alturaCm\", \"imc\", \"restriccionesMedicas\" },\n"
                "  \"membresia\": { \"plan\", \"estado\", \"vigenciaHasta\" },\n"
                "  \"asistencia\": { \"totalAsistencias\", \"asistenciasUltimos30Dias\", \"ultimaAsistencia\", \"conteoPorClase\", \"reservasProximas\" },\n"
                "  \"recuentoPesoYEntrenamiento\": { \"totalRegistros\", \"pesoTotalMovidoKg\", \"recordMaximoKg\", \"ejercicioRecord\", \"volumenPorGrupoMuscular\" },\n"
                "  \"medicionesCorporalesRecientes\": [],\n"
                "  \"rutinaActiva\": { \"titulo\", \"origen\" }\n"
                "}"
            ),
            "source": "Contrato verificado en server/services/coachChat.service.js.",
        },
        {"type": "h2", "text": "4.6 Pipeline CI/CD de ocho trabajos y contenerización en GitHub Actions"},
        {
            "type": "p",
            "text": "Todo *push* o *pull request* dirigido a las ramas `main` o `develop` dispara el flujo declarativo `.github/workflows/ci.yml` sobre máquinas virtuales `ubuntu-24.04` con Node.js 22 LTS. Como muestra la Figura 4, el flujo orquesta ocho trabajos dependientes, complementados por el flujo dedicado `.github/workflows/android-apk.yml` que prepara Java 21 y Gradle para compilar el paquete `espacioGYM-android-debug-apk`.",
        },
        {
            "type": "figure",
            "path": "06_entrega_final/figuras/fig_03_pipeline_cicd_8jobs.png",
            "caption": "Arquitectura de los ocho trabajos en ci.yml y generación automatizada del APK en android-apk.yml.",
            "source": "Elaboración propia a partir de .github/workflows/ci.yml y .github/workflows/android-apk.yml.",
            "width_cm": 15.2,
        },
        {
            "type": "code",
            "title": "Fragmento estructural de compuertas y publicación en .github/workflows/ci.yml",
            "code": (
                "name: espacioGYM CI/CD Pipeline\n"
                "on: { push: { branches: [main, develop] }, pull_request: { branches: [main, develop] } }\n"
                "jobs:\n"
                "  build-and-verify:  # npm ci + ng build producción + ESLint v9 (cero advertencias)\n"
                "  unit-tests:        # Karma + Jasmine ChromeHeadless + artefacto cobertura\n"
                "  integration-tests: # HttpClientTesting + karma.integration.conf.js\n"
                "  security-audit:    # check-secrets.cjs + npm audit + TruffleHog\n"
                "  backend-tests:     # node --test server/test/*.test.js\n"
                "  docker-frontend:   # Nginx multi-etapa prebuilt -> ghcr.io\n"
                "  docker-server:     # Node 22 slim + Express + SQLite -> ghcr.io\n"
                "  deploy-pages:      # Despliegue oficial a GitHub Pages (solo push en main)"
            ),
            "source": "Definición declarativa verificada en .github/workflows/ci.yml.",
        },
        {"type": "h2", "text": "4.7 Validación visual funcional del sistema en entorno publicado"},
        {
            "type": "p",
            "text": "Como parte de la evidencia ejecutable exigida por el cierre microestructural, se inspeccionaron en navegador Chromium real las pantallas operativas conectadas al entorno publicado (`https://jefazo-isc.github.io/GymSeminario/` y API en Render). Las Figuras 5 a 10 documentan los seis módulos medulares verificados en la jornada del 16 de noviembre de 2026 correspondiente al cierre del Sprint 7, previo a los ajustes finales del Sprint 8 que sustituyeron la pasarela demostrativa inicial por Stripe, elevaron el esquema SQLite a 3FN y añadieron los tres especialistas por zona corporal.",
        },
        {
            "type": "figure",
            "path": "06_entrega_final/figuras/01_autenticacion_login.png",
            "caption": "Pantalla de autenticación multicanal (/auth/sign-in) con acceso por Google, teléfono y correo electrónico.",
            "source": "Captura en navegador Chromium contra el despliegue publicado en GitHub Pages (16/11/2026, Sprint 7).",
            "width_cm": 13.8,
        },
        {
            "type": "figure",
            "path": "06_entrega_final/figuras/02_membresias_planes.png",
            "caption": "Módulo de membresías (/membresias) con cálculo de vigencia restante en entorno conectado a servidor.",
            "source": "Captura en Chromium (16/11/2026, Sprint 7, previa a la actualización tarifaria $399–$1,200 MXN y checkout Stripe del Sprint 8).",
            "width_cm": 13.8,
        },
        {
            "type": "figure",
            "path": "06_entrega_final/figuras/03_inventario_productos.png",
            "caption": "Catálogo de cuarenta suplementos y accesorios (/productos) con gestión interactiva de carrito.",
            "source": "Captura en Chromium (16/11/2026, Sprint 7, previa a la migración definitiva de la pasarela hacia Stripe en el Sprint 8).",
            "width_cm": 13.8,
        },
        {
            "type": "figure",
            "path": "06_entrega_final/figuras/04_reservas_codigo_qr.png",
            "caption": "Confirmación de reserva de clase y emisión del código QR de acceso (/f2).",
            "source": "Captura en navegador Chromium sobre entorno productivo (16/11/2026, Sprint 7).",
            "width_cm": 13.8,
        },
        {
            "type": "figure",
            "path": "06_entrega_final/figuras/05_asistente_coach_ia.png",
            "caption": "Interfaz del asistente Coach Virtual (/coach-ia) mostrando la familia inicial de cinco perfiles con respuesta en vivo.",
            "source": "Captura en Chromium (16/11/2026, Sprint 7, previa a la incorporación de los tres especialistas por zona con telemetría JSON en el Sprint 8).",
            "width_cm": 13.8,
        },
        {
            "type": "figure",
            "path": "06_entrega_final/figuras/06_analitica_sqlite.png",
            "caption": "Tablero analítico administrativo (/graficos) alimentado en tiempo real por la API REST sobre SQLite.",
            "source": "Captura en Chromium consumiendo /api/sessions/stats desde Render (16/11/2026, Sprint 7).",
            "width_cm": 13.8,
        },

        # CAPITULO V
        {"type": "h1", "text": "Capítulo V. Resultados, Validación y Discusión", "page_break": True},
        {"type": "h2", "text": "5.1 Evidencia cuantitativa de pruebas automatizadas y auditorías"},
        {
            "type": "p",
            "text": "Al término de las modificaciones finales del repositorio, todas las compuertas estáticas, baterías unitarias, pruebas de integración y suites de servidor fueron ejecutadas de forma reproducible. La compilación de producción (`ng build`) concluyó en aproximadamente `11.8` segundos entregando un paquete inicial de `730.68 kB` (`192.56 kB` estimados bajo compresión de transferencia), mientras que la verificación estricta de tipos (`npm run typecheck`) finalizó sin errores en los archivos de aplicación y pruebas.",
        },
        {
            "type": "p",
            "text": "La Tabla 9 concentra las mediciones exactas obtenidas en las herramientas de aseguramiento de calidad, seguridad y paridad.",
        },
        {
            "type": "table",
            "title": "Resultados verificados de compilación, pruebas automatizadas, arquitectura y seguridad al cierre",
            "headers": ["Compuerta / Suite evaluada", "Herramienta o comando", "Resultado observado", "Cobertura y alcance técnico comprobado"],
            "rows": [
                ["Pruebas unitarias Frontend", "Karma + Jasmine (ChromeHeadless)", "210 / 210 exitosas (100 %)", "Servicios de membresía, QR, actividad, coach, tema y guardias de ruta."],
                ["Pruebas de integración HTTP", "HttpClientTesting", "52 / 52 exitosas (100 %)", "Contratos HTTP entre repositorios de cliente y endpoints del servidor."],
                ["Pruebas Backend y BD 3FN", "node --test server/test/*.test.js", "7 / 7 suites aprobadas (3.16 s)", "JWT/RBAC, Stripe y cupones, QR un solo uso, aislamiento recepción, TTS, coaches JSON y rechazo físico de llaves foráneas."],
                ["Auditoría arquitectónica", "npm run check:architecture", "Aprobado (exit 0)", "27 páginas verificadas con fronteras de datos, cero any explícitos y rutas lazy comprobadas."],
                ["Contraste y tema pre-paint", "npm run check:design", "Aprobado (exit 0)", "25 combinaciones claro (14.68:1 texto) y 25 oscuro (15.40:1); 7 escenarios pre-paint verificados."],
                ["Prevención de secretos", "check-secrets.cjs + TruffleHog", "0 fugas detectadas", "598 archivos rastreados auditados sin credenciales expuestas en árbol ni historial."],
                ["Paridad de servidores", "diff -rq server back", "0 discrepancias", "Sincronización exacta de código y esquemas entre entorno local/CI y despliegue Render."],
                ["Integración Continua remota", "GitHub Actions (ci.yml + apk)", "8 / 8 trabajos en verde", "Compilación, ESLint v9 a 0 advertencias, pruebas, Docker GHCR, GitHub Pages y APK Android."],
            ],
            "source": "Ejecución directa sobre el repositorio final del proyecto y registro de GitHub Actions.",
            "widths": [3.5, 3.6, 3.3, 5.19],
        },
        {"type": "h2", "text": "5.2 Análisis del proceso de entrega bajo Scrum y métricas DORA"},
        {
            "type": "p",
            "text": "El examen del historial de configuración confirma ciento cincuenta y dos *commits* acumulados entre el 24 de agosto y el 24 de noviembre de 2026 (`152` revisiones en rama integrada), acompañados de la evolución gradual desde entregas iniciales de estructura hasta corridas automatizadas completas en GitHub Actions. Desde el enfoque DORA (Forsgren et al., 2018; Harvey, 2026), los indicadores del proceso reflejan el comportamiento descrito en la Tabla 10.",
        },
        {
            "type": "table",
            "title": "Evaluación descriptiva de indicadores DORA y de gestión ágil al cierre del proyecto",
            "headers": ["Indicador evaluado", "Medición o estado observado", "Interpretación técnica en el caso de estudio"],
            "rows": [
                ["Frecuencia de despliegue", "Integración continua y publicación automática en cada push validado a main.", "Eliminó pasos manuales de copiado FTP o compilación artesanal en cada entrega de sprint."],
                ["Tiempo de entrega (lead time)", "Validación íntegra en CI (~6–7 min por corrida) y build Angular local en ~11.8 s.", "Redujo drásticamente la espera entre el commit y la disponibilidad en GitHub Pages y GHCR."],
                ["Tasa de fallos por cambio", "0 regresiones liberadas cuando el bloqueo de CI permanece activo en verde.", "Las suites de 210+52+7 pruebas interceptaron inconsistencias de rutas y FKs antes de desplegar."],
                ["Recuperación ante fallos (MTTR)", "Reversión directa mediante digests SHA256 en GHCR y copia espejo back/.", "Mantiene trazabilidad exacta del artefacto previo saludable para restauración controlada."],
                ["Gobernanza Scrum (DoD)", "8 sprints completados con trazabilidad de backlog y revisión continua.", "Aseguró convergencia de funcionalidades incluso tras la transición de seis a tres integrantes."],
            ],
            "source": "Elaboración propia basada en historial Git (152 commits), registros CI/CD y métricas de Harvey (2026).",
            "widths": [3.6, 5.2, 6.79],
        },
        {"type": "h2", "text": "5.3 Discusión frente a preguntas de investigación e hipótesis"},
        {
            "type": "p",
            "text": "En relación con la primera pregunta específica y la hipótesis H1, la correspondencia directa entre cada historia de usuario y las compuertas de `.github/workflows/ci.yml` demostró ser operativa dentro de un entorno universitario: la automatización eliminó la intervención repetitiva de empaquetado, copiado y revisión de archivos estáticos, acortando cada ciclo de verificación a pocos minutos de ejecución desatendida en corredores Linux.",
        },
        {
            "type": "p",
            "text": "Respecto a la segunda interrogante e hipótesis H2, la introducción escalonada de pruebas backend con `node --test`, verificación arquitectónica y suites Karma impidió la acumulación silenciosa de fallos críticos observada en los proyectos sin CI. Un ejemplo concreto surgió al introducir la normalización 3FN y el aislamiento de recepción: las pruebas automatizadas comprobaron de manera inmediata el rechazo físico de llaves foráneas inválidas (`FOREIGN KEY constraint failed`) y la imposibilidad de evadir guardias RBAC o cupones Stripe desde el cliente.",
        },
        {
            "type": "p",
            "text": "En cuanto a la tercera pregunta e hipótesis H3 sobre reducción de al menos 40 % en carga administrativa (R ≥ 40 %), la discusión exige rigor crítico. Aunque las funcionalidades de cobro autónomo con Stripe, consulta de vigencia en tiempo real, escaneo QR de un solo uso y bitácora del socio automatizan precisamente las tareas de mayor fricción identificadas en el diagnóstico, el cronometraje formal comparativo t_{0} frente a t_{1} a lo largo de múltiples jornadas reales con personal de mostrador quedó acotado al protocolo piloto de validación y no constituye todavía una muestra estadística longitudinal. En consecuencia, H1 y H2 cuentan con respaldo técnico descriptivo en repositorio y nube, mientras que H3 queda preparada instrumentalmente mediante el sistema terminado para su medición continua en sitio.",
        },
        {"type": "h2", "text": "5.4 Amenazas a la validez y limitaciones del sistema"},
        {
            "type": "p",
            "text": "Una evaluación honesta del alcance logrado exige explicitar cuatro límites observados:",
        },
        {
            "type": "list",
            "ordered": True,
            "items": [
                "Aislamiento metodológico: al operar Scrum y DevOps acoplados durante todo el semestre, no es metodológicamente válido atribuir causalmente qué proporción exacta de la estabilidad provino de las ceremonias ágiles y cuál del pipeline CI/CD.",
                "Arranque en frío en infraestructura gratuita (*cold-start*): al alojar el servicio REST en la capa gratuita de Render, el primer acceso tras un periodo de inactividad experimenta latencia adicional mientras inicia el contenedor Node.js.",
                "Recursos requeridos para clonación vocal en tiempo real: la síntesis neural local con Chatterbox demanda cómputo especializado en el servidor anfitrión; en ausencia de dicho servicio activo en nube pública, la plataforma conmuta de forma transparente hacia Gemini TTS o síntesis del navegador, en tanto los tres especialistas por zona corporal operan sin voz por diseño.",
                "Generalización de caso único: las métricas de proceso y arquitectura corresponden a un solo gimnasio y equipo académico; escalar el producto a cadenas con alta concurrencia simultánea de escritura requerirá migrar la base SQLite hacia un gestor cliente-servidor administrado.",
            ],
        },

        # CAPITULO VI
        {"type": "h1", "text": "Capítulo VI. Conclusiones y Trabajos Futuros", "page_break": True},
        {"type": "h2", "text": "6.1 Conclusiones generales y cumplimiento de objetivos"},
        {
            "type": "p",
            "text": "El desarrollo de espacioGYM (GROM 21) confirma que es técnicamente factible construir, asegurar y operar continuamente una plataforma integral de gestión deportiva —que abarca Web PWA, servidor REST, base relacional normalizada y aplicación Android— mediante la integración práctica de Scrum y DevOps dentro de un equipo académico reducido, sin depender de licencias SaaS comerciales costosas.",
        },
        {
            "type": "p",
            "text": "Los objetivos específicos de producto se cumplieron en su totalidad al entregar autenticación multicanal protegida por cinco guardias RBAC, catálogo comercial de cuarenta productos y cuatro planes de membresía procesados con Stripe `PaymentIntents`, validación de acceso QR de un solo uso escaneable en mostrador, persistencia SQLite WAL en tercera forma normal con diecinueve tablas y llaves foráneas activas, además de un módulo dual de Coach IA que combina voces sintetizadas con tres especialistas por zona corporal alimentados mediante telemetría JSON real del socio.",
        },
        {
            "type": "p",
            "text": "En el plano del proceso, la adopción de una Definición de Terminado ampliada con verificación de arquitectura, accesibilidad WCAG, análisis estático ESLint v9 y tres niveles automatizados de pruebas permitió completar los ocho *sprints* preservando paridad total entre el entorno local, los contenedores GHCR y el despliegue público.",
        },
        {"type": "h2", "text": "6.2 Aportaciones metodológicas y técnicas"},
        {
            "type": "p",
            "text": "Como aportación metodológica, la tesina deja documentada una ruta reproducible de evolución transparente para seminarios universitarios de ingeniería de software, mostrando cómo refinar decisiones iniciales de diseño —como la migración de un gestor separado hacia SQLite 3FN o la incorporación tardía de pasarela Stripe y empaquetado móvil Capacitor— sin fracturar las pruebas continuas ni comprometer la seguridad. En el ámbito técnico, queda disponible un repositorio completo auditado sin fugas de secretos y acompañado de su propio flujo de integración continua para Web y Android.",
        },
        {"type": "h2", "text": "6.3 Trabajos futuros"},
        {
            "type": "p",
            "text": "A partir de las limitaciones documentadas en el capítulo previo, la Tabla 11 proyecta las líneas concretas de evolución para ciclos posteriores.",
        },
        {
            "type": "table",
            "title": "Líneas de trabajo futuro y condiciones técnicas para su ejecución",
            "headers": ["Línea de evolución", "Propuesta técnica concreta", "Condición habilitante"],
            "rows": [
                ["Estudio longitudinal operativo", "Ejecutar cronometraje extendido t_{0} vs t_{1} durante al menos ocho semanas reales en varias franjas horarias.", "Operación cotidiana autorizada con registro continuo en bitácora del Anexo A."],
                ["Escalamiento multisede y BD", "Migrar el esquema SQLite 3FN hacia PostgreSQL administrado con réplicas de lectura y caché compartida.", "Demanda concurrente multi-sucursal que exceda la escritura secuencial WAL de un solo nodo."],
                ["Infraestructura como código", "Declarar servidores, certificados y respaldos cifrados automáticos mediante Terraform o Ansible.", "Presupuesto mensual asignado a nube dedicada sin periodos de reposo cold-start."],
                ["Nodo GPU para clonación vocal", "Alojar Chatterbox TTS en instancia dedicada con monitoreo de latencia y cuotas por consulta.", "Disponibilidad de aceleración gráfica y medición de costo por minuto de audio generado."],
                ["Control físico integrado", "Enlazar lectores RFID o torniquetes electromecánicos consumiendo directamente /api/qr/validate.", "Adquisición de hardware físico en puerta manteniendo la lógica atómica de used_at."],
            ],
            "source": "Elaboración propia a partir de la evaluación de cierre del sistema espacioGYM.",
            "widths": [4.0, 6.2, 5.39],
        },
    ]

    referencias = [
        "ABC Glofox. (s. f.). *Gym management software*. https://www.glofox.com/business-types/gym-management-software/",
        "Arani, A. K., Le, T. H. M., Zahedi, M., y Babar, M. A. (2024). *Systematic literature review on application of learning-based approaches in continuous integration* [Versión de autores]. arXiv. https://doi.org/10.48550/arXiv.2406.19765",
        "Argakoesoemah, M. D., y Candra, M. Z. C. (2024). Development of cascading circuit breaker system using event-driven approach in microservices. En *International Conference on Data and Software Engineering (ICoDSE)*. IEEE. https://doi.org/10.1109/ICoDSE63307.2024.10829897",
        "Azañedo, D., y Dávila, A. (2025). Risk management in software development using Scrum: A systematic literature review. En *13th International Conference in Software Engineering Research and Innovation (CONISOFT)*. IEEE. https://doi.org/10.1109/conisoft66928.2025.00012",
        "Bautista Ramos, R. C., y Yoo, S. G. (2025). Cybersecurity in DevOps environments: A systematic literature review. *IEEE Access*, 13, 191959–191979. https://doi.org/10.1109/ACCESS.2025.3582892",
        "Beck, K., et al. (2001). *Manifiesto por el Desarrollo Ágil de Software*. https://agilemanifesto.org/iso/es/manifesto.html",
        "Ccallo, M., y Quispe-Quispe, A. (2024). *Adoption and adaptation of CI/CD practices in very small software development entities: A systematic literature review* [Prepublicación]. arXiv. https://doi.org/10.48550/arXiv.2410.00623",
        "Docker. (s. f.). *Docker Compose*. Docker Docs. https://docs.docker.com/compose/",
        "El Aouni, F., Moumane, K., Idri, A., Najib, M., y Jan, S. U. (2025). A systematic literature review on Agile, Cloud, and DevOps integration: Challenges, benefits. *Information and Software Technology*, 177, 107569. https://doi.org/10.1016/j.infsof.2024.107569",
        "Elías, A. (2026). *Nivel Meso (3) y Nivel Micro (4)* [Material didáctico]. Departamento de Sistemas de Información, Universidad Autónoma de Aguascalientes.",
        "Faustino, J., Adriano, D., Amaro, R., Pereira, R., y Mira da Silva, M. (2022). DevOps benefits: A systematic literature review. *Software: Practice and Experience*, 52(9), 1905–1926. https://doi.org/10.1002/spe.3096",
        "Fernandes, M., Ferino, S., Fernandes, A., Kulesza, U., Aranha, E., y Treude, C. (2022). DevOps education: An interview study of challenges and recommendations. En *Proceedings of the ACM/IEEE 44th International Conference on Software Engineering: Software Engineering Education and Training (ICSE-SEET)*. https://doi.org/10.1145/3510456.3514152",
        "Forsgren, N., Humble, J., y Kim, G. (2018). *Accelerate: The science of lean software and DevOps: Building and scaling high performing technology organizations*. IT Revolution Press.",
        "Fowler, M. (2024, 18 de enero). *Continuous integration*. martinfowler.com. https://martinfowler.com/articles/continuousIntegration.html",
        "GitHub. (s. f.). *Understanding GitHub Actions*. GitHub Docs. https://docs.github.com/en/actions/get-started/understand-github-actions",
        "Harvey, N. (2026, 5 de enero). *DORA's software delivery performance metrics*. DevOps Research and Assessment (DORA). https://dora.dev/guides/dora-metrics/",
        "Mindbody. (s. f.). *Business pricing*. https://www.mindbodyonline.com/business/pricing",
        "OpenID Foundation. (s. f.). *How OpenID Connect works*. https://openid.net/developers/how-connect-works/",
        "Pastrana, M., Ordoñez, H., Cobos-Lozada, C. A., y Muñoz, M. (2025). Best practices evidenced for software development based on DevOps and Scrum: A literature review. *Applied Sciences*, 15(10), 5421. https://doi.org/10.3390/app15105421",
        "Rajapakse, R. N., Zahedi, M., Babar, M. A., y Shen, H. (2022). Challenges and solutions when adopting DevSecOps: A systematic review. *Information and Software Technology*, 141, 106700. https://doi.org/10.1016/j.infsof.2021.106700",
        "Rostami Mazrae, P., Decan, A., Mens, T., y Wessel, M. (2026). An empirical study of the evolution of GitHub Actions workflows. *Journal of Systems and Software*, 112824. https://doi.org/10.1016/j.jss.2026.112824",
        "Schwaber, K., y Sutherland, J. (2020). *The Scrum Guide: The definitive guide to Scrum: The rules of the game*. Scrum.org. https://scrumguides.org/scrum-guide.html",
        "Sinan, M., Shahin, M., y Gondal, I. (2025). Integrating security controls in DevSecOps: Challenges, solutions, and future research directions. *Journal of Software: Evolution and Process*, 37, e70029. https://doi.org/10.1002/smr.70029",
        "Soares, E., Sizílio, G., Santos, J., Alencar da Costa, D., y Kulesza, U. (2022). The effects of continuous integration on software development: A systematic literature review. *Empirical Software Engineering*, 27, artículo 78. https://doi.org/10.1007/s10664-021-10114-1",
        "Tavares, B. G., Keil, M., Sanches da Silva, C. E., y de Souza, A. D. (2021). A risk management tool for agile software development. *Journal of Computer Information Systems*. https://doi.org/10.1080/08874417.2020.1839813",
    ]

    anexos: list[dict[str, Any]] = [
        {"type": "h1", "text": "Anexo A. Instrumentos de Registro para Validación en Sitio", "page_break": False},
        {
            "type": "p",
            "text": "Con el propósito de estandarizar la recolección de tiempos operativos, incidencias y evidencias durante la extensión piloto en gimnasio, la Tabla 12 define los instrumentos mínimos de captura manteniendo anonimato de participantes.",
        },
        {
            "type": "table",
            "title": "Instrumentos de campo y campos mínimos de control",
            "headers": ["Instrumento", "Campos mínimos a documentar"],
            "rows": [
                ["Acta de apertura piloto", "Establecimiento, responsable operativo, roles participantes, fechas de observación y alcance."],
                ["Diagnóstico de tiempos t_{0} y t_{1}", "Identificador de tarea administrativa, operador seudonimizado, duración activa, tiempos de espera y errores."],
                ["Bitácora de sprint y DoD", "Objetivo comprometido, puntos concluidos, impedimentos resueltos y URL de corrida CI."],
                ["Bitácora de liberación e incidentes", "Identificador de commit, digest de imagen GHCR, entorno, hora de inicio/fin y causa raíz de incidente."],
            ],
            "source": "Elaboración propia para estandarización del protocolo piloto de espacioGYM.",
            "widths": [4.5, 11.09],
        },
        {"type": "h1", "text": "Anexo B. Criterios de Aceptación de Historias Críticas", "page_break": True},
        {
            "type": "p",
            "text": "Se detallan las condiciones verificables que rigieron el cierre de las historias centrales del sistema:",
        },
        {
            "type": "list",
            "items": [
                "HU-06 y HU-08 (Autenticación y control RBAC): la emisión de JWT firma fecha de expiración; los intentos fallidos devuelven rechazo genérico sin exponer existencia de correo y los guardias impiden el ingreso de recepción a módulos de ejercicio o analítica.",
                "HU-15 (Membresías y cobros Stripe): la vigencia calcula días restantes frente a la fecha actual del servidor y registra cada transacción completada con folio e historial auditable tras validar cupones en servidor.",
                "HU-21 (Asistente Coach IA): aplica cuotas diarias por usuario y límite de veinte peticiones por minuto; ante indisponibilidad del nodo local vocal conmuta automáticamente hacia Gemini TTS y entrega tablas Markdown en los tres perfiles especializados por zona.",
                "HU-25 (Validación única de QR en recepción): cada código generado exige membresía vigente en el momento de lectura y consume atómicamente su columna `used_at`, rechazando cualquier reintento simultáneo o posterior.",
            ],
        },
        {"type": "h1", "text": "Anexo C. Guía Mínima de Operación, Respaldo y Recuperación", "page_break": True},
        {
            "type": "p",
            "text": "Para garantizar continuidad en despliegues sobre Render y GitHub Pages se observa la secuencia operativa siguiente:",
        },
        {
            "type": "list",
            "ordered": True,
            "items": [
                "Previa a liberación: confirmar paso íntegro de los ocho trabajos en `.github/workflows/ci.yml`, paridad `diff -rq server back` sin diferencias y respaldo íntegro del archivo SQLite en modo WAL.",
                "Durante despliegue: promover el mismo *digest* validado hacia GHCR y verificar respuesta positiva del endpoint de salud `/api/health` y estado `/api/ai/status`.",
                "Procedimiento de reversión: ante falla crítica posterior al despliegue, restaurar la imagen etiquetada previa en GHCR y validar integridad referencial ejecutando `PRAGMA integrity_check` y `PRAGMA foreign_key_check` sobre una copia aislada antes de reabrir tráfico.",
            ],
        },
        {"type": "h1", "text": "Anexo D. Correspondencia Estructural de la Tesina", "page_break": True},
        {
            "type": "p",
            "text": "La Tabla 13 verifica la correspondencia integral entre los niveles solicitados y los capítulos desarrollados en el presente documento.",
        },
        {
            "type": "table",
            "title": "Mapeo de cumplimiento frente a los niveles macro, meso y micro requeridos",
            "headers": ["Componente evaluado", "Ubicación dentro de la tesina"],
            "rows": [
                ["Nivel Macro: contexto, problemática, hipótesis, objetivos, marco teórico y estado del arte.", "Capítulos I y II (secciones 1.1 a 2.4)."],
                ["Nivel Meso: articulación Scrum + DevOps, backlog MoSCoW, ocho sprints, DoD, riesgos y RNF.", "Capítulo III (secciones 3.1 a 3.5)."],
                ["Nivel Micro: módulos Angular, Capacitor Android, Express/Stripe/QR, SQLite 3FN, Coach IA y CI/CD.", "Capítulo IV (secciones 4.1 a 4.7)."],
                ["Validación y cierre: pruebas unitarias/integración/servidor, métricas DORA, validez y futuro.", "Capítulos V y VI, Referencias y Anexos A–C."],
            ],
            "source": "Elaboración propia conforme a la estructura metodológica de Seminario de Sistemas Computacionales II.",
            "widths": [8.5, 7.09],
        },
    ]

    return {
        "cuerpo_parte2": cuerpo,
        "referencias": referencias,
        "anexos": anexos,
    }
