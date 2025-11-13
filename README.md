# Proyecto: kivy-hello

Ejemplo mínimo con **Kivy**, un framework multiplataforma para crear interfaces
que funcionan en Windows, macOS, Linux, Android e iOS.

> Nota: para Android/iOS se usa normalmente **buildozer** u otras herramientas
> específicas. Aquí solo dejamos el ejemplo base para escritorio.

## Requisitos

- Python 3.10+
- Kivy

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate  # Windows

pip install "kivy[base]" kivy_examples
```

(En algunas plataformas puede requerir dependencias de sistema adicionales,
ver la documentación oficial de Kivy).

## Cómo ejecutar

```bash
python main.py
```

Verás una ventana con un texto y un botón. Al pulsar el botón, cambia el texto.

## Idea para móvil (Android)

- Instalar `buildozer` y seguir la guía oficial de Kivy para generar un `.apk`:
  - Crear archivo `buildozer.spec`
  - Ejecutar `buildozer android debug`
