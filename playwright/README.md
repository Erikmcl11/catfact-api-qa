# Automatización Web — Estraitegias.com

## Herramienta elegida: Playwright + Python

Se eligió **Playwright** por las siguientes razones técnicas:
- Auto-waiting nativo: espera automáticamente a que los elementos sean visibles antes de interactuar
- Manejo de scroll integrado sin configuración adicional
- Screenshots automáticos en caso de error
- Compatible con Python, lo que permite integrarlo fácilmente con el resto del stack de QA

---

## Estructura

```
playwright/
├── tests/
│   ├── test_estraitegias.py     # Test principal
│   └── screenshots/             # Capturas automáticas (éxito y error)
├── requirements.txt
└── README.md
```

---

## Requisitos

- Python 3.8+
- Playwright para Python

## Instalación

```bash
pip install playwright pytest-playwright pytest
playwright install chromium
```

---

## Cómo ejecutar

```bash
# Ejecución estándar (headless)
pytest tests/test_estraitegias.py -v

# Ejecución con browser visible
pytest tests/test_estraitegias.py -v --headed

# Ejecución con browser visible y paso a paso (1.5s por acción)
pytest tests/test_estraitegias.py -v --headed --slowmo=1500
```

---

## Qué hace el test

1. Abre `https://www.estraitegias.com`
2. Localiza el enlace "Contacto" por su rol semántico (`get_by_role`)
3. Hace clic en el enlace
4. Verifica que la sección con `id="tab-contact"` está visible en el viewport
5. Verifica que existe un email (texto con `@`) visible dentro de esa sección
6. Guarda una captura de pantalla como evidencia en `tests/screenshots/`

---

## Resultado de ejecución

```
1 passed in 30.35s
```

El test pasó exitosamente. La captura de evidencia se encuentra en `tests/screenshots/success_contacto_visible.png`.

---

## Manejo de errores implementado

El test incluye bloques `try/except` en cada paso crítico:

| Paso | Error posible | Acción del test |
|------|--------------|-----------------|
| Clic en "Contacto" | Enlace no encontrado o texto cambió | Guarda screenshot + mensaje descriptivo del error |
| Verificar `#tab-contact` | Scroll no funcionó, id cambió | Guarda screenshot + mensaje descriptivo del error |
| Verificar email | Email en imagen o CSS oculto | Guarda screenshot + mensaje descriptivo del error |

### ¿Qué haría si un elemento no aparece?

1. Revisar la captura guardada en `tests/screenshots/` para ver el estado de la página en el momento del fallo
2. Abrir el browser con `--headed` para observar el comportamiento visualmente
3. Inspeccionar el HTML con DevTools para confirmar que el `id` o el texto del enlace no cambió
4. Aumentar el timeout si el problema es lentitud de red
5. Documentar el hallazgo en el README con el error exacto y la URL afectada

---

## Documentación consultada

- [Playwright Python docs](https://playwright.dev/python/docs/intro)
- [pytest-playwright](https://playwright.dev/python/docs/test-runners)
- [Locators — get_by_role, locator](https://playwright.dev/python/docs/locators)
- [Auto-waiting en Playwright](https://playwright.dev/python/docs/actionability)

---

## Dificultades encontradas

- La ejecución sin `--slowmo` fue muy rápida y no permitía observar el comportamiento visualmente. Se solucionó usando el flag `--slowmo=1500`
- El selector de email usa `get_by_text("@")` que es genérico. En una implementación más robusta se usaría un selector más específico si el email tiene un atributo `data-testid` o clase CSS identificable

---

## Qué aprendí

- Playwright maneja el scroll automáticamente cuando se verifica visibilidad, sin necesidad de `scroll_into_view` manual
- El método `get_by_role("link", name="Contacto")` es más robusto que un selector CSS porque depende de la semántica HTML, no de clases que pueden cambiar
- Los screenshots automáticos en puntos de fallo son una práctica esencial para diagnóstico en CI/CD

---

## Qué mejoraría con más tiempo

- Agregar un `conftest.py` con configuración global (viewport, timeouts, base URL)
- Extraer el selector del email con una expresión regular para validar el formato completo (ej: `usuario@dominio.com`)
- Integrar el test en el pipeline de GitHub Actions junto con la colección de Postman
- Agregar reporte HTML con `pytest-html` para evidencia más visual
