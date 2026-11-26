
# Қоймадағы тауар қалдығын бақылау

## Жобаның мақсаты
Қоймадағы тауарларды тіркеу және олардың
қалған мөлшерін бақылау.

## Функциялары
- Тауарларды тіркеу
- Тауарлар тізімін көрсету
- Ең аз қор мөлшерін бақылау
- Қор аз болғанда ескерту шығару
- INFO және WARNING журналдарын жүргізу

## Технологиялар
- Python
- Django
- HTML және CSS
- SQLite
- PostgreSQL
- Render

## Іске қосу
1. pip install -r requirements.txt
2. .env.example негізінде .env файлын жасау
3. SECRET_KEY мәнін енгізу
4. python manage.py migrate
5. python manage.py runserver
