from playwright.sync_api import sync_playwright

def despertar_portal():
    print("🚀 Iniciando navegador virtual en la nube (modo silencioso)...")
    with sync_playwright() as p:
        # Lanzamos un navegador Chromium invisible (headless)
        browser = p.chromium.launch(headless=True)
        
        # Creamos una nueva pestaña en el navegador
        page = browser.new_page()
        
        # URL de la app de Cargue Masivo
        url = "https://cargamasivapagossenalmas-2ytdv638txgtfhvhvueyve.streamlit.app/" 
        
        print(f"🔗 Visitando el portal: {url}")
        
        try:
            # Ir a la URL y esperar a que la red esté inactiva
            page.goto(url, wait_until="networkidle")
            
            # Buscamos el botón específico que aparece en la pantalla de "Zzzz"
            wake_up_button = page.locator('text="Yes, get this app back up!"')
            
            if wake_up_button.count() > 0:
                print("⚠️  ¡Portal dormido! Haciendo clic en el botón para despertarlo...")
                wake_up_button.click()
                
                print("⏳ Esperando a que el servidor de Streamlit arranque la aplicación...")
                # Esperamos a que cargue el título de esta app específica
                page.locator('h1:has-text("Portal de Cargue Masivo")').wait_for()
                print(f"🎉 ¡Portal despertado con éxito!")
            else:
                print("✅ El portal ya estaba despierto y operativo.")
                page.locator('h1:has-text("Portal de Cargue Masivo")').wait_for()
            
            print(f"Título de la app verificado: '{page.title()}'")
            
        except Exception as e:
            print(f"❌ Ocurrió un error al intentar despertar el portal: {e}")
        
        finally:
            browser.close()
            print("🛑 Navegador virtual cerrado.")

if __name__ == "__main__":
    despertar_portal()
