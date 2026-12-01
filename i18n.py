"""Перевод интерфейса RU/EN без изменения пользовательских данных."""
import re
from PySide6.QtWidgets import (QWidget, QLabel, QPushButton, QToolButton, QCheckBox,
                               QComboBox, QTabWidget, QMenu, QToolBar, QGroupBox, QLineEdit, QTabBar,
                               QAbstractSpinBox, QAbstractButton, QTextEdit, QPlainTextEdit)
from PySide6.QtGui import QAction
from PySide6.QtCore import (QObject, QEvent, QTimer, QTranslator, QLibraryInfo,
                            QLocale)
from PySide6.QtWidgets import QApplication, QDialog, QMenuBar, QFileDialog

from common import S

# каноническая строка интерфейса (RU) -> английский вариант
T = {
    "Главная": "Home", "Библиотека": "Library", "Книга": "Book", "Файл": "File",
    "книга": "book", "книги": "books", "книг": "books", "прочитано": "read",
    "в библиотеке · прогресс чтения": "in the library · reading progress",
    "Вид": "View", "Справка": "Help", "Открыть": "Open", "Открыть файл…": "Open file…",
    "Открыть файл": "Open file", "Поиск по библиотеке…": "Search the library…",
    "Новые": "Newest", "Настройки": "Settings", "Все вкладки": "All tabs",
    "★ Избранное": "★ Favorites", "Горячие клавиши": "Keyboard shortcuts",
    "О программе": "About", "Выход": "Quit", "Сетка / Список": "Grid / List",
    "Дерево": "Tree", "Дерево библиотеки": "Library tree", "Обложки": "Covers",
    "Сканировать": "Scan", "Папки": "Folders", "Выбрать папку библиотеки…": "Choose library folder…",
    "Добавить папку…": "Add folder…", "Догрузить обложки": "Fetch covers",
    "Все заметки…": "All notes…", "Все заметки": "All notes", "Свойства файла…": "File properties…",
    "Резервная копия…": "Backup…", "Восстановить из копии…": "Restore from backup…",
    "Искать по всем книгам…": "Search all books…", "Случайная книга": "Random book",
    "Обновить из репозитория…": "Update from repository…", "Поделиться": "Share",
    "Книгой (ссылка на файл)": "Book (file link)", "Страницей (ссылка с позицией)": "Page (position link)",
    "Снимком страницы": "Page screenshot", "Печать": "Print", "Всю книгу…": "Whole book…",
    "Текущую страницу/главу…": "Current page/chapter…", "Информация о книге": "Book information",
    "Таймер сна: 15 мин": "Sleep timer: 15 min", "Таймер сна: 30 мин": "Sleep timer: 30 min",
    "Таймер сна: 60 мин": "Sleep timer: 60 min", "Таймер сна: выкл": "Sleep timer: off",
    "Таймер чтения: старт/стоп": "Reading timer: start/stop",
    "Сохранить настройки для этой книги": "Save settings for this book",
    "Сбросить настройки книги": "Reset book settings", "Экспорт заметок…": "Export notes…",
    "Параметры": "Preferences", "Предыдущая глава": "Previous chapter",
    "Следующая глава": "Next chapter", "Содержание": "Contents", "Поиск": "Search",
    "Предыдущее совпадение": "Previous match", "Следующее совпадение": "Next match",
    "Закладка": "Bookmark", "Заметки": "Notes", "Озвучка": "Read aloud",
    "Автопрокрутка": "Autoscroll", "Авто": "Auto", "Тема": "Theme",
    "Полный экран": "Full screen", "Фокус-режим": "Focus mode", "Фокус": "Focus",
    "Сброс": "Reset", "Копировать": "Copy", "Выделить цветом": "Highlight color",
    "Выделить с заметкой…": "Highlight with note…", "Найти в словаре": "Look up",
    "Перевести в браузере": "Translate in browser", "Читать вслух отсюда": "Read aloud from here",
    "Заметка к странице…": "Note on page…", "Поиск в книге": "Find in book",
    "Выделить всё и скопировать": "Select all and copy", "Копировать страницу": "Copy page",
    "Продолжить чтение": "Continue reading", "Продолжить →": "Continue →",
    "Статистика": "Statistics", "Всего книг": "Total books", "Прочитано": "Finished",
    "Читаю сейчас": "Reading now", "Время чтения": "Reading time", "Страниц": "Pages",
    "Серия дней": "Day streak", "Закладки": "Bookmarks", "Заметки": "Notes",
    "Активность чтения · 90 дней": "Reading activity · 90 days",
    "Цитата дня · случайная из ваших заметок": "Quote of the day · from your notes",
    "Поделиться": "Share", "Открыть файл…": "Open file…",
    "Перейти в библиотеку": "Go to library", "Нет данных за период": "No data for this period",
    "Все книги": "All books", "Читаю": "Reading", "Прочитано": "Finished",
    "Планирую": "Planned", "Непрочитанные": "Unread", "Избранное": "Favorites",
    "Недавние": "Recent", "Презентации": "Presentations", "Метки": "Tags",
    "Коллекции": "Collections", "Умные коллекции": "Smart collections", "Авторы": "Authors",
    "Серии": "Series", "Форматы": "Formats", "Папки": "Folders",
    "Нет книг": "No books", "Добавить файл через «Файл → Открыть файл…»": "Add a file via File → Open file…",
    "или перетащите книгу прямо в окно": "or drag a book into the window",
    "Книг:": "Books:", "Светлая": "Light", "Тёмная": "Dark",
    "Чтение": "Reading", "PDF и сканы": "PDF & scans", "Управление": "Controls",
    "Сервисы": "Services", "Библиотека": "Library",
    "Шрифт": "Font", "Кегль, pt": "Size, pt", "Полужирный": "Bold",
    "Межстрочный, %": "Line spacing, %", "Абзацный отступ": "Indent",
    "Отступ между абзацами": "Paragraph spacing", "Выключка": "Alignment",
    "Поля": "Margins", "Колонок": "Columns", "Режим": "Mode",
    "Яркость": "Brightness", "Мягкие переносы (текстовые книги)": "Soft hyphens (text books)",
    "Office: точный вид через PDF (1:1)": "Office: exact PDF rendering (1:1)",
    "Хранить кэш PDF, дней": "Keep PDF cache, days", "Лимит кэша PDF, МБ": "PDF cache limit, MB",
    "Подгонка": "Fit", "Масштаб": "Zoom", "Зазор": "Gap", "Резкость": "Sharpness",
    "Скан": "Scan", "Обрезать поля": "Crop margins", "Ночь": "Night",
    "Инверсия в ночи": "Invert at night", "По ширине": "Fit width",
    "По странице": "Fit page", "Своя": "Custom", "Обычная": "Normal",
    "Высокая": "High", "Максимум": "Maximum", "Страницы": "Pages", "Свиток": "Scroll",
    "Название": "Title", "Автор": "Author", "Серия": "Series", "Номер": "No.",
    "Язык": "Language", "Жанры": "Genres", "Голос TTS": "TTS voice",
    "Скорость": "Rate", "Тон": "Pitch", "Громкость": "Volume",
    "Автоперелистывание при озвучке": "Auto page turn while speaking",
    "Папки словарей StarDict": "StarDict folders", "WebDAV URL": "WebDAV URL",
    "WebDAV пользователь": "WebDAV user", "WebDAV пароль": "WebDAV password",
    "Синхронизировать при закрытии": "Sync on close", "URL релизов (GitHub API)": "Release URL (GitHub API)",
    "Проверять обновления при запуске": "Check updates on startup",
    "Показывать сетевые функции": "Show network features",
    "URL git-репозитория для автообновления": "Git repository URL for auto-update",
    "Обновляться из репозитория при запуске": "Update from repository on startup",
    "Папки сканирования": "Scan folders", "Сканировать при запуске": "Scan on startup",
    "Запоминать настройки для каждой книги": "Remember settings per book",
    "Тема чтения": "Reading theme", "Акцентный цвет": "Accent color",
    "Тап-зоны": "Tap zones", "Колесо листает страницы": "Wheel turns pages",
    "Горизонтальный свайп листает страницы": "Horizontal swipe turns pages",
    "Скорость автопрокрутки": "Autoscroll speed", "Панель настройки при открытии": "Tuning panel on open",
    "Цель чтения не задана — F7 → Сервисы": "No reading goal — F7 → Services",
    "Язык интерфейса": "Interface language", "Русский": "Russian",
    "Здесь появятся недавно открытые книги": "Recently opened books will appear here",
    "Подготовка точного вида (PDF)…": "Preparing exact view (PDF)…", "Отмена": "Cancel",
    "Ошибка открытия": "Open error", "Нет файла": "File unavailable",
    "Обновления": "Updates", "Доступна версия": "Version available",
    "Удалить": "Delete", "Удалить заметку": "Delete note",
    "Удалить выбранную заметку?": "Delete the selected note?",
    "Введите текст заметки": "Enter note text", "Заметка сохранена": "Note saved",
    "Цитата скопирована": "Quote copied", "Ссылка скопирована": "Link copied",
    "Ссылка на страницу скопирована": "Page link copied",
    "Снимок страницы скопирован": "Page screenshot copied",
    "Таймер чтения запущен": "Reading timer started", "Таймер чтения остановлен": "Reading timer stopped",
    "Перерыв — отдохните": "Break — take a rest", "Пора читать": "Time to read",
    "Отправлено на печать": "Sent to printer", "Приложение обновлено": "Application updated",
    "Обновлений нет": "No updates", "Перезапустить приложение?": "Restart the application?",
    # --- настройки и диалоги ---
    "Настройки приложения": "Application settings", "Свойства файла": "File properties",
    "Формат": "Format", "Путь": "Path", "Папка": "Folder", "Имя файла": "File name",
    "Размер в библиотеке": "Size in library", "Добавлен в библиотеку": "Added to library",
    "Статус": "Status", "Прогресс": "Progress", "Общие": "General", "Метаданные": "Metadata",
    "Открыть папку": "Open folder", "Копировать путь": "Copy path", "Закрыть": "Close",
    "О книге": "About book", "Сведения о книге": "Book details", "Аннотация": "Annotation",
    "Аннотация:": "Annotation:", "Новая метка…": "New tag…",
    "Загрузить свою обложку…": "Upload custom cover…", "Сохранить": "Save",
    "Метка": "Tag", "Название метки": "Tag name", "Название метки:": "Tag name:",
    "Обложка книги": "Book cover",
    "Изображения (*.png *.jpg *.jpeg *.webp)": "Images (*.png *.jpg *.jpeg *.webp)",
    "Статистика чтения": "Reading statistics", "Нажми на день, чтобы увидеть детали": "Click a day for details",
    "OPDS-каталоги": "OPDS catalogs", "Каталоги OPDS": "OPDS catalogs",
    "Добавить каталог…": "Add catalog…", "Выбери каталог": "Choose a catalog",
    "Скачать в библиотеку": "Download to library", "Название каталога:": "Catalog name:",
    "URL фида (Atom):": "Feed URL (Atom):",
    "Поиск по заметкам, цитатам и книгам…": "Search notes, quotes and books…",
    "Главный экран": "Home screen", "Ваши книги и прогресс чтения": "Your books and reading progress",
    "Уведомление": "Notification", "Умная коллекция": "Smart collection",
    "Правило умной коллекции": "Smart collection rule", "Любой": "Any", "Любая": "Any",
    "Только избранное": "Favorites only", " дней": " days", "Команды": "Commands",
    "Палитра команд": "Command palette", "Книга или команда…": "Book or command…",
    "База данных была повреждена и пересоздана": "Database was corrupted and recreated",
    "Поиск по библиотеке": "Library search", "Навигация по библиотеке": "Library navigation",
    "Книги библиотеки": "Library books", "Вкладки книг": "Book tabs",
    "Новая коллекция…": "New collection…", "Новая умная коллекция…": "New smart collection…",
    "Коллекция": "Collection", "Название коллекции": "Collection name",
    "Папка с книгами (сканировать со вложенными)": "Books folder (scan subfolders)",
    "Добавить папку с книгами": "Add books folder", "Открыть книги": "Open books",
    "Глобальный поиск по книгам": "Global book search", "Фраза во всех книгах…": "Phrase in all books…",
    "Поисковая фраза": "Search phrase", "Результаты поиска": "Search results",
    "Введите минимум 2 символа": "Enter at least 2 characters", "Поиск по всем книгам": "Search all books",
    "Закрыть вкладку": "Close tab", "В коллекцию": "Add to collection", "Новая…": "New…",
    "Сбросить прогресс": "Reset progress", "Убрать из библиотеки": "Remove from library",
    "Удалить файлы…": "Delete files…", "Доступна версия: ": "Version available: ",
    "Резервная копия": "Backup", "Готово": "Done", "Копия сохранена.": "Backup saved.",
    "Восстановить": "Restore", "Восстановлено. Перезапустите LightRead.": "Restored. Restart LightRead.",
    "Текущие библиотека и настройки будут заменены из копии. Продолжить?":
        "The current library and settings will be replaced from the backup. Continue?",

    "ЧИТАЮ": "READING", "ПРОЧИТАНО": "FINISHED", "ПЛАН": "PLANNED",
    "Зазор колонок": "Column gap", "Масштаб, %": "Zoom, %", "Обрезать поля скана": "Crop scan margins",
    "Инверсия в тёмной теме": "Invert in dark theme", "Зазор между страницами": "Page gap",
    "Тень страницы": "Page shadow", "Резкость рендера": "Render sharpness",
    "Менять тему по времени суток": "Auto theme by time of day", "Светлая с часа": "Light from hour",
    "Тёмная с часа": "Dark from hour", "Таймер чтения, мин": "Reading timer, min",
    "Перерыв, мин": "Break, min", "Панель библиотеки при чтении": "Library toolbar while reading",
    "Файл на диске": "File on disk", "Недоступен": "Unavailable", "Размер на диске": "Size on disk",
    "Создан": "Created", "Изменён": "Modified", "Последний доступ": "Last accessed",
    "Заголовок": "Title", "Номер в серии": "Series number", "Не удалось прочитать": "Failed to read",
    "<b>Формат:</b> ": "<b>Format:</b> ", "<br><b>Прогресс:</b> ": "<br><b>Progress:</b> ",
    "%<br><b>Чтение:</b> ": "%<br><b>Reading:</b> ", "<br><b>Путь:</b> ": "<br><b>Path:</b> ",
    "Статус:": "Status:", "Коллекции:": "Collections:", "Метки:": "Tags:",
    "<h3>Статистика чтения</h3>": "<h3>Reading statistics</h3>", "Период:": "Period:",
    "7 дней": "7 days", "30 дней": "30 days", "90 дней": "90 days",
    "Цель, мин/день:": "Goal, min/day:", "Каталоги:": "Catalogs:",
    "У книги нет ссылки на скачивание": "Book has no download link", "Без названия": "Untitled",
    "Не начата": "Not started", " — библиотека": " — library", "Недавно читал": "Recently read",
    "Размер": "Size", "OPDS-каталоги…": "OPDS catalogs…",
    "Синхронизация: отправить": "Sync: upload", "Синхронизация: получить": "Sync: download",
    "Проверить обновления…": "Check for updates…", "Все книги (": "All books (",
    "Презентации (": "Presentations (", "Изменить правило…": "Edit rule…",
    "Удалить правило": "Delete rule", "Удалить коллекцию": "Delete collection",
    "Удалить метку": "Delete tag", "Книг: ": "Books: ", "Добро пожаловать": "Welcome",
    "Библиотека пуста. Выбрать папку с книгами?": "Library is empty. Choose a books folder?",
    "Папка библиотеки: ": "Library folder: ",
    "Эта папка уже есть в библиотеке": "This folder is already in the library",
    "Сканирование завершено: +": "Scan complete: +", "Обложки: ": "Covers: ",
    "Книги (": "Books (", ");;Все файлы (*)": ");;All files (*)",
    "Ищу по всем книгам…": "Searching all books…", "⌂ Главная": "⌂ Home",
    "Читать": "Read", "Информация…": "Info…", "В избранное": "Add to favorites",
    "Обновить обложку": "Refresh cover", "Показать в папке": "Show in folder",
    "Удалить файл с диска?": "Delete file from disk?", "Обновление": "Update",
    "Укажи WebDAV URL в настройках": "Set WebDAV URL in settings",
    "Синхронизация: данные получены": "Sync: data received",
    "Не указан URL репозитория": "Repository URL not specified",
    "Папка приложения не является git-репозиторием": "App folder is not a git repository",
    "Есть локальные изменения — обновление пропущено": "Local changes present — update skipped",
    "Не удалось получить обновления из репозитория": "Could not fetch updates from repository",
    "Автор не указан": "Unknown author", "Открыт для записи": "Open for writing",
    "Идентификатор": "Identifier", "Путь скопирован": "Path copied",
    "Всего времени: <b>": "Total time: <b>", "</b> · Страниц: <b>": "</b> · Pages: <b>",
    "</b> · Серия дней: <b>": "</b> · Day streak: <b>", "(без названия)": "(untitled)",
    "Скачано: ": "Downloaded: ", "Цель на сегодня: ": "Today's goal: ",
    ". Копия: ": ". Copy: ",
    "Удалено книг без файла: ": "Removed books with missing files: ",
    "Открывать книги по умолчанию…": "Open books by default…",
    "Доступно только в Windows.": "Windows only.",
    "Вернуть прежние ассоциации файлов?": "Restore previous file associations?",
    "Сделать LightRead приложением по умолчанию для форматов: ":
        "Make LightRead the default app for formats: ",
    "(только для текущего пользователя)": "(current user only)",
    "Не удалось изменить ассоциации: ": "Could not change associations: ",
    "Ассоциации сняты.": "Associations removed.",
    "Ассоциации установлены. Если Windows оставит другую программу, "
    "выберите LightRead через «Открыть с помощью».":
        "Associations set. If Windows keeps another app, choose LightRead via “Open with”.",
    "Озвучка: вкл/выкл": "Read aloud: on/off", "Следующая страница": "Next page",
    "Удалить ": "Delete ", " файлов с диска?": " files from disk?",
    "Удалить коллекцию?": "Delete the collection?", "Удалить метку?": "Delete the tag?",
    "Удалить правило?": "Delete the rule?",
    "Укажи URL релизов в настройках": "Set release URL in settings",
    "Не удалось проверить: ": "Check failed: ", "Синхронизация: данные отправлены": "Sync: data sent",
    "Не удалось обновить: ": "Update failed: ", "да": "yes", "нет": "no",
    "Самый продуктивный день: <b>": "Most productive day: <b>", "цель выполнена": "goal reached",
    " · есть следующая страница": " · next page available", "Ошибка каталога: ": "Catalog error: ",
    "Ошибка скачивания: ": "Download error: ",
    "</b><br>Читалка на Qt6.<br>Данные: ": "</b><br>Reader on Qt6.<br>Data: ",
    "Обложки готовы": "Covers ready", "Не удалось открыть": "Could not open",
    " · гл. ": " · ch. ", "Найдено: ": "Found: ", "Доступна версия ": "Version available ",
    "Ошибка синхронизации: ": "Sync error: ", "до цели ": "to goal ",
    "Скан: ": "Scan: ", "Выбрано книг: ": "Books selected: ",
    # --- окно чтения ---
    "Ссылка на книгу скопирована": "Book link copied", "Снимок страницы в буфере": "Page screenshot in clipboard",
    "Настройка": "Settings", "Навигация": "Navigation", "Оглавление книги": "Book contents",
    "Заметки книги": "Book notes", "Редактор заметки": "Note editor", "Текст заметки…": "Note text…",
    "Новая": "New", "Текст в книге…": "Text in book…", "Поиск по книге": "Find in book",
    "0 совп.": "0 matches", "Слово…": "Word…", "Словарь": "Dictionary",
    "Озвучка не активна": "Read aloud is not active", "Настройка рендера": "Render settings",
    "Переименовать…": "Rename…", "Удалить закладку": "Delete bookmark", "Название:": "Name:",
    "Изменить заметку…": "Edit note…", "Экспорт всех…": "Export all…",
    "Введите заметку и нажми «Сохранить»": "Enter a note and press Save",
    "Экспорт заметок": "Export notes",
    "Markdown (*.md);;Текст (*.txt);;HTML (*.html);;JSON (*.json)": "Markdown (*.md);;Text (*.txt);;HTML (*.html);;JSON (*.json)",
    "Закладка добавлена": "Bookmark added", "Поиск…": "Search…",
    "Совпадений нет: у скана может отсутствовать текстовый слой": "No matches: the scan may have no text layer",
    "Движок TTS недоступен.": "TTS engine unavailable.",
    "Настройки сохранены для этой книги": "Settings saved for this book",
    "Кегль": "Size", "Интерлиньяж": "Line spacing", "Отступ": "Indent", "Колонки": "Columns",
    "◀ совп": "◀ match", "совп ▶": "match ▶", "Сейчас читает:": "Now reading:", "Далее:": "Next:",
    "стр.": "p.", "гл.": "ch.", "Экспорт": "Export", "Заметок пока нет.": "No notes yet.",
    "чтение": "reading", "перерыв": "break", "Стр. ": "P. ", "Заметка": "Note",
    "Комментарий:": "Comment:", " совп.": " matches",
    "Словари не найдены или слово отсутствует.<br><a href='https://ru.wiktionary.org/wiki/": "No dictionaries found or word missing.<br><a href='https://ru.wiktionary.org/wiki/",
    "'>Викисловарь</a> · <a href='https://translate.google.com/?text=": "'>Wiktionary</a> · <a href='https://translate.google.com/?text=",
    "'>Перевод</a><br><br><i>Папка со словарями StarDict: F7 → Сервисы.</i>": "'>Translate</a><br><br><i>StarDict folder: F7 → Services.</i>",
    "Настройки: ": "Settings: ", ", гл. ": ", ch. ", "  гл.": "  ch.", "стр. ": "p. ",
    "гл. ": "ch. ", "Оглавление: ": "Contents: ", "Таймер сна: ": "Sleep timer: ",
    " мин": " min", "Кегль: ": "Size: ", "Тема: ": "Theme: ", "Сохранено: ": "Saved: ",
    "</h3><p>Автор: ": "</h3><p>Author: ", "<br>Серия: ": "<br>Series: ",
    "<br>Формат: ": "<br>Format: ", "<br>Прогресс: ": "<br>Progress: ",
    "%<br>Время чтения: ": "%<br>Reading time: ", "<br>Файл: ": "<br>File: ",
    "Автор: ": "Author: ", "Серия: ": "Series: ", "Формат: ": "Format: ",
    "Прогресс: ": "Progress: ", "Время чтения: ": "Reading time: ", "Файл: ": "File: ",
    "· гл.": "· ch.", "  гл.": "  ch.", "Часть ": "Part ",
    # --- подписи форм (с двоеточием) ---
    "Название:": "Title:", "Автор:": "Author:", "Серия:": "Series:",
    "Номер в серии:": "Series number:", "Язык:": "Language:", "Жанры:": "Genres:",
    "Статус:": "Status:", "Метка:": "Tag:", "Избранное:": "Favorites:",
    "Добавлено за:": "Added within:", "Прогресс от:": "Progress from:",
    "Прогресс до:": "Progress to:", "Формат:": "Format:", "Авторы:": "Authors:",
    "Заголовок:": "Title:", "Время чтения:": "Reading time:",
    "Добавлен в библиотеку:": "Added to library:", "Идентификатор:": "Identifier:",
    "Изменён:": "Modified:", "Имя файла:": "File name:", "Открыт для записи:": "Writable:",
    "Папка:": "Folder:", "Последний доступ:": "Last accessed:", "Прогресс:": "Progress:",
    "Путь:": "Path:", "Размер в библиотеке:": "Size in library:",
    "Размер на диске:": "Size on disk:", "Создан:": "Created:",
    "Файл на диске:": "File on disk:", "Метаданные:": "Metadata:",
    "Недоступен": "Unavailable",
    # --- варианты выбора ---
    "По левому краю": "Left", "Страницами": "Paged", "Прокрутка": "Scroll",
    "Вручную": "Custom", "Индиго": "Indigo", "Бирюзовый": "Teal",
    "Фиолетовый": "Violet", "Янтарный": "Amber", "Английский": "English",
    # --- пустые состояния и подписи без многоточия ---
    "Пока нет книг": "No books yet",
    "Добавьте файл через «Файл → Открыть файл…»": "Add a file via File → Open file…",
    "Ничего не найдено по запросу": "Nothing found for the query",
    "Измените запрос или очистите поиск": "Change the query or clear the search",
    "Под это правило пока нет книг": "No books match this rule yet",
    "Измените условия умной коллекции": "Change the smart collection conditions",
    "Здесь пока нет книг": "No books here yet",
    "Добавьте книги или выберите другой фильтр": "Add books or choose another filter",
    "Всю книгу": "Whole book", "Текущую страницу/главу": "Current page/chapter",
    "Выбрать папку библиотеки": "Choose library folder", "Добавить папку": "Add folder",
    "Искать по всем книгам": "Search all books",
    "Обновить из репозитория": "Update from repository",
    "Восстановить из копии": "Restore from backup",
    "Ничего не найдено": "Nothing found",
    "Плавающее": "Floating", "Прокрутить влево": "Scroll left",
    "Прокрутить вправо": "Scroll right",
    "Начало": "Beginning", "Примечания": "Notes", "Комментарии": "Comments",
    "Заметки: ": "Notes: ", "Оглавление: ": "Contents: ",
    # --- ошибки форматов ---
    "EPUB без spine": "EPUB has no spine",
    "В ZIP нет .fb2": "No .fb2 in the ZIP",
    "Не MOBI": "Not MOBI",
    "HUFF/CDIC (AZW3): установите пакет 'mobi' (pip install mobi)":
        "HUFF/CDIC (AZW3): install the 'mobi' package (pip install mobi)",
    "Сжатие ": "Compression ", " не поддержано (возможно DRM)": " is not supported (possibly DRM)",
    "DOC: не удалось извлечь текст. Установите LibreOffice/antiword или пересохраните файл в .docx":
        "DOC: could not extract text. Install LibreOffice/antiword or save the file as .docx",
    "Для .CHM нужен 7z (p7zip-full)": "7z (p7zip-full) is required for .CHM",
    "В архиве нет изображений": "No images in the archive",
    "PDF не открыт (повреждён или защищён паролем)":
        "PDF could not be opened (damaged or password-protected)",
    "Для DJVU нужен DjVuLibre (ddjvu)": "DjVuLibre (ddjvu) is required for DJVU",
    "Файл не найден": "File not found",
    "Формат ": "Format ", " не поддержан": " is not supported",
    "PPT/PPS: не удалось извлечь текст. Установите PowerPoint/LibreOffice или пересохраните файл в .pptx":
        "PPT/PPS: could not extract text. Install PowerPoint/LibreOffice or save the file as .pptx",
    "CHM: нужен 7-Zip (на Windows достаточно штатного hh.exe)":
        "CHM: 7-Zip is required (Windows' built-in hh.exe is enough)",
    "CHM: не найдено HTML-содержимое": "CHM: no HTML content found",
    "DOC: не удалось извлечь текст. Установите Word/LibreOffice/antiword или пересохраните файл в .docx":
        "DOC: could not extract text. Install Word/LibreOffice/antiword or save the file as .docx",
    "CBR/CB7/CBT: нужен 7-Zip": "CBR/CB7/CBT: 7-Zip is required",
    "FB3: не найдено тело книги": "FB3: book body not found",
    "Архив: нужен 7-Zip (или UnRAR)": "Archive: 7-Zip (or UnRAR) is required",
    "В архиве не найдено книг": "No books found in the archive",
    "Пока нет книг\n\nДобавьте файл через «Файл → Открыть файл…»\n"
    "или перетащите книгу прямо в окно":
        "No books yet\n\nAdd a file via File → Open file…\nor drag a book into the window",
}


_T_REV = {}
for _ru, _en in T.items():
    _T_REV.setdefault(_en, _ru)

# «Подпись  (Ctrl+X)»: подсказка = переведённая подпись + сочетание клавиш.
_SUFFIX = re.compile(r"^(.*?)(  \([^)]*\))$", re.S)
_PART_RU = re.compile(r"^Часть (\d+)$")
_PART_EN = re.compile(r"^Part (\d+)$")
_NUM_RU = re.compile(r"^(Глава|Раздел|Слайд) (\d+)$")
_NUM_EN = re.compile(r"^(Chapter|Section|Slide) (\d+)$")
_NUM_MAP = {"Глава": "Chapter", "Раздел": "Section", "Слайд": "Slide"}
_NUM_REV = {v: k for k, v in _NUM_MAP.items()}


def _lookup(text):
    """Перевод строки с учётом подсказок, многоточий и авто-глав «Часть N»."""
    if not isinstance(text, str) or not text:
        return text
    if text in T:
        return T[text]
    if text.endswith(" — библиотека"):
        return text[:-len(" — библиотека")] + " — library"
    m = _SUFFIX.match(text)
    if m and m.group(1) in T:
        return T[m.group(1)] + m.group(2)
    m = _PART_RU.match(text)
    if m:
        return f"Part {m.group(1)}"
    m = _NUM_RU.match(text)
    if m:
        return f"{_NUM_MAP[m.group(1)]} {m.group(2)}"
    if text.endswith("…"):
        base = text[:-1].rstrip()
        if base in T:
            return T[base] + "…"
    elif text + "…" in T:
        return T[text + "…"]
    return text


def _reverse(text):
    """Обратный перевод: показанная английская строка -> каноническая русская."""
    if not isinstance(text, str) or not text:
        return text
    if text in _T_REV:
        return _T_REV[text]
    if text.endswith(" — library"):
        return text[:-len(" — library")] + " — библиотека"
    m = _SUFFIX.match(text)
    if m and m.group(1) in _T_REV:
        return _T_REV[m.group(1)] + m.group(2)
    m = _PART_EN.match(text)
    if m:
        return f"Часть {m.group(1)}"
    m = _NUM_EN.match(text)
    if m:
        return f"{_NUM_REV[m.group(1)]} {m.group(2)}"
    if text.endswith("…"):
        base = text[:-1].rstrip()
        if base in _T_REV:
            return _T_REV[base] + "…"
    elif text + "…" in _T_REV:
        return _T_REV[text + "…"]
    return text


def _canonical(text):
    """Если текст уже показан по-английски, вернуть исходную русскую строку."""
    return _reverse(text)


def ui_text(text):
    if S.get("language", "ru") == "ru":
        # авто-главы могут быть созданы в английском режиме — возвращаем канон
        if isinstance(text, str) and (_PART_EN.match(text) or _NUM_EN.match(text)):
            return _reverse(text)
        return text
    return _lookup(text)


def _translate(obj, getter, setter, prop="_lr_text"):
    # данные, которые меняются во время работы (TTS, счётчик совпадений), не кэшируем:
    # переводим только текущий текст, не сохраняя его как «исходный»
    if obj.property("_lr_dynamic"):
        text = getter()
        if not isinstance(text, str) or not text:
            return
        ru = S.get("language", "ru") == "ru"
        converted = _canonical(text) if ru else _lookup(text)
        if converted != text:
            blocked = obj.signalsBlocked()
            obj.blockSignals(True)
            try:
                setter(converted)
            finally:
                obj.blockSignals(blocked)
        return
    original = obj.property(prop)
    if original is None:
        original = _canonical(getter())
        obj.setProperty(prop, original)
    if not isinstance(original, str):
        return
    # сам перевод не должен вызывать логику виджета (например, запись настройки)
    blocked = obj.signalsBlocked()
    obj.blockSignals(True)
    try:
        setter(original if S.get("language", "ru") == "ru" else _lookup(original))
    finally:
        obj.blockSignals(blocked)


class _DialogLanguageFilter(QObject):
    """Переводит диалоги и меню, открываемые уже после запуска приложения."""

    def eventFilter(self, obj, ev):
        if ev.type() == QEvent.Show and isinstance(obj, (QDialog, QMenu)):
            if not obj.property("_lr_dialog_done"):
                obj.setProperty("_lr_dialog_done", True)
                apply_language(obj)
        return False


_lang_filter = None


_qt_translator = None
_qt_overlay = None
_qt_translator_lang = None

# Строки, которые на Windows приходят из темы платформы мимо qtbase_ru.
_QT_EXTRA_RU = {
    "&Look in:": "&Папка:", "Look in:": "Папка:",
    "Files of &type:": "Тип файлов:", "Files of type:": "Тип файлов:",
    "File &name:": "&Имя файла:", "File name:": "Имя файла:",
    "&Open": "&Открыть", "Open": "Открыть",
    "&Cancel": "&Отмена", "Cancel": "Отмена",
}


class _ExtraQtTranslator(QTranslator):
    """Переводит оставшиеся английские строки Qt, которых нет в qtbase_ru."""

    def translate(self, context, source, disambiguation=None, n=-1):
        # None (а не "") означает «перевода нет» и Qt идёт к следующему словарю
        return _QT_EXTRA_RU.get(source)


def install_qt_translator():
    """Подключаем штатный перевод Qt (кнопки диалогов, контекстные меню, файловый диалог)."""
    global _qt_translator, _qt_overlay, _qt_translator_lang
    app = QApplication.instance()
    if app is None:
        return
    lang = S.get("language", "ru")
    if _qt_translator_lang == lang:
        return
    for tr in (_qt_overlay, _qt_translator):
        if tr is not None:
            app.removeTranslator(tr)
    _qt_overlay = _qt_translator = None
    if lang == "ru":
        tr = QTranslator(app)
        path = QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)
        if tr.load("qtbase_ru", path):
            app.installTranslator(tr)
            _qt_translator = tr
        overlay = _ExtraQtTranslator(app)
        app.installTranslator(overlay)
        _qt_overlay = overlay
    _qt_translator_lang = lang


def file_dialog_options():
    """Родной диалог ОС — только если язык ОС совпадает с языком интерфейса."""
    os_lang = QLocale.system().language()
    lang = S.get("language", "ru")
    if (lang == "ru" and os_lang == QLocale.Language.Russian) or \
       (lang == "en" and os_lang == QLocale.Language.English):
        return QFileDialog.Options(0)
    return QFileDialog.DontUseNativeDialog


def _translate_tab_buttons(bar):
    try:
        for button in bar.findChildren(QAbstractButton):
            name = button.objectName()
            if name == "ScrollLeftButton":
                button.setAccessibleName(ui_text("Прокрутить влево"))
                continue
            if name == "ScrollRightButton":
                button.setAccessibleName(ui_text("Прокрутить вправо"))
                continue
            button.setToolTip(ui_text("Закрыть вкладку"))
            button.setAccessibleName(ui_text("Закрыть вкладку"))
    except RuntimeError:
        pass


def _translate_internal_buttons(root):
    """Служебные кнопки Qt (отделение/закрытие панели) тоже имеют подписи."""
    try:
        for button in root.findChildren(QAbstractButton):
            name = button.objectName()
            if name == "qt_dockwidget_floatbutton":
                button.setAccessibleName(ui_text("Плавающее"))
                button.setToolTip(ui_text("Плавающее"))
            elif name == "qt_dockwidget_closebutton":
                button.setAccessibleName(ui_text("Закрыть"))
                button.setToolTip(ui_text("Закрыть"))
    except RuntimeError:
        pass


def _ensure_filter():
    global _lang_filter
    app = QApplication.instance()
    if app is not None and _lang_filter is None:
        _lang_filter = _DialogLanguageFilter(app)
        app.installEventFilter(_lang_filter)


def apply_language(root):
    """Применить выбранный язык ко всем найденным строкам интерфейса."""
    if root is None:
        return
    install_qt_translator()
    _ensure_filter()
    widgets = [root] + list(root.findChildren(QWidget))
    ru = S.get("language", "ru") == "ru"
    for w in widgets:
        if isinstance(w, QLabel) and w.property("_lr_hotkeys"):
            # таблица горячих клавиш — две готовые локализации, не обычная строка
            from ui import HOTKEYS_RU, HOTKEYS_EN
            w.setText(HOTKEYS_RU if ru else HOTKEYS_EN)
            continue
        if isinstance(w, QLabel) or isinstance(w, (QPushButton, QToolButton, QCheckBox, QGroupBox)):
            _translate(w, w.text, w.setText)
        if isinstance(w, (QLineEdit, QTextEdit, QPlainTextEdit)):
            _translate(w, w.placeholderText, w.setPlaceholderText, "_lr_placeholder")
        _translate(w, w.windowTitle, w.setWindowTitle, "_lr_window_title")
        _translate(w, w.toolTip, w.setToolTip, "_lr_tip")
        if w.accessibleName():
            _translate(w, w.accessibleName, w.setAccessibleName, "_lr_accessible")
        if isinstance(w, QAbstractSpinBox):
            _translate(w, w.suffix, w.setSuffix, "_lr_suffix")
            _translate(w, w.prefix, w.setPrefix, "_lr_prefix")
        if isinstance(w, QComboBox) and not w.isEditable():
            original = w.property("_lr_items")
            if original is None:
                original = [_canonical(w.itemText(i)) for i in range(w.count())]
                w.setProperty("_lr_items", original)
            blocked = w.signalsBlocked(); w.blockSignals(True)
            try:
                for i, text in enumerate(original):
                    w.setItemText(i, text if ru else _lookup(text))
            finally:
                w.blockSignals(blocked)
        if isinstance(w, QTabWidget):
            original = w.property("_lr_tabs")
            if original is None or len(original) != w.count():
                original = list(original or [])
                original = [original[i] if i < len(original) else _canonical(w.tabText(i))
                            for i in range(w.count())]
                w.setProperty("_lr_tabs", original)
            blocked = w.signalsBlocked(); w.blockSignals(True)
            try:
                for i in range(w.count()):
                    tab_widget = w.widget(i)
                    canonical = tab_widget.property("_lr_tab_title") if tab_widget is not None else None
                    text = canonical if canonical is not None else original[i]
                    w.setTabText(i, text if ru else _lookup(text))
            finally:
                w.blockSignals(blocked)
        elif isinstance(w, QTabBar):
            original = w.property("_lr_tabs")
            if original is None or len(original) != w.count():
                original = list(original or [])
                original = [original[i] if i < len(original) else _canonical(w.tabText(i))
                            for i in range(w.count())]
                w.setProperty("_lr_tabs", original)
            blocked = w.signalsBlocked(); w.blockSignals(True)
            try:
                for i, text in enumerate(original):
                    w.setTabText(i, text if ru else _lookup(text))
            finally:
                w.blockSignals(blocked)
            # встроенные кнопки закрытия QTabBar приходят с английской подсказкой Qt
            _translate_tab_buttons(w)
            QTimer.singleShot(0, lambda bar=w: _translate_tab_buttons(bar))
    # у QMenu текст пункта в менюбаре привязан к заголовку меню — переводим его явно
    bars = root.findChildren(QMenuBar)
    if isinstance(root, QMenuBar):
        bars = [root] + bars
    elif hasattr(root, "menuBar"):
        try:
            bar = root.menuBar()
        except Exception:
            bar = None
        if bar is not None:
            bars = [bar] + bars
    for bar in bars:
        for action in bar.actions():
            menu = action.menu()
            if menu is not None:
                _translate(menu, menu.title, menu.setTitle, "_lr_menu_title")
    for action in root.findChildren(QAction):
        _translate(action, action.text, action.setText)
        _translate(action, action.toolTip, action.setToolTip, "_lr_tip")
    for menu in root.findChildren(QMenu):
        _translate(menu, menu.title, menu.setTitle, "_lr_menu_title")
    _translate_internal_buttons(root)


def apply_language_everywhere():
    """Применить язык ко всем открытым окнам, включая стандартные строки Qt."""
    from PySide6.QtWidgets import QApplication
    install_qt_translator()
    for top in QApplication.topLevelWidgets():
        apply_language(top)
