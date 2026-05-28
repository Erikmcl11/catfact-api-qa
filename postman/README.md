# CatFact API — QA Automation Tests

## Descripción

Colección de pruebas automatizadas sobre la API pública [CatFact.ninja](https://catfact.ninja/), que provee datos aleatorios sobre gatos y razas felinas. La colección cubre los dos recursos principales de la API (`/fact` y `/breeds`) con un total de **36 tests automatizados** distribuidos en 6 requests: 4 casos positivos y 2 casos negativos (edge cases).

La API no requiere autenticación y está disponible de forma pública.

---

## Estructura del repositorio

```
catfact-api-qa/
├── .github/
│   └── workflows/
│       └── postman-tests.yml   # Pipeline CI/CD con Newman
└── postman/
    ├── collection.json         # Colección Postman exportada 
    ├── reporte1.png            # Captura de ejecución — Facts
    ├── reporte2.png            # Captura de ejecución — Breeds
    ├── reporte3.png            # Captura de ejecución — resumen final
    └── README.md
```

---

## Estructura de la colección

```
CatFact-API-Tests/
├── Facts/
│   ├── GET - Fact Aleatorio                      → /fact
│   ├── GET - Fact con Max Length                 → /fact?max_length={{maxLength}}
│   └── GET - Fact Max Length Inválido (Negativo) → /fact?max_length=0
└── Breeds/
    ├── GET - Listado de Razas                    → /breeds
    ├── GET - Razas Página 2                      → /breeds?page=2
    └── GET - Breeds Página Inexistente (Negativo)→ /breeds?page=9999
```

---

## Variables de colección

| Variable   | Valor                   | Propósito                                               |
|------------|-------------------------|---------------------------------------------------------|
| `baseUrl`  | `https://catfact.ninja` | URL base reutilizada en todos los requests              |
| `maxLength`| `50`                    | Longitud máxima del fact, reutilizada como query param  |

---

## Cómo importar y ejecutar la colección

### Opción 1 — Postman (manual)

1. Abre Postman
2. Clic en **Import** → selecciona `postman/collection.json`
3. Clic derecho en `CatFact-API-Tests` → **Run collection**
4. Clic en **Start run**

### Opción 2 — Newman (línea de comandos)

```bash
npm install -g newman
newman run postman/collection.json \
  --env-var "baseUrl=https://catfact.ninja" \
  --env-var "maxLength=50"
```

### Opción 3 — CI/CD automático

Cada `push` o `pull_request` a `main` ejecuta automáticamente la colección completa via GitHub Actions (ver `.github/workflows/postman-tests.yml`).

---

## Validaciones implementadas — 36 tests en total

### GET /fact — Fact Aleatorio (7 tests)
- Status code es 200
- Respuesta contiene campo `fact`
- Campo `fact` es un string no vacío
- Campo `length` es un número
- Campo `length` coincide con la longitud real del fact
- Tiempo de respuesta < 2000ms
- **Esquema JSON válido** (valida estructura completa con `jsonSchema`)

### GET /fact?max_length=50 — Fact con longitud máxima (6 tests)
- Status code es 200
- Respuesta contiene campo `fact`
- La longitud del fact no excede el `maxLength` configurado
- Variable `maxLength` está siendo usada correctamente
- Tiempo de respuesta < 2000ms
- **Esquema JSON válido**

### GET /fact?max_length=0 — Test Negativo (3 tests)
- Status code es 200 con `max_length=0`
- La API responde sin errores ante parámetro límite
- Tiempo de respuesta < 2000ms

### GET /breeds — Listado de Razas página 1 (10 tests)
- Status code es 200
- Respuesta contiene campo `data`
- `data` es un array
- El array `data` contiene al menos un elemento
- Primer elemento contiene campo `breed`
- Primer elemento contiene campo `origin`
- Respuesta contiene datos de paginación (`current_page`, `last_page`, `total`)
- La página actual es 1
- Tiempo de respuesta < 2000ms
- **Esquema JSON válido**

### GET /breeds?page=2 — Paginación (7 tests)
- Status code es 200
- Respuesta contiene campo `data`
- La página actual es 2
- `data` es un array no vacío
- Los datos de página 2 son distintos a página 1
- Tiempo de respuesta < 2000ms
- **Esquema JSON válido**

### GET /breeds?page=9999 — Test Negativo (3 tests)
- Status code es 200 con página inexistente
- El array `data` está vacío para página inexistente
- Tiempo de respuesta < 2000ms

---

## Resultado de ejecución

| Métrica                  | Resultado  |
|--------------------------|------------|
| Total requests           | 6          |
| Total tests              | **36**     |
| Passed                   | **36**     |
| Failed                   | **0**      |
| Duración total           | ~1.7s      |
| Tiempo promedio respuesta| 178ms      |

---

## CI/CD implementado

Se configuró un pipeline en **GitHub Actions** que ejecuta la colección completa con Newman en cada `push` o `pull_request` a `main`, garantizando que ningún cambio rompa las validaciones existentes.

Archivo: `.github/workflows/postman-tests.yml`

---

## Tiempo aproximado invertido

1 hora
