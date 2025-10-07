# Building Qt Resources

Qt resource files (`.qrc`) need to be compiled to Python modules before use.

## Compilation Command

```bash
# Using PySide6 tools (compatible with PyQt6)
pyside6-rcc resources/resources.qrc -o src/resources_rc.py
```

## When to Compile

Compile resources whenever you:
- Add new icons to `resources/icons/`
- Add new images to `resources/images/`
- Modify QSS files in `resources/styles/`
- Update `resources.qrc` file

## Usage in Code

```python
# Import the compiled resources module
import src.resources_rc

# Load QSS stylesheet
with open(":/styles/main.qss", "r") as f:
    app.setStyleSheet(f.read())
```

## Note

The compiled `resources_rc.py` file is auto-generated and should not be manually edited.
It's included in `.gitignore` to avoid committing generated code.
