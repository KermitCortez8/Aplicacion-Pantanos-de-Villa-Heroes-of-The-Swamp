"""Punto de entrada para jugar, servir la web o generar los HTML portátiles."""

import argparse


def create_app():
    """Permite usar flask run sin cargar Flask al iniciar el escritorio."""
    from pantano.web import create_app as build_web_app

    return build_web_app()


def main():
    parser = argparse.ArgumentParser(description="Héroes del Pantano")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--escritorio", action="store_true", help="Abrir la ventana de Pygame")
    modes.add_argument("--exportar", action="store_true", help="Crear Inicio.html y Jugar.html en dist/")
    args = parser.parse_args()

    if args.escritorio:
        from pantano.desktop.window import main as play

        play()
    elif args.exportar:
        from pantano.web.export import DIST, export_site

        export_site()
        print(f"Abre {DIST / 'Inicio.html'} para jugar sin conexión.")
    else:
        create_app().run()


if __name__ == "__main__":
    main()
