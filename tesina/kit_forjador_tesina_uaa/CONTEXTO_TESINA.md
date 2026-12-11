# Contexto Completo de la Tesina — espacioGYM (GROM 21)

**Título del proyecto:** Plataforma web progresiva con inteligencia artificial para la gestión de un gimnasio mediante Scrum y DevOps (**espacioGYM · GROM 21**)  
**Institución:** Universidad Autónoma de Aguascalientes (UAA) — Centro de Ciencias Básicas · Departamento de Sistemas de Información · Ingeniería en Sistemas Computacionales  
**Tutor:** Arturo Elías Ramírez  
**Repositorios y entornos activos:**  
- **Código fuente (GitHub):** `jefazo-isc/GymSeminario`  
- **Cliente Web / PWA en producción (GitHub Pages):** `https://jefazo-isc.github.io/GymSeminario/`  
- **API Backend en la nube (Render):** `https://gymseminario.onrender.com`  
- **Paquete móvil Android (Capacitor 7):** `mx.uaa.espaciogym.grom21` (`GROM 21 espacioGYM`)

---

## 1. Historia del Equipo y Evolución del Proyecto

El proyecto nació en **Seminario de Sistemas Computacionales I** (Semestre 8° Grupo B) con un equipo original de **seis integrantes** (*Jose Alberto Vazquez Guerrero*, *Luis Antonio García Gómez*, *Yahir Guevara Cardona*, *Martin Alfonso Romo Martínez*, *Ricardo Padilla Hernández* y *Jesus Eduardo Tapia Avalos*) enfocado en los **Niveles 1 y 2** (definición académica, planteamiento, marco teórico y propuesta metodológica inicial).

Posteriormente, hacia el cierre en **Seminario de Sistemas Computacionales II** (Semestre 9° Grupo B), la continuidad técnica y documental se concentró en **tres integrantes**: **Yahir Guevara Cardona (ID 349804)**, **Ricardo Padilla Hernández (ID 352300)** y **Jesús Eduardo Tapia Avalos (ID 243746)**. Durante este tránsito se desarrollaron e integraron el **Nivel 3 (Meso)**, el **Nivel 4 (Micro)** y la consolidación productiva de diciembre de 2026:

1. **MVP inicial (Entrega 1):** sitio informativo público del gimnasio (horarios, ubicación en mapa, redes sociales), registro/inicio de sesión básico y visualización estática de planes de membresía.
2. **Segunda Entrega (Niveles 3 y 4 — noviembre 2026):** reservas y asistencias (`/f2`, `/f3`, `/actividad`), tablero analítico administrativo (`/graficos`), Coach IA inicial, autenticación multicanal (Google OAuth + teléfono), pipeline CI/CD en GitHub Actions, backend Express en Render y persistencia inicial en SQLite WAL (`7` tablas).
3. **Versión Final Integrada (cierre diciembre 2026):** normalización completa de SQLite a Tercera Forma Normal (**3FN**, `19` tablas en catálogo, `4` llaves foráneas activas con `PRAGMA foreign_keys = ON`, `5` índices y vista normalizada `v_membership_catalog`), pasarela de pagos con **Stripe `PaymentIntents`** y tienda de `40` productos, control de acceso QR efímero de un solo uso (`used_at`) con aislamiento estricto de roles (`reception` separado de módulos administrativos/entrenamiento), aplicación Android empaquetada con **Capacitor 7**, y **doble modalidad de Coach IA** (coaches con clonación de voz y **3 coaches especializados por zona corporal** alimentados con telemetría JSON real del socio).

---

## 2. Planteamiento Académico: Problema, Preguntas, Hipótesis, Objetivos y Alcances

### 2.1 Doble Problemática del Estudio
La tesina aborda simultáneamente dos frentes interdependientes:

1. **Problema operativo (gestión del gimnasio):**
   La administración tradicional basada en registros dispersos (libretas, hojas de cálculo aisladas o atención verbal en recepción) genera capturas repetidas, dificultad para consultar en tiempo real la vigencia de membresías, ausencia de trazabilidad antifraude en el control de acceso, falta de historial biométrico y de cargas levantadas por cada socio, y carencia de orientación de entrenamiento personalizada cuando no hay instructor disponible en piso.
2. **Problema de ingeniería de software (construcción y entrega):**
   El desarrollo colaborativo en un equipo académico suele enfrentar riesgos de planeación rígida con poca visibilidad de avance, integración tardía del código de varios integrantes con acumulación de conflictos, pruebas y despliegues manuales propensos al fallo *"en mi máquina sí funciona"*, detección tardía de errores y manejo inseguro de credenciales o secretos en el repositorio.

### 2.2 Preguntas de Investigación
- **Pregunta general:** *¿Cómo se articula Scrum con prácticas DevOps en el desarrollo de una plataforma web para un gimnasio y qué cambios observables presenta su proceso de entrega frente a un procedimiento manual equivalente?*
- **Preguntas específicas:**
  1. ¿Cómo se pueden mapear los eventos de Scrum con las etapas de un pipeline de integración y entrega continuas?
  2. ¿Qué mejora se obtiene en tiempo de despliegue y en tasa de fallos al automatizar el proceso frente al procedimiento manual de referencia?
  3. ¿La plataforma resultante cumple los requerimientos de rendimiento, disponibilidad y reducción de carga operativa planteados?

### 2.3 Hipótesis de Trabajo y Acotación Metodológica
- **H1:** Un pipeline CI/CD integrado a los sprints reduce el tiempo de despliegue respecto al despliegue manual de referencia.
- **H2:** La ejecución automática de pruebas en cada integración disminuye la tasa de fallos en los despliegues.
- **H3:** La plataforma alcanza una reducción de al menos **40 %** del tiempo de intervención del personal en las tareas administrativas seleccionadas (`R = 100 × (C₀ − C₁) / C₀`, donde `C₀` es la carga manual previa y `C₁` la carga asistida por el sistema sobre un volumen fijo de referencia).

> **Acotación importante:** H1 y H2 se interpretan de manera descriptiva/exploratoria sobre el caso de estudio; no se atribuye causalidad absoluta al marco completo ni se declara representatividad estadística para todos los gimnasios.

### 2.4 Objetivos
- **Objetivo general:** Desarrollar e implementar una plataforma web para la gestión de un gimnasio durante 16 semanas de trabajo, organizadas en ocho sprints, mediante Scrum y prácticas DevOps; evaluar su capacidad para reducir en al menos 40 % el tiempo de intervención del personal en tareas administrativas seleccionadas y describir el desempeño del proceso de entrega de software con indicadores verificables.
- **Objetivos específicos de producto:**
  1. Módulo de autenticación segura (registro, inicio de sesión, recuperación y control por roles).
  2. Catálogo interactivo de cursos, horarios, material audiovisual e inventario/tienda de productos.
  3. Panel administrativo y tablero analítico (gestión de usuarios, membresías en tiempo real, ventas/inventario y estadísticas de asistencia).
  4. Control de acceso físico mediante códigos QR firmados y bitácora en recepción.
  5. Módulo de asistencia con Inteligencia Artificial (generación de rutinas, seguimiento biométrico y coaches conversacionales) con cuotas y respaldo ante fallos.
  6. Batería continua de pruebas unitarias, de integración, backend y validación de flujos completos.
- **Objetivos específicos de proceso:**
  1. Aplicar Scrum en ocho sprints de dos semanas con eventos, artefactos y una *Definición de Terminado (DoD)* ampliada con criterios técnicos de calidad.
  2. Construir un pipeline CI/CD en GitHub Actions con análisis estático, pruebas automatizadas, auditoría de secretos/dependencias, empaquetado Docker y despliegue continuo.
  3. Mantener control de versiones con ramas breves, revisión de pares y mensajes convencionales (*Conventional Commits*).
  4. Medir el desempeño de entrega (métricas DORA) y las métricas ágiles del proyecto.

### 2.5 Justificación
- **Metodológica:** Scrum ordena la priorización, inspección del incremento y adaptación por sprint; DevOps convierte cada historia en código verificable automáticamente y artefactos reproducibles.
- **Académica:** documenta decisiones arquitectónicas, métricas de proceso reales y protocolos honestos de evaluación como caso práctico reproducible en un equipo universitario.
- **Operativa:** centraliza altas, membresías, pases QR, reservas, ventas y seguimiento físico del socio para eliminar duplicidad de capturas y consultas repetitivas en mostrador.

### 2.6 Alcance Inicial vs Evolución Real en Producción
Es clave distinguir lo delimitado al inicio (octubre de 2026) frente a lo que sí se terminó integrando hasta diciembre de 2026:

| Capacidad | Propuesta inicial (Niveles 1–2) | Estado real al cierre (diciembre 2026) | Razón técnica del cambio |
| :--- | :--- | :--- | :--- |
| **Pagos en línea** | Fuera de alcance inicial (registro manual) | **Integrado con Stripe `PaymentIntents`** y validación de cupones en servidor | Garantiza cobro y activación sin almacenar datos de tarjeta en el servidor propio |
| **Aplicación móvil** | Solo aplicación web responsiva | **PWA Angular 19.2 + APK Android empaquetada con Capacitor 7** | Permite instalación directa en teléfonos y tabletas Android (`API 23–35`) compartiendo la misma base de código |
| **Control de acceso físico** | Sin torniquetes propietarios; lector en cámara | **Mantenido:** QR efímero de un solo uso (`used_at`) validado en `/scanner` | Elimina costo de hardware RFID/molinetes propietarios manteniendo control antifraude (*anti-replay*) |
| **Motor de base de datos** | PostgreSQL propuesto inicialmente | **SQLite en modo WAL (`better-sqlite3`) normalizado en 3FN** (`19` tablas, `4` FKs) | Evita costos/dependencia de servidor SQL separado en despliegue gratuito manteniendo ACID, integridad referencial y vistas |
| **Entrenamiento de IA propio** | Consumo de APIs externas + modo alterno | **Mantenido:** orquestación por APIs con cuotas + **Chatterbox TTS** para voz clonada y **coaches por zona corporal con telemetría JSON** | Aprovecha modelos generativos modernos sin costos de entrenamiento desde cero |
| **Sede / Estudio de caso** | Un establecimiento piloto (sin generalización estadística) | **Mantenido:** plataforma productiva evaluada en repositorio, nube y pruebas piloto | Preserva rigor académico al no extrapolar conclusiones sin muestreo multisede |

---

## 3. Marco Teórico, Estado del Arte y Decisiones de Ingeniería

### 3.1 Fundamento Conceptual
- **Scrum (Schwaber y Sutherland, 2020; Manifiesto Ágil, Beck et al., 2001):** organización iterativa basada en Product Owner, Scrum Master y Developers; eventos (Sprint Planning, Daily, Sprint Review, Retrospective); y artefactos (Product Backlog, Sprint Backlog, Incremento).
- **DevOps y CI/CD (Fowler, 2024; Forsgren et al., 2018; Faustino et al., 2022; Soares et al., 2022):** integración continua sobre ramas cortas con compuertas obligatorias, entrega reproducible mediante contenedores OCI y evaluación con las **métricas DORA** (Harvey, 2026): *frecuencia de despliegue*, *tiempo de entrega de cambios (lead time)*, *tiempo de recuperación (MTTR)*, *tasa de fallos de cambios* y *tasa de retrabajo*.
- **DevSecOps (Rajapakse et al., 2022; Bautista Ramos y Yoo, 2025; Sinan et al., 2025):** desplazamiento temprano (*shift-left*) de seguridad mediante auditoría de dependencias (`npm audit`), detección automática de secretos (`TruffleHog` + script propio), cifrado en tránsito HTTPS, hashing `bcryptjs`, autorización por rol (`RBAC`) y limitación de tasa (*rate limiting*).

### 3.2 Referentes del Estado del Arte (Software Comercial)
Durante el levantamiento de estado del arte (octubre 2026) se comparó la propuesta frente a plataformas comerciales líderes:
- **Mindbody:** gestión integral de agenda, pagos, reportes y módulo comercial *AI Concierge*, desde **79 USD/mes** por ubicación más complementos.
- **ABC Glofox:** gestión de membresías, reservas, cobros y automatización comercial, desde **$99/mes** según plan regional.
- **Brecha cubierta por espacioGYM:** solución abierta, auditable y sin licenciamiento SaaS por sucursal que unifica operación administrativa, QR de un solo uso, biometría/bitácora de cargas y coaches especializados sobre datos reales del socio.

### 3.3 Decisiones Técnicas Clave ("Por qué X y no Y")
1. **Angular 19.2 *standalone* + repositorios con `InjectionToken` (`data-access/`):** desacopla la interfaz visual de `HttpClient` y del almacenamiento local, imponiendo cero usos explícitos de `any` y verificación automática mediante `scripts/check-architecture.cjs`.
2. **Backend dual sincronizado (`server/` y `back/`):** el servidor Express 5.2.1 corre autónomamente con `better-sqlite3 ^12.11.1` en modo `WAL` y `synchronous = NORMAL`; el espejo `back/` garantiza compatibilidad de despliegue directo en Render sin romper el flujo local/CI.
3. **Normalización 3FN tardía consolidada (noviembre 2026):** se extrajeron los beneficios JSON multivaluados de planes hacia `membership_plan_benefits` (`ON DELETE CASCADE ON UPDATE CASCADE`), se centralizaron los planes en `membership_plans`, se creó el catálogo `muscle_groups` ligado a especialidades del coach (`torso`, `pierna`, `core`), se añadió integridad referencial física (`PRAGMA foreign_keys = ON`) y la vista `v_membership_catalog`.
4. **Resiliencia en IA, Correo y QR:**
   - En **QR**, la emisión y firma ocurren con vigencia temporal y registro único (`used_at`) para evitar reutilización o capturas de pantalla compartidas.
   - En **IA**, existen límites de peticiones (`limiterIA` a `20` req/min) y cuotas diarias por usuario (`user_quotas`), además de una caché (`ia_cache`) y respaldo entre síntesis de voz local (Chatterbox TTS) y Gemini TTS.
   - Para la **orientación sin distracciones**, los **3 coaches personalizados (`torso`, `pierna`, `core`)** prescinden de audio de presentación y reciben un objeto JSON unificado (`buildUserJsonContext`) con datos reales del perfil, membresía, asistencias, mediciones y cargas levantadas, generando respuestas tabulares en **Markdown GFM**.

---

## 4. Metodología Híbrida Scrum + DevOps

### 4.1 Organización del Equipo y Acuerdos de Trabajo
- **Product Ownership y Backend (`Yahir Guevara Cardona`):** priorización MoSCoW, arquitectura de API REST, persistencia SQLite 3FN, pasarela Stripe, orquestación IA y despliegue en Render.
- **Scrum Master y CI/CD (`Ricardo Padilla Hernández`):** seguimiento del tablero, límites de trabajo en curso, mantenimiento de workflows en GitHub Actions, baterías de pruebas e imágenes en GHCR.
- **Frontend PWA y Seguridad (`Jesús Eduardo Tapia Avalos`):** arquitectura modular Angular, accesibilidad/contraste WCAG, Capacitor Android y controles DevSecOps.

**Acuerdos operativos:** ramas breves por historia, revisión obligatoria antes de integrar a `main`, mensajes bajo *Conventional Commits*, prohibición absoluta de guardar secretos en Git y tablero de flujo con compuertas automatizadas.

### 4.2 Cronograma Real de los Ocho Sprints (16 Semanas)

| Fase / Sprints | Objetivo del incremento | Módulos y entregables clave |
| :--- | :--- | :--- |
| **Sprints 1–2 (Base MVP)** | Diagnóstico, arquitectura, sitio público y acceso inicial | Landing informativa, mapa, horarios, autenticación básica, repositorio y CI base |
| **Sprints 3–4 (Núcleo Web)** | Catálogo de planes/cursos, reservas, asistencias y panel inicial | Planes de membresía, inventario inicial, reservas (`/f2`), asistencias (`/f3`) y servidor Express |
| **Sprint 5 (Rediseño UI y WCAG)** | Identidad visual, tokens de tema, accesibilidad y frontera de datos | Modo claro/oscuro contrastado, `InjectionToken` en `data-access/`, carga diferida (`lazy`) |
| **Sprint 6 (CI/CD y SQLite)** | Automatización total en GitHub Actions y persistencia unificada | Pipeline de pruebas/lint/Docker, JWT + Google OAuth, migración completa a SQLite WAL |
| **Sprint 7 (Resiliencia y PWA)** | Eliminación de fallos únicos en IA, correo y QR; soporte offline PWA | QR determinista/tokenizado, orquestador IA con cuotas, correo transaccional, Service Worker |
| **Sprint 8 (Cierre Integral)** | Consolidación comercial, móvil nativo, 3FN y coaches personalizados | Stripe `PaymentIntents`, APK Android Capacitor 7, SQLite 3FN (`19` tablas / `4` FKs), coaches `torso`/`pierna`/`core` |

### 4.3 Definición de Terminado (DoD) Ampliada y Matriz de Riesgos
Una historia únicamente se da por terminada cuando supera las compuertas automatizadas:
1. Compilación de tipos estricta (`npm run typecheck`) y build de producción sin errores.
2. Análisis estático con ESLint v9 (cero advertencias permitidas en CI) y `npm run check:architecture`.
3. Auditoría visual de contraste (`npm run check:design`).
4. Pruebas unitarias (`210`), de integración (`52`) y backend (`7` suites) en verde.
5. Cero secretos filtrados (`check-secrets.cjs` + TruffleHog) y revisión de dependencias (`npm audit`).

**Riesgos principales mitigados durante el proyecto:**
- *Desincronización frontend-backend o "en mi máquina funciona":* mitigado mediante Docker multi-etapa y pruebas automáticas en `ubuntu-24.04` con Node 22.
- *Abuso de API de IA o saturación de endpoints:* mitigado con `express-rate-limit` (`120` req/min general; `20` req/min IA), caché en SQLite (`ia_cache`) y cuotas diarias (`user_quotas`).
- *Acceso indebido entre roles (socio vs recepción vs admin):* mitigado con guardias de ruta dedicados (`noReceptionExerciseGuard`, `receptionOrAdminGuard`, `adminGuard`) y verificación JWT en servidor.
- *Fraude por reutilización de pases QR:* mitigado mediante tokens con expiración y marca atómica `used_at`.

---

## 5. Arquitectura Técnica, Base de Datos y Flujos de Operación

### 5.1 Módulos del Frontend (Angular 19.2 · `src/app/features/*`)
La aplicación organiza sus **27 páginas verificadas** en **13 módulos funcionales** protegidos por **5 guardias** (`authGuard`, `subscriptionGuard`, `receptionOrAdminGuard`, `adminGuard`, `noReceptionExerciseGuard`):
- **Acceso público/socio sin restricción:** `/home`, `/auth/*` (correo, Google OAuth, recuperación), `/membresias` (`Básico`, `Pro Fitness`, `Black Elite`, `Estudiante` + checkout Stripe), `/productos` (40 artículos con stock), `/videos`, `/micuenta` (ficha biométrica + IMC), `/estado-cuenta` (vigencia y folios).
- **Exclusivo de socios con membresía vigente (`subscriptionGuard`):** `/actividad` (bitácora de entrenamientos y volumen movido), `/coach-ia` (generador de rutinas semanales y chat especializado), `/f2` (agendar clases), `/f3` (generar pase QR dinámico).
- **Operación interna y gerencia:** `/scanner` (`receptionOrAdminGuard` — escaneo real de QR en recepción), `/editar1` y `/editar2` (`receptionOrAdminGuard`), `/graficos` (`adminGuard` — métricas de afluencia e ingresos con Chart.js). Además, `noReceptionExerciseGuard` impide que el rol `reception` entre a flujos comerciales o de entrenamiento personal.

### 5.2 Aplicación Móvil Híbrida Android (Capacitor 7)
- **Identificador:** `mx.uaa.espaciogym.grom21` (`GROM 21 espacioGYM`).
- **Runtime:** `@capacitor/core` y `@capacitor/android` **v7.6.10**, con plugins `App`, `SplashScreen`, `StatusBar` y `GoogleAuth`.
- **Rango de compatibilidad:** `minSdkVersion = 23` (Android 6.0) hasta `compileSdkVersion = 35` / `targetSdkVersion = 35` (Android 15).
- **Seguridad WebView:** `androidScheme: "https"` y contenido mixto deshabilitado.

### 5.3 Backend REST (Node.js + Express 5.2.1)
Organizado en **7 enrutadores** (`auth`, `membership`, `stripe`, `qr`, `profile`, `training`, `products`) y **7 servicios especializados** (`db`, `aiProvider`, `routineCoach`, `coachChat`, `coachVoice`, `email`, `quota`).

### 5.4 Esquema Normalizado SQLite WAL (3FN)
El motor `better-sqlite3` opera con `journal_mode = WAL`, `synchronous = NORMAL` y **`PRAGMA foreign_keys = ON`**. En `sqlite_master` existen **19 tablas** (`18` de negocio + `sqlite_sequence`), **4 llaves foráneas explícitas**, **5 índices** y **1 vista normalizada**:
- **Identidad:** `users`, `user_profiles`, `user_quotas`, `phone_otps`.
- **Membresías y cobros (normalizados):** `membership_plans`, `membership_plan_benefits` (`FOREIGN KEY (plan_id) REFERENCES membership_plans(id) ON DELETE CASCADE ON UPDATE CASCADE`), `memberships` (`plan_id` FK), `membership_history` (`plan_id` FK), `stripe_transactions`.
- **Operación y accesos:** `bookings`, `attendances`, `qr_tokens`, `asistencias_edge`.
- **Entrenamiento, biometría e IA:** `muscle_groups` (`zona_corporal` en `torso`/`pierna`/`core`/`general` + `coach_id`), `workout_logs` (`muscle_group_id` FK), `body_measurements`, `assigned_routines`, `ia_cache`.
- **Tienda:** `products` (40 productos precargados con stock).
- **Índices y vista:** `idx_memberships_user_email`, `idx_memberships_plan_id`, `idx_workout_logs_user_fecha`, `idx_attendances_email_fecha`, `idx_plan_benefits_plan_id`; y la vista `v_membership_catalog` que une `membership_plans` y `membership_plan_benefits`.

### 5.5 Flujos de Negocio Extremo a Extremo
1. **Suscripción y pago Stripe:** el socio elige plan/cupón → el backend calcula el monto real en pesos mexicanos, crea el `PaymentIntent` con Stripe y, al confirmarse, registra folio en `stripe_transactions` y activa/renueva en `memberships` + `membership_history`.
2. **Reserva y acceso con QR único:** el socio agenda o solicita pase (`/f2`, `/f3`) → `qr.routes.js` emite un token temporal con expiración → recepción lo lee con cámara en `/scanner` → el servidor valida vigencia de membresía y marca `used_at` atómicamente en `qr_tokens`, registrando la entrada en `attendances` y bloqueando cualquier segundo escaneo.
3. **Bitácora + Coach IA personalizado:** el socio registra mediciones (`/micuenta`) y cargas/series (`/actividad`) → al abrir `/coach-ia` y elegir un especialista por zona (`torso`, `pierna` o `core`), el backend ensambla sus datos reales de SQLite y cliente en `DATOS_REALES_USUARIO_JSON` (`buildUserJsonContext`), y el modelo responde exclusivamente con análisis personalizado y tablas en Markdown GFM (sin voz). Si el usuario selecciona alguno de los cinco coaches de personalidad (`patricio`, `temach`, `arnold`, `barbara`, `chavo`), se habilita además el audio introductorio y locución bajo demanda vía Chatterbox / Gemini TTS.

---

## 6. Resultados Verificados, Límites Honestos y Trabajo Futuro

### 6.1 Evidencia Cuantitativa y de Calidad Verificada al Cierre
- **Compilación productiva (`ng build`):** concluida en `~11.8 s`, tamaño inicial total de `730.68 kB` (`192.56 kB` comprimidos estimados).
- **Pruebas unitarias Frontend (Karma + Jasmine en ChromeHeadless):** **210 / 210 exitosas (`SUCCESS`)**.
- **Pruebas de integración Frontend (`HttpClientTesting`):** **52 / 52 exitosas (`SUCCESS`)**.
- **Pruebas Backend (`node --test`):** **7 / 7 suites aprobadas** en `server/` y espejo `back/` (incluyendo JWT/RBAC, Stripe y cupones, QR un solo uso, aislamiento de recepción, Coach TTS, coaches por zona con JSON y rechazo físico `FOREIGN KEY constraint failed` en SQLite).
- **Auditoría de arquitectura (`check:architecture`):** **27 páginas** conformes con fronteras de datos, cero `any` explícitos en fuentes productivas y verificación de rutas *lazy*.
- **Auditoría WCAG y contraste (`check:design`):** **25 combinaciones** verificadas en modo claro (`14.68:1` texto/superficie, `6.00:1` secundario, `7.18:1` botón) y **25** en modo oscuro (`15.40:1`, `7.80:1`, `8.39:1`), más **7 escenarios *pre-paint*** incluido almacenamiento bloqueado.
- **Seguridad y paridad:** escaneo `check-secrets.cjs` limpio sobre `598` archivos rastreados, `diff -rq server back` sin diferencias y rate limiting activo.
- **Pipeline CI/CD (`.github/workflows/ci.yml` + `android-apk.yml`):** **8 trabajos** en `.github/workflows/ci.yml` (`build-and-verify` con ESLint v9 a 0 advertencias, `unit-tests`, `integration-tests`, `security-audit` con `npm audit` + `TruffleHog`, `backend-tests`, `docker-frontend`, `docker-server` y `deploy-pages`), más flujo dedicado con Java 21 / Gradle para compilar el APK Android.

### 6.2 Amenazas a la Validez y Limitaciones Documentadas con Transparencia
Para sostener una defensa técnica sólida y honesta ante evaluadores, debe quedar claro qué límites persisten en la fase piloto:
1. **Medición de carga operativa en sitio (`t₀` vs `t₁`):** toda la verificación funcional, pruebas automatizadas, despliegues y métricas de código/BD se midieron directamente sobre el sistema terminado; sin embargo, el cronometraje extendido de tiempos manuales `t₀` frente a `t₁` dentro de múltiples jornadas reales del gimnasio es parte del protocolo piloto delimitado a una sede y muestra acotada, no a inferencia estadística general.
2. **Aislamiento metodológico Scrum vs DevOps:** no es posible aislar causalmente en este caso qué porcentaje exacto de reducción de errores se debe únicamente a Scrum y cuál a la automatización CI/CD; ambos operaron acoplados.
3. **Latencia de infraestructura gratuita (*cold-start*):** al desplegar la API en el nivel gratuito de Render, las peticiones tras inactividad presentan latencia inicial de encendido del contenedor.
4. **Síntesis de voz clonada bajo demanda:** la clonación local de voces con Chatterbox requiere aceleración/cómputo dedicado en el nodo anfitrión; en ausencia de ese nodo activo en producción web, el servicio conmuta limpiamente al respaldo Gemini TTS (mientras que los tres coaches por zona corporal operan sin audio por diseño).

### 6.3 Conclusiones y Líneas de Trabajo Futuro
El sistema demuestra que un equipo universitario reducido puede diseñar, normalizar, asegurar y desplegar continuamente una plataforma multiplataforma (Web PWA + API REST + Android APK) integrando Scrum y DevOps sin depender de licencias SaaS costosas. Como **trabajo futuro** natural se identifican:
- Aprovisionamiento de infraestructura como código (Terraform / Ansible) y migración a PostgreSQL administrado si el gimnasio escala a múltiples sucursales con alta escritura concurrente.
- Estudio longitudinal multicéntrico con cronometraje extendido de operación real y pronóstico estacional de afluencia una vez acumulado histórico anual suficiente.
- Integración física opcional con torniquetes/lectores RFID dedicados sobre la misma capa de `qr_tokens`.
- Despliegue del nodo Chatterbox TTS sobre GPU dedicada con monitoreo continuo de latencia y costos por consulta.

---

## 7. Acervo Bibliográfico Base del Proyecto (APA 7)

Referencias académicas y técnicas ya empleadas en la fundamentación de la tesina:

- ABC Glofox. (s. f.). *Gym management software*. https://www.glofox.com/business-types/gym-management-software/
- Arani, A. K., Le, T. H. M., Zahedi, M., y Babar, M. A. (2024). *Systematic literature review on application of learning-based approaches in continuous integration* [Versión de autores]. arXiv. https://doi.org/10.48550/arXiv.2406.19765
- Argakoesoemah, M. D., y Candra, M. Z. C. (2024). Development of cascading circuit breaker system using event-driven approach in microservices. En *International Conference on Data and Software Engineering (ICoDSE)*. IEEE. https://doi.org/10.1109/ICoDSE63307.2024.10829897
- Azañedo, D., y Dávila, A. (2025). Risk management in software development using Scrum: A systematic literature review. En *13th International Conference in Software Engineering Research and Innovation (CONISOFT)*. IEEE. https://doi.org/10.1109/conisoft66928.2025.00012
- Bautista Ramos, R. C., y Yoo, S. G. (2025). Cybersecurity in DevOps environments: A systematic literature review. *IEEE Access*, 13, 191959–191979. https://doi.org/10.1109/ACCESS.2025.3582892
- Beck, K., et al. (2001). *Manifiesto por el Desarrollo Ágil de Software*. https://agilemanifesto.org/iso/es/manifesto.html
- Ccallo, M., y Quispe-Quispe, A. (2024). *Adoption and adaptation of CI/CD practices in very small software development entities: A systematic literature review* [Prepublicación]. arXiv. https://doi.org/10.48550/arXiv.2410.00623
- Docker. (s. f.). *Docker Compose*. Docker Docs. https://docs.docker.com/compose/
- El Aouni, F., Moumane, K., Idri, A., Najib, M., y Jan, S. U. (2025). A systematic literature review on Agile, Cloud, and DevOps integration: Challenges, benefits. *Information and Software Technology*, 177, 107569. https://doi.org/10.1016/j.infsof.2024.107569
- Elías, A. (2026). *Nivel Meso (3) y Nivel Micro (4)* [Material didáctico]. Departamento de Sistemas de Información, Universidad Autónoma de Aguascalientes.
- Faustino, J., Adriano, D., Amaro, R., Pereira, R., y Mira da Silva, M. (2022). DevOps benefits: A systematic literature review. *Software: Practice and Experience*, 52(9), 1905–1926. https://doi.org/10.1002/spe.3096
- Fernandes, M., Ferino, S., Fernandes, A., Kulesza, U., Aranha, E., y Treude, C. (2022). DevOps education: An interview study of challenges and recommendations. En *Proceedings of the ACM/IEEE 44th International Conference on Software Engineering: Software Engineering Education and Training (ICSE-SEET)*. https://doi.org/10.1145/3510456.3514152
- Forsgren, N., Humble, J., y Kim, G. (2018). *Accelerate: The science of lean software and DevOps: Building and scaling high performing technology organizations*. IT Revolution Press.
- Fowler, M. (2024, 18 de enero). *Continuous integration*. martinfowler.com. https://martinfowler.com/articles/continuousIntegration.html
- GitHub. (s. f.). *Understanding GitHub Actions*. GitHub Docs. https://docs.github.com/en/actions/get-started/understand-github-actions
- Harvey, N. (2026, 5 de enero). *DORA's software delivery performance metrics*. DevOps Research and Assessment (DORA). https://dora.dev/guides/dora-metrics/
- Mindbody. (s. f.). *Business pricing*. https://www.mindbodyonline.com/business/pricing
- OpenID Foundation. (s. f.). *How OpenID Connect works*. https://openid.net/developers/how-connect-works/
- Pastrana, M., Ordoñez, H., Cobos-Lozada, C. A., y Muñoz, M. (2025). Best practices evidenced for software development based on DevOps and Scrum: A literature review. *Applied Sciences*, 15(10), 5421. https://doi.org/10.3390/app15105421
- Rajapakse, R. N., Zahedi, M., Babar, M. A., y Shen, H. (2022). Challenges and solutions when adopting DevSecOps: A systematic review. *Information and Software Technology*, 141, 106700. https://doi.org/10.1016/j.infsof.2021.106700
- Rostami Mazrae, P., Decan, A., Mens, T., y Wessel, M. (2026). An empirical study of the evolution of GitHub Actions workflows. *Journal of Systems and Software*, 112824. https://doi.org/10.1016/j.jss.2026.112824
- Schwaber, K., y Sutherland, J. (2020). *The Scrum Guide: The definitive guide to Scrum: The rules of the game*. Scrum.org. https://scrumguides.org/scrum-guide.html
- Sinan, M., Shahin, M., y Gondal, I. (2025). Integrating security controls in DevSecOps: Challenges, solutions, and future research directions. *Journal of Software: Evolution and Process*, 37, e70029. https://doi.org/10.1002/smr.70029
- Soares, E., Sizílio, G., Santos, J., Alencar da Costa, D., y Kulesza, U. (2022). The effects of continuous integration on software development: A systematic literature review. *Empirical Software Engineering*, 27, artículo 78. https://doi.org/10.1007/s10664-021-10114-1
- Tavares, B. G., Keil, M., Sanches da Silva, C. E., y de Souza, A. D. (2021). A risk management tool for agile software development. *Journal of Computer Information Systems*. https://doi.org/10.1080/08874417.2020.1839813
