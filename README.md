# 1. Create and activate a new conda environment

```
conda create -n blango python=3.11
conda activate blango
````

# 2. Install Django (no requirements.txt in the project, so just Django itself)

```pip install django```



# 3. From the project root, set up the database and start the server

create a superuser first with `python manage.py createsuperuser`

```
cd /Users/alvaro/Workspace/blango
python manage.py migrate
python manage.py runserver
```
The app is then available at http://127.0.0.1:8000/ and the Django admin at http://127.0.0.1:8000/admin/.

