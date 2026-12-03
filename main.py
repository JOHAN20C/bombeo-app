import flet as ft

# Datos estándar de cabillas API (Diámetro -> Peso en lb/ft, Área en in²)
CABILLAS_API = {
    "Personalizado": (None, None),
    '5/8" (0.625 in)': (1.13, 0.307),
    '3/4" (0.750 in)': (1.63, 0.442),
    '7/8" (0.875 in)': (2.16, 0.601),
    '1" (1.000 in)': (2.88, 0.785),
    '1-1/8" (1.125 in)': (3.67, 0.994),
}

def main(page: ft.Page):
    page.title = "Espaciamiento Bombeo Mecánico"
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.AUTO
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20

    # Controles de Entrada optimizados para móviles
    txt_profundidad = ft.TextField(label="Profundidad de Bomba", value="4500", width=220)
    dd_unidad_prof = ft.Dropdown(value="ft", options=[ft.dropdown.Option("ft"), ft.dropdown.Option("m")], width=90)

    txt_carrera = ft.TextField(label="Carrera del Balancín", value="120", width=220)
    dd_unidad_carr = ft.Dropdown(value="in", options=[ft.dropdown.Option("in"), ft.dropdown.Option("mm"), ft.dropdown.Option("cm")], width=90)

    txt_holgura = ft.TextField(label="Holgura Deseada", value="6", width=220)
    dd_unidad_holg = ft.Dropdown(value="in", options=[ft.dropdown.Option("in"), ft.dropdown.Option("cm")], width=90)

    txt_peso = ft.TextField(label="Peso Lineal Cabilla", value="2.16", width=220)
    dd_unidad_peso = ft.Dropdown(value="lb/ft", options=[ft.dropdown.Option("lb/ft"), ft.dropdown.Option("kg/m")], width=90)

    txt_area = ft.TextField(label="Área Transversal Acero", value="0.601", width=220)
    dd_unidad_area = ft.Dropdown(value="in²", options=[ft.dropdown.Option("in²"), ft.dropdown.Option("cm²")], width=90)

    txt_carga = ft.TextField(label="Carga de Fluido", value="3500", width=220)
    dd_unidad_carga = ft.Dropdown(value="lb", options=[ft.dropdown.Option("lb"), ft.dropdown.Option("kg")], width=90)

    # Selector de preset API
    def aplicar_preset(e):
        preset = dd_preset.value
        if preset in CABILLAS_API and CABILLAS_API[preset][0] is not None:
            p_imp, a_imp = CABILLAS_API[preset]
            txt_peso.value = f"{p_imp * 1.48816 if dd_unidad_peso.value == 'kg/m' else p_imp:.3f}"
            txt_area.value = f"{a_imp * 6.4516 if dd_unidad_area.value == 'cm²' else a_imp:.3f}"
            page.update()

    dd_preset = ft.Dropdown(
        label="Cabilla Estándar API",
        value='7/8" (0.875 in)',
        options=[ft.dropdown.Option(k) for k in CABILLAS_API.keys()],
        on_change=aplicar_preset,
        width=320
    )

    # Tarjetas de Resultados visuales
    txt_res_largo = ft.Text("4,500.00 ft", size=20, weight=ft.FontWeight.BOLD)
    txt_sub_largo = ft.Text("1,371.60 m", size=12, color=ft.colors.GREY_400)
    card_largo = ft.Container(
        content=ft.Column([
            ft.Text("LARGO DE SARTA", size=11, weight=ft.FontWeight.BOLD, color=ft.colors.BLUE_400),
            txt_res_largo, txt_sub_largo
        ]),
        padding=15, bgcolor=ft.colors.SURFACE_VARIANT, border_radius=10, width=320
    )

    txt_res_esp = ft.Text("128.45 in", size=20, weight=ft.FontWeight.BOLD)
    txt_sub_esp = ft.Text("326.26 cm", size=12, color=ft.colors.GREY_400)
    card_esp = ft.Container(
        content=ft.Column([
            ft.Text("ESPACIAMIENTO (BARRA PULIDA)", size=11, weight=ft.FontWeight.BOLD, color=ft.colors.GREEN_400),
            txt_res_esp, txt_sub_esp
        ]),
        padding=15, bgcolor=ft.colors.SURFACE_VARIANT, border_radius=10, width=320
    )

    txt_res_est = ft.Text("14.45 in", size=20, weight=ft.FontWeight.BOLD)
    txt_sub_est = ft.Text("36.70 cm", size=12, color=ft.colors.GREY_400)
    card_est = ft.Container(
        content=ft.Column([
            ft.Text("ESTIRAMIENTO DINÁMICO", size=11, weight=ft.FontWeight.BOLD, color=ft.colors.AMBER_400),
            txt_res_est, txt_sub_est
        ]),
        padding=15, bgcolor=ft.colors.SURFACE_VARIANT, border_radius=10, width=320
    )

    # Lógica de cálculo físico
    def calcular(e):
        try:
            prof = float(txt_profundidad.value)
            if dd_unidad_prof.value == "m": prof *= 3.28084

            carr = float(txt_carrera.value)
            if dd_unidad_carr.value == "mm": carr *= 0.0393701
            elif dd_unidad_carr.value == "cm": carr *= 0.393701
            elif dd_unidad_carr.value == "m": carr *= 39.3701

            holg = float(txt_holgura.value)
            if dd_unidad_holg.value == "cm": holg *= 0.393701

            peso = float(txt_peso.value)
            if dd_unidad_peso.value == "kg/m": peso *= 0.671969

            area = float(txt_area.value)
            if dd_unidad_area.value == "cm²": area *= 0.1550003

            carga = float(txt_carga.value)
            if dd_unidad_carga.value == "kg": carga *= 2.20462

            E = 30_000_000
            factor_flotacion = 0.85

            est_peso = (peso * factor_flotacion * (prof ** 2)) / (2 * E * area)
            est_fluido = (carga * prof) / (E * area)
            est_total = est_peso + est_fluido

            espaciamiento = carr - holg + est_total
            largo_ft = prof
            largo_m = largo_ft * 0.3048
            esp_cm = espaciamiento * 2.54
            est_cm = est_total * 2.54

            txt_res_largo.value = f"{largo_ft:,.2f} ft"
            txt_sub_largo.value = f"{largo_m:,.2f} m"

            txt_res_esp.value = f"{espaciamiento:,.2f} in"
            txt_sub_esp.value = f"{esp_cm:,.2f} cm"

            txt_res_est.value = f"{est_total:,.2f} in"
            txt_sub_est.value = f"{est_cm:,.2f} cm"
            page.update()

        except ValueError:
            page.snack_bar = ft.SnackBar(ft.Text("Por favor ingresa valores numéricos válidos"))
            page.snack_bar.open = True
            page.update()

    btn_calc = ft.ElevatedButton(
        text="Calcular Espaciamiento", 
        on_click=calcular, 
        width=320,
        style=ft.ButtonStyle(bgcolor=ft.colors.BLUE_700, color=ft.colors.WHITE)
    )

    # Estructura visual de la app en pantalla
    page.add(
        ft.Text("⚙️ Espaciamiento Pozo", size=22, weight=ft.FontWeight.BOLD),
        dd_preset,
        ft.Divider(),
        ft.Row([txt_profundidad, dd_unidad_prof], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([txt_carrera, dd_unidad_carr], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([txt_holgura, dd_unidad_holg], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([txt_peso, dd_unidad_peso], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([txt_area, dd_unidad_area], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([txt_carga, dd_unidad_carga], alignment=ft.MainAxisAlignment.CENTER),
        ft.Container(height=10),
        btn_calc,
        ft.Divider(),
        ft.Text("Resultados:", size=16, weight=ft.FontWeight.BOLD),
        card_largo,
        card_esp,
        card_est
    )

if __name__ == "__main__":
    ft.app(target=main)
