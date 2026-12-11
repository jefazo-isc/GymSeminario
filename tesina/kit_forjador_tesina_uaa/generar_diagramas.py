#!/usr/bin/env python3
"""Generador portable de diagramas tecnicos con Times New Roman y optimizador de capturas."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


def find_font_pair() -> tuple[str, str]:
    """Localiza fuentes Times New Roman (o equivalente metrico) en Linux, Windows y macOS."""
    candidates = [
        (
            "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman.ttf",
            "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman_Bold.ttf",
        ),
        (
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        ),
        (
            "/usr/share/fonts/truetype/liberation2/LiberationSerif-Regular.ttf",
            "/usr/share/fonts/truetype/liberation2/LiberationSerif-Bold.ttf",
        ),
        ("C:/Windows/Fonts/times.ttf", "C:/Windows/Fonts/timesbd.ttf"),
        (
            "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
            "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf",
        ),
        (
            "/Library/Fonts/Times New Roman.ttf",
            "/Library/Fonts/Times New Roman Bold.ttf",
        ),
    ]
    for reg, bld in candidates:
        if Path(reg).exists() and Path(bld).exists():
            return reg, bld

    fc = shutil.which("fc-match")
    if fc:
        reg = subprocess.check_output([fc, "-f", "%{file}", "Times New Roman"], text=True).strip()
        bld = subprocess.check_output([fc, "-f", "%{file}", "Times New Roman:bold"], text=True).strip()
        if Path(reg).exists() and Path(bld).exists():
            return reg, bld

    raise FileNotFoundError(
        "No se encontro la fuente Times New Roman ni Liberation Serif. "
        "Instala ttf-mscorefonts-installer o fonts-liberation."
    )


FONT_REG, FONT_BOLD = find_font_pair()

NAVY = (27, 54, 93)
SLATE = (71, 85, 105)
DARK = (15, 23, 42)
BG_SOFT = (241, 245, 249)
BG_NAVY = (232, 238, 246)
BG_GREEN = (236, 253, 245)
BORDER_GREEN = (21, 128, 61)
BG_AMBER = (254, 249, 235)
BORDER_AMBER = (180, 83, 9)
WHITE = (255, 255, 255)


def fnt(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def draw_box(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    title: str,
    lines: list[str],
    fill=BG_SOFT,
    outline=NAVY,
    header_fill=NAVY,
    header_text=WHITE,
) -> None:
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=12, fill=fill, outline=outline, width=3)
    draw.rounded_rectangle((x1, y1, x2, y1 + 44), radius=12, fill=header_fill, outline=outline, width=2)
    draw.rectangle((x1, y1 + 28, x2, y1 + 44), fill=header_fill)
    draw.line([(x1, y1 + 44), (x2, y1 + 44)], fill=outline, width=2)
    draw.text((x1 + 14, y1 + 11), title, font=fnt(20, True), fill=header_text)
    cy = y1 + 58
    for ln in lines:
        draw.text((x1 + 14, cy), ln, font=fnt(18, False), fill=DARK)
        cy += 26


def draw_arrow(
    draw: ImageDraw.ImageDraw,
    p1: tuple[int, int],
    p2: tuple[int, int],
    label: str = "",
    color=NAVY,
) -> None:
    draw.line([p1, p2], fill=color, width=3)
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    length = max((dx * dx + dy * dy) ** 0.5, 1.0)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    tip = (x2, y2)
    left = (int(x2 - 14 * ux + 7 * px), int(y2 - 14 * uy + 7 * py))
    right = (int(x2 - 14 * ux - 7 * px), int(y2 - 14 * uy - 7 * py))
    draw.polygon([tip, left, right], fill=color)
    if label:
        font_lbl = fnt(15, True)
        bx1, by1, bx2, by2 = draw.textbbox((0, 0), label, font=font_lbl)
        tw, th = bx2 - bx1, by2 - by1
        mx, my = (x1 + x2) // 2, (y1 + y2) // 2
        pad_x, pad_y = 6, 4
        draw.rectangle(
            (mx - tw // 2 - pad_x, my - th // 2 - pad_y, mx + tw // 2 + pad_x, my + th // 2 + pad_y),
            fill=WHITE,
        )
        draw.text((mx - tw // 2, my - th // 2 - 2), label, font=font_lbl, fill=color)


def make_fig_01_arquitectura(out_path: Path) -> None:
    img = Image.new("RGB", (1600, 900), WHITE)
    d = ImageDraw.Draw(img)
    d.text((40, 26), "Arquitectura Desacoplada de Tres Capas — espacioGYM (GROM 21)", font=fnt(28, True), fill=NAVY)

    draw_box(
        d, (40, 95, 480, 740), "1. Capa de Presentación (Cliente)",
        [
            "• Web / PWA: Angular 19.2 (standalone)",
            "• 13 módulos funcionales en features/*",
            "• 27 páginas auditadas (0 any en prod.)",
            "• 5 guardias RBAC (authGuard, subscription,",
            "  receptionOrAdmin, admin, noReception)",
            "• Android APK: Capacitor 7.6.10",
            "  mx.uaa.espaciogym.grom21 (API 23–35)",
            "• Gráficos Chart.js + Lector QR Cámara",
            "• Contraste WCAG: 14.68:1 / 15.40:1",
            "• Despliegue: GitHub Pages + APK",
        ],
        fill=BG_NAVY,
    )

    draw_box(
        d, (590, 95, 1020, 740), "2. Capa Lógica REST (Express 5.2)",
        [
            "• Enrutadores modulares (server/routes/):",
            "  1) auth.routes  2) membership.routes",
            "  3) stripe.routes  4) qr.routes (uso único)",
            "  5) profile.routes  6) training.routes",
            "  7) products.routes (40 artículos)",
            "• Seguridad perimetral y JWT:",
            "  Rate limit: 120 req/min | 20 req/min IA",
            "  Hashing bcryptjs + RBAC en servidor",
            "• Servicios (server/services/):",
            "  aiProvider, routineCoach, coachChat",
            "  (JSON unificado), coachVoice, quota, email",
        ],
        fill=BG_SOFT,
    )

    draw_box(
        d, (1130, 95, 1560, 405), "3a. Persistencia Relacional (SQLite)",
        [
            "• better-sqlite3 ^12.11.1 (WAL + NORMAL)",
            "• PRAGMA foreign_keys = ON",
            "• 19 tablas (18 dominio + sqlite_seq)",
            "• 4 llaves foráneas (3FN) y 5 índices",
            "• Vista normalizada v_membership_catalog",
            "• Caché ia_cache y cuotas user_quotas",
        ],
        fill=BG_GREEN, outline=BORDER_GREEN, header_fill=BORDER_GREEN,
    )

    draw_box(
        d, (1130, 435, 1560, 740), "3b. Integraciones Externas y Voz IA",
        [
            "• Stripe PaymentIntents (cálculo server)",
            "• Google Identity / OAuth 2.0",
            "• Modelos generativos (Gemini) + cuotas",
            "• Chatterbox TTS (voz clonada local)",
            "  con conmutación a Gemini TTS",
            "• Correo transaccional SMTP / HTTPS",
        ],
        fill=BG_AMBER, outline=BORDER_AMBER, header_fill=BORDER_AMBER,
    )

    draw_arrow(d, (480, 390), (590, 390), "HTTPS/JWT")
    draw_arrow(d, (1020, 250), (1130, 250), "SQL ACID")
    draw_arrow(d, (1020, 580), (1130, 580), "APIs TLS")

    d.rounded_rectangle((40, 775, 1560, 860), radius=10, fill=BG_SOFT, outline=SLATE, width=2)
    d.text(
        (65, 795),
        "Paridad sincronizada server/ <-> back/ (despliegue en Render) · Escaneo de secretos en 598 archivos · Cero credenciales en cliente",
        font=fnt(19, True),
        fill=DARK,
    )
    img.save(out_path, optimize=True)


def make_fig_02_scrum_devops(out_path: Path) -> None:
    img = Image.new("RGB", (1600, 780), WHITE)
    d = ImageDraw.Draw(img)
    d.text((40, 26), "Articulación Mesometodológica: Ciclo Scrum + Compuertas DevOps", font=fnt(28, True), fill=NAVY)

    steps = [
        ("1. Backlog & Planning", ["Priorización MoSCoW", "Historias HU + DoD", "Sprints de 2 semanas"], BG_NAVY),
        ("2. Rama Breve & Código", ["Conventional Commits", "typecheck & check:design", "check:architecture (0 any)"], BG_SOFT),
        ("3. Compuerta CI (PR)", ["210 Unit + 52 Integración", "7 suites Backend Node", "ESLint 0 warn + Secretos"], BG_GREEN),
        ("4. Entrega Continua", ["Docker → GHCR (2 img)", "Deploy GitHub Pages", "APK Android Capacitor 7"], BG_AMBER),
        ("5. Review & Retro", ["Demo en entorno vivo", "Métricas DORA y DoD", "Acciones de mejora"], BG_NAVY),
    ]
    w = 275
    gap = 34
    x = 40
    for idx, (title, lines, fill) in enumerate(steps):
        outline = BORDER_GREEN if fill == BG_GREEN else (BORDER_AMBER if fill == BG_AMBER else NAVY)
        draw_box(d, (x, 120, x + w, 470), title, lines, fill=fill, outline=outline, header_fill=outline)
        if idx < len(steps) - 1:
            draw_arrow(d, (x + w, 295), (x + w + gap, 295), "", color=outline)
        x += w + gap

    d.line([(1390, 470), (1390, 560)], fill=NAVY, width=3)
    d.line([(1390, 560), (175, 560)], fill=NAVY, width=3)
    draw_arrow(d, (175, 560), (175, 470), "", color=NAVY)
    d.rectangle((620, 545, 960, 576), fill=WHITE)
    d.text((642, 550), "Retroalimentación e inspección continua", font=fnt(16, True), fill=NAVY)

    d.rounded_rectangle((40, 610, 1560, 730), radius=10, fill=BG_SOFT, outline=NAVY, width=2)
    d.text(
        (65, 632),
        "Regla estricta de gobierno: ningún cambio llega a la rama main sin compuerta CI aprobada, revisión y verificación de paridad.",
        font=fnt(20, True),
        fill=NAVY,
    )
    d.text(
        (65, 672),
        "Indicadores medidos: Frecuencia de despliegue · Tiempo de entrega (lead time) · Tasa de fallos de cambio · Tiempo de recuperación (MTTR).",
        font=fnt(19, False),
        fill=DARK,
    )
    img.save(out_path, optimize=True)


def make_fig_03_pipeline_cicd(out_path: Path) -> None:
    img = Image.new("RGB", (1600, 820), WHITE)
    d = ImageDraw.Draw(img)
    d.text((40, 26), "Pipeline Automatizado de 8 Trabajos (ci.yml) y Empaquetado Móvil (android-apk.yml)", font=fnt(26, True), fill=NAVY)

    draw_box(
        d, (40, 110, 390, 420), "Job 1: build-and-verify",
        [
            "• Ubuntu 24.04 + Node 22",
            "• npm ci reproducible",
            "• ng build producción",
            "• ESLint v9 (0 warnings)",
            "• Artefacto angular-dist",
        ],
        fill=BG_NAVY,
    )

    middle_jobs = [
        ("Job 2: unit-tests", ["Karma + Jasmine (Headless)", "210 pruebas aprobadas", "Cobertura como artefacto"], 100),
        ("Job 3: integration-tests", ["HttpClientTesting", "52 pruebas aprobadas", "Reporte de integración"], 265),
        ("Job 4: security-audit", ["check-secrets.cjs (598)", "npm audit + TruffleHog", "0 secretos filtrados"], 430),
        ("Job 5: backend-tests", ["Node Test Runner", "7 suites en node --test", "SQLite FKs / Stripe / QR / IA"], 595),
    ]
    for title, lines, y in middle_jobs:
        draw_box(d, (470, y, 955, y + 145), title, lines, fill=BG_GREEN, outline=BORDER_GREEN, header_fill=BORDER_GREEN)
        draw_arrow(d, (390, 265), (470, y + 72), "", color=NAVY)

    cd_jobs = [
        ("Job 6: docker-frontend", ["Nginx multi-etapa (prebuilt)", "Publicación GHCR con SHA"], 130),
        ("Job 7: docker-server", ["Imagen slim Node 22 + Express", "Publicación GHCR automática"], 315),
        ("Job 8: deploy-pages", ["Publicación GitHub Pages", "Cliente PWA productivo"], 500),
    ]
    for title, lines, y in cd_jobs:
        draw_box(d, (1045, y, 1555, y + 150), title, lines, fill=BG_AMBER, outline=BORDER_AMBER, header_fill=BORDER_AMBER)
        draw_arrow(d, (955, y + 72), (1045, y + 72), "", color=BORDER_AMBER)

    draw_box(
        d, (40, 500, 390, 745), "Workflow android-apk.yml",
        [
            "• Node 22 + Java 21 + Gradle",
            "• npm run cap:sync",
            "• ./gradlew assembleDebug",
            "• Artefacto debug APK",
            "• App ID: mx.uaa.espaciogym",
        ],
        fill=BG_SOFT,
    )
    img.save(out_path, optimize=True)


def make_fig_04_esquema_3fn(out_path: Path) -> None:
    img = Image.new("RGB", (1600, 900), WHITE)
    d = ImageDraw.Draw(img)
    d.text((40, 26), "Modelo Relacional Normalizado en 3FN con Llaves Foráneas Activas (SQLite WAL)", font=fnt(26, True), fill=NAVY)

    draw_box(
        d, (40, 100, 460, 330), "membership_plans (Catálogo)",
        [
            "PK id (TEXT)",
            "UQ nombre (TEXT)",
            "precio, periodo, duracion_dias",
            "activo (INTEGER)",
        ],
        fill=BG_NAVY,
    )
    draw_box(
        d, (40, 405, 470, 625), "membership_plan_benefits (1:N)",
        [
            "PK id (INTEGER AUTOINCREMENT)",
            "FK plan_id -> membership_plans(id)",
            "  ON DELETE CASCADE / UPDATE",
            "beneficio (TEXT), orden (UQ)",
        ],
        fill=BG_GREEN, outline=BORDER_GREEN, header_fill=BORDER_GREEN,
    )
    draw_box(
        d, (575, 100, 1025, 355), "memberships & membership_history",
        [
            "PK id (TEXT)",
            "user_email, plan_nombre, precio",
            "FK plan_id -> membership_plans(id)",
            "Idx: user_email / plan_id",
        ],
        fill=BG_SOFT,
    )
    draw_box(
        d, (575, 405, 1025, 625), "Vista: v_membership_catalog",
        [
            "JOIN membership_plans LEFT JOIN",
            "     membership_plan_benefits",
            "WHERE activo = 1 ORDER BY precio",
            "(Elimina listas JSON multivaluadas)",
        ],
        fill=BG_AMBER, outline=BORDER_AMBER, header_fill=BORDER_AMBER,
    )
    draw_box(
        d, (1105, 100, 1560, 330), "muscle_groups (Catálogo Zonas)",
        [
            "PK id (TEXT)",
            "UQ nombre (TEXT)",
            "zona_corporal (torso|pierna|core|gen)",
            "coach_id (torso | pierna | core)",
        ],
        fill=BG_NAVY,
    )
    draw_box(
        d, (1105, 405, 1560, 625), "workout_logs (Bitácora de Cargas)",
        [
            "PK id (TEXT)",
            "user_email, fecha, ejercicio, series",
            "peso_kg, rpe, repeticiones",
            "FK muscle_group_id -> muscle_groups",
        ],
        fill=BG_GREEN, outline=BORDER_GREEN, header_fill=BORDER_GREEN,
    )

    draw_arrow(d, (250, 330), (250, 405), "1:N CASCADE")
    draw_arrow(d, (460, 220), (575, 220), "1:N FK")
    draw_arrow(d, (1330, 330), (1330, 405), "1:N FK")
    draw_arrow(d, (470, 515), (575, 515), "Vista", color=BORDER_AMBER)

    draw_box(
        d, (40, 675, 1560, 855), "Resto de Tablas Operativas del Catálogo SQLite (19 tablas totales en sqlite_master)",
        [
            "• Identidad y cuotas: users, user_profiles, user_quotas, phone_otps",
            "• Operación y pagos: bookings, attendances, qr_tokens (uso único), asistencias_edge, stripe_transactions",
            "• Antropometría, IA y tienda: body_measurements, assigned_routines, ia_cache, products (40 artículos) y sqlite_sequence",
        ],
        fill=BG_SOFT,
    )
    img.save(out_path, optimize=True)


def main() -> None:
    kit_dir = Path(__file__).resolve().parent
    out_dir = kit_dir / "figuras"
    out_dir.mkdir(parents=True, exist_ok=True)

    make_fig_01_arquitectura(out_dir / "fig_01_arquitectura_tres_capas.png")
    make_fig_02_scrum_devops(out_dir / "fig_02_scrum_devops_ciclo.png")
    make_fig_03_pipeline_cicd(out_dir / "fig_03_pipeline_cicd_8jobs.png")
    make_fig_04_esquema_3fn(out_dir / "fig_04_modelo_relacional_3fn.png")

    cap_dir = kit_dir / "assets/capturas"
    if not cap_dir.exists():
        alt = kit_dir.parent / "02_nivel_3_meso_y_micro/capturas_4_7_2"
        if alt.exists():
            cap_dir = alt
    if cap_dir.exists():
        for png in sorted(cap_dir.glob("*.png")):
            with Image.open(png) as im:
                if im.width > 1400:
                    ratio = 1400 / im.width
                    im = im.resize((1400, int(im.height * ratio)), Image.Resampling.LANCZOS)
                im.save(out_dir / png.name, format="PNG", optimize=True)

    logo_src = kit_dir / "assets/logo_uaa.png"
    if not logo_src.exists():
        alt_logo = kit_dir.parent.parent / "public/img/presentacion/logo_uaa.png"
        if alt_logo.exists():
            logo_src = alt_logo

    if logo_src.exists():
        with Image.open(logo_src) as im:
            rgba = im.convert("RGBA")
            bg = Image.new("RGB", rgba.size, WHITE)
            bg.paste(rgba, mask=rgba.split()[3])
            px = bg.load()
            for y in range(bg.height):
                for x in range(bg.width):
                    r_c, g_c, b_c = px[x, y]
                    if r_c > 240 and g_c > 240 and b_c > 240:
                        px[x, y] = WHITE
            diff = ImageChops.difference(bg, Image.new("RGB", bg.size, WHITE))
            bbox = diff.getbbox()
            if bbox:
                pad = 24
                crop_box = (
                    max(0, bbox[0] - pad),
                    max(0, bbox[1] - pad),
                    min(bg.width, bbox[2] + pad),
                    min(bg.height, bbox[3] + pad),
                )
                bg = bg.crop(crop_box)
            if bg.width > 1200:
                ratio = 1200 / bg.width
                bg = bg.resize((1200, int(bg.height * ratio)), Image.Resampling.LANCZOS)
            bg.save(out_dir / "UAA_oficial.png", format="PNG", optimize=True)

    print("Figuras y capturas listas en:", out_dir)
    for f in sorted(out_dir.glob("*.png")):
        print(f"  - {f.name}: {f.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
