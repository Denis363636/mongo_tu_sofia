"""
Генериране на техническа документация за Event Planner (на Български език)
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

def create_docs():
    doc = Document()
    
    # ==================== ЗАГЛАВНА СТРАНИЦА ====================
    doc.add_heading('Приложение Event Planner', 0)
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    subtitle = doc.add_paragraph('Техническа документация')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.runs[0].font.size = Pt(18)
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    info = doc.add_paragraph('Python GUI приложение с MongoDB база данни')
    info.alignment = WD_ALIGN_PARAGRAPH.CENTER
    info.runs[0].font.size = Pt(12)
    
    doc.add_paragraph()
    
    # Таблица с информация за проекта
    info_table = doc.add_table(rows=4, cols=2)
    info_table.style = 'Table Grid'
    info_data = [
        ('Фреймуърк:', 'PyQt6'),
        ('База данни:', 'MongoDB'),
        ('Език:', 'Python 3'),
        ('Архитектура:', 'MVC (Model-View-Controller)'),
    ]
    for i, (label, value) in enumerate(info_data):
        info_table.rows[i].cells[0].text = label
        info_table.rows[i].cells[1].text = value
    
    doc.add_page_break()
    
    # ==================== СЪДЪРЖАНИЕ ====================
    doc.add_heading('Съдържание', level=1)
    toc = [
        '1. Въведение',
        '2. Системни изисквания',
        '3. Архитектура на проекта',
        '4. Дизайн на базата данни',
        '5. Описание на модулите',
        '6. Дизайн на потребителският интерфейс',
        '7. Спецификация на функционалността',
        '8. Диаграма на потока от данни',
        '9. Ръководство за инсталация',
        '10. Ръководство за потребителя',
        '11. Заключение',
        '12. Източници',
    ]
    for item in toc:
        doc.add_paragraph(item)
    
    doc.add_page_break()
    
    # ==================== 1. ВЪВЕДЕНИЕ ====================
    doc.add_heading('1. Въведение', level=1)
    
    doc.add_heading('1.1 Преглед на проекта', level=2)
    doc.add_paragraph(
        'Event Planner е десктоп приложение, което помага на потребителите да създават, '
        'управляват и споделят събития. Изградено с Python и PyQt6 за графичния потребителски интерфейс, '
        'с MongoDB като база данни, приложението осигурява надеждно решение за управление на лични и групови събития.'
    )
    
    doc.add_heading('1.2 Цели', level=2)
    objectives = [
        'Осигури интуитивен GUI за управление на събития',
        'Поддръжка на регистрация и идентификация чрез имейл',
        'Поддържка на лични и групови събития',
        'Внеси автоматично споделяне на събития чрез покани',
        'Съхранявай данни перси��тентно използвайки MongoDB',
    ]
    for obj in objectives:
        doc.add_paragraph(obj, style='List Bullet')
    
    doc.add_heading('1.3 Обхват', level=2)
    doc.add_paragraph(
        'Приложението е проектирано за индивидуални потребители и малки екипи, '
        'които се нуждаят от координация на събития. Поддържа функции като създаване на събития, '
        'поканване на участници, приемане/отказ на покани и преглед на събития.'
    )
    
    # ==================== 2. СИСТЕМНИ ИЗИСКВАНИЯ ====================
    doc.add_heading('2. Системни изисквания', level=1)
    
    doc.add_heading('2.1 Хардуерни изисквания', level=2)
    hw = [
        'Процесор: Intel Core i3 или еквивалент',
        'RAM: минимум 4 GB',
        'Съхранение: 100 MB свободно дисково пространство',
        'Дисплей: резолюция 1024x768 или по-висока',
    ]
    for item in hw:
        doc.add_paragraph(item, style='List Bullet')
    
    doc.add_heading('2.2 Софтуерни изисквания', level=2)
    sw = [
        'Операционна система: Windows 10/11, Linux или macOS',
        'Python: Версия 3.8 или по-висока',
        'MongoDB: Версия 4.0 или по-висока',
        'Допълнително: MongoDB сървърът трябва да работи локално на порт 27017',
    ]
    for item in sw:
        doc.add_paragraph(item, style='List Bullet')
    
    doc.add_heading('2.3 Зависимости', level=2)
    doc.add_paragraph('Необходимите Python пакети са:')
    
    dep_table = doc.add_table(rows=4, cols=2)
    dep_table.style = 'Table Grid'
    deps = [
        ('Пакет', 'Версия'),
        ('PyQt6', '>= 6.0.0'),
        ('pymongo', '>= 4.0.0'),
        ('python-docx', '>= 0.8.11'),
    ]
    for i, (pkg, ver) in enumerate(deps):
        dep_table.rows[i].cells[0].text = pkg
        dep_table.rows[i].cells[1].text = ver
    
    # ==================== 3. АРХИТЕКТУРА ====================
    doc.add_heading('3. Архитектура на проекта', level=1)
    
    doc.add_heading('3.1 Архитектурен модел', level=2)
    doc.add_paragraph(
        'Приложението следва архитектурния модел Model-View-Controller (MVC):'
    )
    mvc = [
        'Model: Моделите на данни и repository класовете обработват логиката на данни',
        'View: Уиджетите на PyQt6 показват информация на потребителите',
        'Controller: Обработчиците на събития управляват взаимодействията с потребителя',
    ]
    for item in mvc:
        doc.add_paragraph(item, style='List Bullet')
    
    doc.add_heading('3.2 Структура на проекта', level=2)
    
    structure_table = doc.add_table(rows=13, cols=2)
    structure_table.style = 'Table Grid'
    structure_table.rows[0].cells[0].text = 'Файл'
    structure_table.rows[0].cells[1].text = 'Предназначение'
    
    structure = [
        ('main.py', 'Входна точка на приложението'),
        ('main_window.py', 'Главния прозорец с навигация'),
        ('login_window.py', 'Прозорци за вход и регистрация'),
        ('views.py', 'Изгледи за събития, покани и потребители'),
        ('dialogs.py', 'Функции за диалогови прозорци'),
        ('ui_base.py', 'UI компоненти'),
        ('models.py', 'Модели на данни'),
        ('repository.py', 'Операции с базата данни'),
        ('database.py', 'Връзка с MongoDB'),
        ('config.py', 'Конфигурационни константи'),
        ('requirements.txt', 'Зависимости на Python'),
        ('run.bat', 'Скрипт за стартиране'),
    ]
    
    for i, (file, purpose) in enumerate(structure, 1):
        structure_table.rows[i].cells[0].text = file
        structure_table.rows[i].cells[1].text = purpose
    
    # ==================== 4. ДИЗАЙН НА БАЗАТА ДАННИ ====================
    doc.add_heading('4. Дизайн на базата данни', level=1)
    
    doc.add_heading('4.1 Схема на базата данни', level=2)
    doc.add_paragraph('Приложението използва три MongoDB колекции:')
    
    doc.add_heading('4.1.1 Колекция users (потребители)', level=3)
    doc.add_paragraph('Име на колекцията: users')
    doc.add_paragraph('Полета:')
    user_fields = [
        '_id: ObjectId (Първичен ключ)',
        'name: String (Собствено име)',
        'surname: String (Фамилно име)',
        'email: String (Уникален, индексиран)',
        'created_at: DateTime',
    ]
    for field in user_fields:
        doc.add_paragraph('• ' + field)
    
    doc.add_heading('4.1.2 Колекция events (събития)', level=3)
    doc.add_paragraph('Име на колекцията: events')
    doc.add_paragraph('Полета:')
    event_fields = [
        '_id: ObjectId (Първичен ключ)',
        'title: String (Заглавиe)',
        'description: String (Описание)',
        'date: DateTime (Индексиран)',
        'creator_email: String (Индексиран)',
        'event_type: String (personal/group) (Индексиран)',
        'group_name: String (Опционално)',
        'participants: Array[String] (Индексиран)',
        'created_at: DateTime (Индексиран)',
    ]
    for field in event_fields:
        doc.add_paragraph('• ' + field)
    
    doc.add_heading('4.1.3 Колекция invitations (покани)', level=3)
    doc.add_paragraph('Име на колекцията: invitations')
    doc.add_paragraph('Полета:')
    inv_fields = [
        '_id: ObjectId (Първичен ключ)',
        'event_id: ObjectId (Индексиран)',
        'invite_email: String (Индексиран)',
        'status: String (pending/accepted/declined)',
        'created_at: DateTime',
    ]
    for field in inv_fields:
        doc.add_paragraph('• ' + field)
    
    doc.add_heading('4.2 Индекси', level=2)
    doc.add_paragraph('Следните индекси са създадени за оптимизация на производителността:')
    indexes = [
        'users.email (Уникален)',
        'events.date',
        'events.event_type',
        'events.creator_email',
        'events.participants',
        'invitations.event_id',
        'invitations.invite_email',
        'invitations (invite_email, event_id) - Уникален съставен',
    ]
    for idx in indexes:
        doc.add_paragraph('• ' + idx)
    
    # ==================== 5. ОПИСАНИЕ НА МОДУЛИТЕ ====================
    doc.add_heading('5. Описание на модулите', level=1)
    
    doc.add_heading('5.1 main.py', level=2)
    doc.add_paragraph(
        'Входна точка на приложението. Инициализира базата данни, създава диалоговия прозорец за вход '
        'и стартира главни�� прозорец след успешна идентификация.'
    )
    
    doc.add_heading('5.2 main_window.py', level=2)
    doc.add_paragraph(
        'Съдържа класа EventPlannerApp, която управлява главния прозорец на приложението. '
        'Включва странична навигация, превключване на изгледи и автоматично опресняване.'
    )
    
    doc.add_heading('5.3 login_window.py', level=2)
    doc.add_paragraph(
        'Съдържа класа LoginDialog за потребителска идентификация и създаване на профил. '
        'Валидира формата на имейл и проверява за съществуващи потребители.'
    )
    
    doc.add_heading('5.4 views.py', level=2)
    doc.add_paragraph('Съдържа три класа за изгледи:')
    views = [
        'EventsView: Показва събития на потребителя (създадени и поканени) в таблица',
        'InvitationsView: Показва чакащите покани като карти с Приеми/Откажи',
        'UsersView: Списък на всички потребители с функционалност за поканване',
    ]
    for view in views:
        doc.add_paragraph('• ' + view)
    
    doc.add_heading('5.5 dialogs.py', level=2)
    doc.add_paragraph('Съдържа функции за диалогови прозорци за CRUD операции:')
    dialogs = [
        'create_add_user_dialog(): Форма за добавяне на нов потребител',
        'create_add_event_dialog(): Форма за създаване на събитие',
        'create_edit_event_dialog(): Форма за редактиране на събитие',
        'create_invite_dialog(): Покане на потребител към събитие',
    ]
    for dlg in dialogs:
        doc.add_paragraph('• ' + dlg)
    
    doc.add_heading('5.6 models.py', level=2)
    doc.add_paragraph('Съдържа класове за модели на данни:')
    models = [
        'User: name, surname, email, created_at',
        'Event: title, description, date, creator_email, event_type, group_name, participants, created_at',
        'Invitation: event_id, invite_email, status, created_at',
    ]
    for model in models:
        doc.add_paragraph('• ' + model)
    
    doc.add_heading('5.7 repository.py', level=2)
    doc.add_paragraph('Съдържа repository класове за операции с базата данни:')
    repos = [
        'EventRepository: create, get_all, get_by_creator, get_invited_events, update, delete',
        'UserRepository: create, get_by_email, get_by_id, get_all, exists',
        'InvitationRepository: create_invitations, accept, decline, get_pending',
    ]
    for repo in repos:
        doc.add_paragraph('• ' + repo)
    
    # ==================== 6. ДИЗАЙН НА ПОТРЕБИТЕЛСКИЯ ИНТЕРФЕЙС ====================
    doc.add_heading('6. Дизайн на потребителският интерфейс', level=1)
    
    doc.add_heading('6.1 Прозорец за вход', level=2)
    doc.add_paragraph('Компоненти:')
    login_components = [
        'Заглавен надпис: "Event Planner"',
        'Поднадпис: "Welcome!"',
        'Поле за имейл',
        'Бутон "Create Account"',
        'Бутон "Login"',
    ]
    for comp in login_components:
        doc.add_paragraph('• ' + comp)
    
    doc.add_heading('6.2 Главен прозорец - разположение', level=2)
    doc.add_paragraph('Главният прозорец се състои от две основни области:')
    layout = [
        'Странична лента (220px ширина): Информация за потребител, бутони за навигация, изход',
        'Контейнер за съдържание: Динамичен контейнер за изгледи на Събития/Покани/Потребители',
    ]
    for item in layout:
        doc.add_paragraph('• ' + item)
    
    doc.add_heading('6.3 Цветова схема', level=2)
    colors = [
        'Фон на заглавната част: #1a1a2e',
        'Фон на страничната лента: #16213e',
        'Акцентен цвят: #0f3460',
        'Осветен цвят: #e94560',
        'Успешен цвят: #00d9a5',
        'Светъл текст: #eaeaea',
        'Тъмен текст: #2c3e50',
    ]
    for color in colors:
        doc.add_paragraph('• ' + color)
    
    # ==================== 7. ФУНКЦИОНАЛНОСТ ====================
    doc.add_heading('7. Спецификация на функционалността', level=1)
    
    doc.add_heading('7.1 Регистрация на потребител', level=2)
    doc.add_paragraph(
        'Потребителите могат да създадат профил, като предоставят име, фамилия и имейл. '
        'Имейлът трябва да бъде уникален и да съдържа символа "@". При регистрация, '
        'потребителят автоматично влиза в системата.'
    )
    
    doc.add_heading('7.2 Идентификация на потребител', level=2)
    doc.add_paragraph(
        'Потребителите влизат с имейл адреса си. Не се изисква парола. '
        'Системата извлича записа на потребителя от MongoDB чрез имейл.'
    )
    
    doc.add_heading('7.3 Управление на събития', level=2)
    doc.add_paragraph('CRUD операции ��ъс събития:')
    event_ops = [
        'Създай: Добави ново събитие със заглавиe, описание, дата, тип, участници',
        'Чети: Прегледай всички събития (създадени и поканени)',
        'Актуализирай: Промени детайлите за събитие (само от създателя)',
        'Изтрий: Премахни събитие и свързаните покани (само от създателя)',
    ]
    for op in event_ops:
        doc.add_paragraph('• ' + op)
    
    doc.add_heading('7.4 Система за покани', level=2)
    doc.add_paragraph(
        'При създаване на събитие с участници, системата автоматично създава '
        'покани за всеки участник. Поканите имат три състояния: чакащо, прието, отказано. '
        'Приетите покани правят събитията видими в календарите на потребителите.'
    )
    
    doc.add_heading('7.5 Автоматично опресняване', level=2)
    doc.add_paragraph(
        'Приложението автоматично опреснява данните на всеки 5 секунди чрез QTimer, '
        'осигурявайки на потребителите да виждат актуализации от други сесии без ръчно опресняване.'
    )
    
    # ==================== 8. ПОТОК НА ДАННИТЕ ====================
    doc.add_heading('8. Диаграма на потока от данни', level=1)
    
    doc.add_paragraph('Следното описва потока от данни за ключови операции:')
    
    doc.add_heading('8.1 Поток на вход', level=2)
    doc.add_paragraph(
        'Потребител въвежда имейл → LoginDialog.do_login() → UserRepository.get_by_email() '
        '→ MongoDB заявка → Връщане на обект Потребител → Успех: Стартиране на EventPlannerApp'
    )
    
    doc.add_heading('8.2 Поток на създаване на събитие', level=2)
    doc.add_paragraph(
        'Потребител попълва формуляр → create_add_event_dialog() → EventRepository.create() '
        '→ Създаване на документ Събитие → Създаване на документи Покана → Опресняване на изглед'
    )
    
    doc.add_heading('8.3 Поток на приемане на покана', level=2)
    doc.add_paragraph(
        'Потребител кликва Приеми → InvitationRepository.accept() → Обновяване на статус в MongoDB '
        '→ Събитието вече е видимо в събитията на потребителя → Опресняване на InvitationsView'
    )
    
    # ==================== 9. РЪКОВОДСТВО ЗА ИНСТАЛАЦИЯ ====================
    doc.add_heading('9. Ръководство за инсталация', level=1)
    
    doc.add_heading('9.1 Предпоставки', level=2)
    prereq = [
        'Python 3.8 или по-висока инсталиран',
        'MongoDB сървър инсталиран и работещ',
    ]
    for p in prereq:
        doc.add_paragraph('• ' + p)
    
    doc.add_heading('9.2 Стъпки за инсталация', level=2)
    steps = [
        '1. Разархивирай файловете на проекта на желаното място',
        '2. Отвори терминал/команден ред в директорията на проекта',
        '3. Създай виртуална среда: python -m venv .venv',
        '4. Активирай виртуалната среда: .venv\\Scripts\\activate (Windows)',
        '5. Инсталирай зависимостите: pip install -r requirements.txt',
        '6. Увери се, че MongoDB работи на localhost:27017',
        '7. Стартирай приложението: python main.py (или run.bat на Windows)',
    ]
    for step in steps:
        doc.add_paragraph(step)
    
    doc.add_heading('9.3 Настройка на MongoDB', level=2)
    doc.add_paragraph(
        'Увери се, че MongoDB е инсталиран и работи. Приложението се свързва към '
        'mongodb://localhost:27017/ и създава база данни с име "event_planner". '
        'Колекциите и индексите се създават автоматично при първо стартиране.'
    )
    
    # ==================== 10. РЪКОВОДСТВО ЗА ПОТРЕБИТЕЛЯ ====================
    doc.add_heading('10. Ръководство за потребителя', level=1)
    
    doc.add_heading('10.1 Започване', level=2)
    manual_steps = [
        'Стартирай приложението',
        'Кликни "Create Account" за нови потребители',
        'Въведи име, фамилия и имейл',
        'Кликни "Create Account"',
        'За съществуващи потребители, въведи имейл и кликни "Login"',
    ]
    for i, step in enumerate(manual_steps, 1):
        doc.add_paragraph(f'{i}. {step}')
    
    doc.add_heading('10.2 Създаване на събитие', level=2)
    create_steps = [
        'Кликни бутона "+ New Event"',
        'Въведи заглавиe на събитието (задължително)',
        'Добави описание (опционално)',
        'Избери дата и час',
        'Избери тип на събитието (лично/група)',
        'Добави име на групата ако типът е група',
        'Въведи имейли на участници (разделени със запетая)',
        'Кликни "Create Event"',
    ]
    for i, step in enumerate(create_steps, 1):
        doc.add_paragraph(f'{i}. {step}')
    
    doc.add_heading('10.3 Управление на покани', level=2)
    doc.add_paragraph(
        'Отиди в раздела "Invitations", за да видиш чакащите покани. '
        'Кликни "Accept", за да добавиш събитието към календара си, или "Decline", за да откажеш.'
    )
    
    doc.add_heading('10.4 Покане на потребители', level=2)
    doc.add_paragraph(
        'Отиди в раздела "Users", намери потребителя и кликни бутона "Invite". '
        'Избери събитие от създадените от теб събития, за да го поканиш.'
    )
    
    # ==================== 11. ЗАКЛЮЧЕНИЕ ====================
    doc.add_heading('11. Заключение', level=1)
    doc.add_paragraph(
        'Приложението Event Planner демонстрира ефективно използване на Python и PyQt6 '
        'за изграждане на десктоп GUI приложения с MongoDB като опорна база данни. '
        'Приложението внедрява ключови софтуерни инженерни концепции включително MVC архитектура, '
        'дизайн на база данни и разработка на потребителски интерфейс. Модулната структура позволява '
        'лесно поддърждане и бъдещи подобрения.'
    )
    
    # ==================== 12. ИЗТОЧНИЦИ ====================
    doc.add_heading('12. Източници', level=1)
    refs = [
        'PyQt6 Документация: https://doc.qt.io/qtforpython/',
        'MongoDB Python Driver: https://pymongo.readthedocs.io/',
        'Официална документация на Python: https://docs.python.org/',
    ]
    for ref in refs:
        doc.add_paragraph(ref, style='List Bullet')
    
    # Запазване
    doc.save('Event_Planner_Technical_Documentation.docx')
    print('Documentation generated: Event_Planner_Technical_Documentation.docx')

if __name__ == "__main__":
    try:
        create_docs()
    except ImportError:
        print('Инсталиране на python-docx...')
        import subprocess
        subprocess.run(['pip', 'install', 'python-docx'])
        create_docs()