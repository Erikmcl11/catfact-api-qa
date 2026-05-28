import pytest
from playwright.sync_api import Page, expect, TimeoutError as PlaywrightTimeoutError


def test_contacto_scroll_y_email_visible(page: Page):
    """
    Verifica que al hacer clic en 'Contacto' la página hace scroll
    hacia la sección #tab-contact y el email es visible.
    """

    # 1. Abrir la página
    page.goto("https://www.estraitegias.com", wait_until="domcontentloaded")

    # 2. Buscar y hacer clic en el enlace "Contacto"
    try:
        contacto_link = page.get_by_role("link", name="Contacto")
        expect(contacto_link).to_be_visible(timeout=10000)
        contacto_link.click()
    except PlaywrightTimeoutError:
        page.screenshot(path="tests/screenshots/error_link_contacto_no_encontrado.png")
        pytest.fail(
            "ERROR: El enlace 'Contacto' no fue encontrado en la página. "
            "Posibles causas: la página no cargó correctamente, el texto del "
            "enlace cambió, o el elemento está oculto. "
            "Captura guardada en tests/screenshots/"
        )

    # 3. Verificar que existe la sección con id="tab-contact"
    try:
        seccion_contacto = page.locator("#tab-contact")
        expect(seccion_contacto).to_be_visible(timeout=8000)
    except PlaywrightTimeoutError:
        page.screenshot(path="tests/screenshots/error_seccion_tab_contact_no_visible.png")
        pytest.fail(
            "ERROR: La sección con id='tab-contact' no está visible tras el clic. "
            "Posibles causas: el scroll no funcionó, el id cambió, o la sección "
            "está fuera del viewport. "
            "Captura guardada en tests/screenshots/"
        )

    # 4. Verificar que el email de contacto es visible en esa sección
    try:
        email_en_seccion = page.locator("#tab-contact").get_by_text("@")
        expect(email_en_seccion).to_be_visible(timeout=5000)
    except PlaywrightTimeoutError:
        page.screenshot(path="tests/screenshots/error_email_no_visible.png")
        pytest.fail(
            "ERROR: No se encontró un email visible en la sección #tab-contact. "
            "Posibles causas: el email está en formato imagen, oculto con CSS, "
            "o el selector necesita ajuste. "
            "Captura guardada en tests/screenshots/"
        )

    # Captura final como evidencia de éxito
    page.screenshot(path="tests/screenshots/success_contacto_visible.png")
    print("\n✓ Enlace 'Contacto' encontrado y clicado")
    print("✓ Sección #tab-contact visible")
    print("✓ Email de contacto visible en la sección")
