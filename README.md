# CatFact QA — Prueba Técnica QA Automation Engineer

Repositorio de la prueba técnica de automatización QA. Incluye dos ejercicios:

- **Parte 1:** Colección de pruebas automatizadas sobre la API pública CatFact.ninja usando Postman + Newman + CI/CD con GitHub Actions
- **Parte 2 (opcional):** Automatización web sobre estraitegias.com usando Playwright + Python

---

## Estructura del repositorio

```
catfact-api-qa/
├── .github/
│   └── workflows/
│       └── postman-tests.yml     # Pipeline CI/CD — ejecuta la colección con Newman
├── postman/
│   ├── collection.json           # Colección Postman exportada (v2.1)
│   ├── reporte1.png              # Captura de ejecución — Facts
│   ├── reporte2.png              # Captura de ejecución — Breeds
│   ├── reporte3.png              # Captura de ejecución — resumen final
│   └── README.md                 # Documentación Parte 1
└── playwright/
    ├── tests/
    │   ├── test_estraitegias.py  # Test de automatización web
    │   └── screenshots/          # Capturas automáticas de evidencia
    ├── requirements.txt
    └── README.md                 # Documentación Parte 2
```

---

## Parte 1 — API Testing con Postman

### API bajo prueba
**CatFact.ninja** — API pública de datos sobre gatos. No requiere autenticación.

### Cobertura de tests

| Carpeta | Request | Tests |
|---------|---------|-------|
| Facts | GET /fact | 7 |
| Facts | GET /fact?max_length=50 | 6 |
| Facts | GET /fact?max_length=0 *(negativo)* | 3 |
| Breeds | GET /breeds | 10 |
| Breeds | GET /breeds?page=2 | 7 |
| Breeds | GET /breeds?page=9999 *(negativo)* | 3 |
| **Total** | **6 requests** | **36 tests** |

### Validaciones por request
- Status code correcto
- Estructura de campos (existencia y tipo de dato)
- Lógica de negocio (paginación, longitud máxima)
- **Esquema JSON completo** con `jsonSchema`
- Tests negativos (edge cases)
- Tiempo de respuesta < 2000ms

### Variables de colección

| Variable | Valor | Uso |
|----------|-------|-----|
| `baseUrl` | `https://catfact.ninja` | URL base de todos los requests |
| `maxLength` | `50` | Parámetro reutilizable de longitud máxima |

### Resultado de ejecución

```
36 tests  |  36 passed  |  0 failed  |  ~1.7s  |  178ms avg
```

### Cómo ejecutar — Postman

1. Importar `postman/collection.json` en Postman
2. Clic derecho en la colección → **Run collection** → **Start run**

### Cómo ejecutar — Newman (CLI)

```bash
npm install -g newman
newman run postman/collection.json
```

### CI/CD con GitHub Actions

Cada `push` a `main` ejecuta automáticamente los 36 tests con Newman.
Ver resultado en la pestaña **Actions** del repositorio.

---

## Parte 2 — Automatización Web con Playwright

### Escenario automatizado

> Verificar que al hacer clic en "Contacto" en **estraitegias.com**, la página hace scroll hacia la sección `#tab-contact` y el email de contacto es visible.

### Stack
- **Python 3.13**
- **Playwright** (auto-waiting nativo, sin configuración de waits manuales)
- **pytest-playwright**

### Instalación

```bash
pip install playwright pytest-playwright pytest
playwright install chromium
```

### Cómo ejecutar

```bash
cd playwright

# Headless (sin browser visible)
pytest tests/test_estraitegias.py -v

# Con browser visible
pytest tests/test_estraitegias.py -v --headed

# Con browser visible y pasos lentos
pytest tests/test_estraitegias.py -v --headed --slowmo=1500
```

### Resultado

```
1 passed in 30.35s
```

La captura de evidencia se encuentra en `playwright/tests/screenshots/success_contacto_visible.png`.

---

## Autor

**Erik Chalacama**
- GitHub: [@Erikmcl11](https://github.com/Erikmcl11)

---

## Tiempo total invertido

2 horas
