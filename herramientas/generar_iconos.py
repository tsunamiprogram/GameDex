"""Genera los iconos retro (pixel art 16x16 ampliados a 512x512) con Pillow.

Uso:  python herramientas/generar_iconos.py
Escribe los PNG en recursos/iconos/. Después recompila los recursos:
      pyside6-rcc recursos/recursos.qrc -o recursos/recursos.rcc --binary
"""
from pathlib import Path

from PIL import Image, ImageDraw

SALIDA = Path(__file__).resolve().parent.parent / "recursos" / "iconos"
TAM = 16          # rejilla de pixel art
ESCALA = 32       # 16 * 32 = 512 px (mismo tamaño que los iconos originales)

# Paleta neón Akihabara
PAL = {
    "m": "#ff2a9d", "M": "#ff8fd0",   # magenta / magenta claro
    "c": "#00f0ff", "C": "#9ffaff",   # cian / cian claro
    "y": "#ffe14d", "q": "#ffa81f",   # amarillo / dorado
    "o": "#ff7a3d",                   # naranja
    "g": "#39ff88", "G": "#12a355",   # verde neón / verde oscuro
    "h": "#b8ffd6",                   # verde muy claro
    "p": "#3b1d6e", "P": "#8b3dff",   # morado oscuro / morado neón
    "w": "#ffffff", "s": "#b9bdd6", "d": "#6a6f93",   # blanco / grises
    "k": "#1a0b2e",                   # tinta (contorno)
}


def hex_rgba(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


def desde_ascii(filas, lienzo=None):
    """Convierte filas de texto en una imagen 14x14 (el '.' es transparente)."""
    img = lienzo or Image.new("RGBA", (14, 14), (0, 0, 0, 0))
    for y, fila in enumerate(filas):
        for x, ch in enumerate(fila):
            if ch in PAL:
                img.putpixel((x, y), hex_rgba(PAL[ch]))
    return img


def con_contorno(arte):
    """Pega el arte 14x14 en 16x16 y le añade 1 px de contorno oscuro."""
    base = Image.new("RGBA", (TAM, TAM), (0, 0, 0, 0))
    base.paste(arte, (1, 1), arte)
    salida = base.copy()
    tinta = hex_rgba(PAL["k"])
    for y in range(TAM):
        for x in range(TAM):
            if base.getpixel((x, y))[3]:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < TAM and 0 <= ny < TAM and base.getpixel((nx, ny))[3]:
                    salida.putpixel((x, y), tinta)
                    break
    return salida


def guardar(nombre, arte):
    pix = con_contorno(arte)
    grande = pix.resize((TAM * ESCALA, TAM * ESCALA), Image.NEAREST)
    grande.save(SALIDA / f"{nombre}.png")


# ---------------------------------------------------------------- iconos
def icono_app():
    return desde_ascii([
        "..............",
        "..mmmmmmmmmm..",
        ".mMMMMMMMMMMm.",
        "mMMMkMMMMyyMMm",
        "mMMkkkMMMyyMMm",
        "mMMMkMMMccMMMm",
        "mMMMMMMMccMMMm",
        "mmMMMMMMMMMMmm",
        "mmmm......mmmm",
        ".mmm......mmm.",
        "..............",
        "..............",
        "..............",
        "..............",
    ])


def icono_anadir():
    return desde_ascii(
        [".....hggG....."] * 5
        + ["hhhhhhhhhhhhhh"] + ["gggggggggggggg"] * 2 + ["GGGGGGGGGGGGGG"]
        + [".....hggG....."] * 5
    )


def icono_sol():
    return desde_ascii([
        "......oo......",
        ".o....oo....o.",
        "..o...oo...o..",
        "....wyyyyy....",
        "...wyyyyyyyq..",
        "..yyyyyyyyyq..",
        "ooyyyyyyyyyqoo",
        "ooyyyyyyyyyqoo",
        "..yyyyyyyyqq..",
        "...yyyyyyqq...",
        "....yyyyqq....",
        "..o...oo...o..",
        ".o....oo....o.",
        "......oo......",
    ])


def icono_luna():
    # Creciente: círculo amarillo al que se le resta otro círculo desplazado.
    arte = Image.new("RGBA", (14, 14), (0, 0, 0, 0))
    mascara = Image.new("L", (14, 14), 0)
    d = ImageDraw.Draw(mascara)
    d.ellipse((0, 1, 11, 12), fill=255)
    d.ellipse((4, -1, 15, 10), fill=0)
    amarillo, dorado = hex_rgba(PAL["y"]), hex_rgba(PAL["q"])
    for y in range(14):
        for x in range(14):
            if mascara.getpixel((x, y)):
                # sombra dorada solo en el borde exterior izquierdo
                arte.putpixel((x, y), dorado if x <= 1 and 4 <= y <= 9 else amarillo)
    # Estrellitas
    for x, y in ((10, 2), (9, 3), (11, 3), (10, 4), (10, 3)):
        arte.putpixel((x, y), hex_rgba(PAL["C"] if (x, y) != (10, 3) else PAL["w"]))
    arte.putpixel((12, 8), hex_rgba(PAL["m"]))
    arte.putpixel((12, 9), hex_rgba(PAL["m"]))
    arte.putpixel((11, 12), hex_rgba(PAL["c"]))
    return arte


def _hoja(color_cab):
    """Hoja de papel 12x14 con la esquina doblada."""
    arte = Image.new("RGBA", (14, 14), (0, 0, 0, 0))
    d = ImageDraw.Draw(arte)
    d.rectangle((1, 0, 12, 13), fill=hex_rgba(PAL["w"]))
    d.rectangle((9, 0, 12, 3), fill=(0, 0, 0, 0))            # recorte de la esquina
    d.polygon([(9, 0), (9, 3), (12, 3)], fill=hex_rgba(PAL["s"]))
    d.line([(9, 0), (9, 3)], fill=hex_rgba(PAL["d"]))
    d.line([(9, 3), (12, 3)], fill=hex_rgba(PAL["d"]))
    d.rectangle((1, 13, 12, 13), fill=hex_rgba(PAL["s"]))
    return arte, d


def icono_csv():
    arte, d = _hoja("g")
    d.rectangle((2, 5, 11, 6), fill=hex_rgba(PAL["g"]))      # cabecera verde
    for y in (8, 10, 12):
        d.line([(2, y), (11, y)], fill=hex_rgba(PAL["s"]))
    for x in (5, 8):
        d.line([(x, 5), (x, 12)], fill=hex_rgba(PAL["G"]))
    return arte


def icono_json():
    arte, d = _hoja("m")
    llave_i = ["..x", ".x.", ".x.", "x..", ".x.", ".x.", "..x"]
    llave_d = ["x..", ".x.", ".x.", "..x", ".x.", ".x.", "x.."]
    for oy, fila in enumerate(llave_i):
        for ox, ch in enumerate(fila):
            if ch == "x":
                arte.putpixel((2 + ox, 5 + oy), hex_rgba(PAL["m"]))
    for oy, fila in enumerate(llave_d):
        for ox, ch in enumerate(fila):
            if ch == "x":
                arte.putpixel((9 + ox, 5 + oy), hex_rgba(PAL["c"]))
    arte.putpixel((6, 9), hex_rgba(PAL["y"]))
    arte.putpixel((7, 9), hex_rgba(PAL["y"]))
    return arte


def icono_salir():
    arte = Image.new("RGBA", (14, 14), (0, 0, 0, 0))
    d = ImageDraw.Draw(arte)
    d.rectangle((0, 0, 7, 13), fill=hex_rgba(PAL["o"]))       # marco de la puerta
    d.rectangle((2, 2, 6, 13), fill=hex_rgba(PAL["p"]))       # interior
    d.rectangle((2, 2, 2, 13), fill=hex_rgba(PAL["P"]))
    d.point((5, 8), fill=hex_rgba(PAL["y"]))                  # picaporte
    d.rectangle((5, 6, 10, 7), fill=hex_rgba(PAL["m"]))       # flecha: cuerpo
    d.polygon([(10, 3), (10, 10), (13, 6)], fill=hex_rgba(PAL["m"]))
    d.point((10, 3), fill=hex_rgba(PAL["M"]))
    return arte


def icono_login():
    arte = Image.new("RGBA", (14, 14), (0, 0, 0, 0))
    d = ImageDraw.Draw(arte)
    d.ellipse((0, 3, 7, 10), fill=hex_rgba(PAL["y"]))         # anilla de la llave
    d.ellipse((2, 5, 5, 8), fill=(0, 0, 0, 0))                # agujero
    d.rectangle((7, 6, 13, 7), fill=hex_rgba(PAL["y"]))       # caña
    d.rectangle((11, 8, 12, 10), fill=hex_rgba(PAL["q"]))     # dientes
    d.rectangle((13, 8, 13, 9), fill=hex_rgba(PAL["q"]))
    d.point((2, 4), fill=hex_rgba(PAL["w"]))
    return arte


def guardar_flecha():
    """Flecha desplegable de los combos: triángulo de pixel art 8x8 -> 64x64 px."""
    img = Image.new("RGBA", (8, 8), (0, 0, 0, 0))
    for fila, (ini, fin) in enumerate([(0, 7), (1, 6), (2, 5), (3, 4)]):
        for x in range(ini, fin + 1):
            img.putpixel((x, fila + 2), hex_rgba(PAL["m"]))
    img.resize((64, 64), Image.NEAREST).save(SALIDA / "flecha.png")
    img.transpose(Image.FLIP_TOP_BOTTOM).resize((64, 64), Image.NEAREST).save(SALIDA / "flecha_arriba.png")


ICONOS = {
    "app": icono_app, "añadir": icono_anadir, "claro": icono_sol,
    "oscuro": icono_luna, "csv": icono_csv, "json": icono_json,
    "salir": icono_salir, "login": icono_login,
}

if __name__ == "__main__":
    SALIDA.mkdir(parents=True, exist_ok=True)
    for nombre, fabrica in ICONOS.items():
        guardar(nombre, fabrica())
        print("OK", nombre)
    guardar_flecha()
    print("OK flecha")
