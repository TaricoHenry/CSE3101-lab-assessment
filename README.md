# Tarico To- Do App

**CSE3101 · Lab Worksheet Assessment**  
**Student** — Tarico  Henry
**USI** - 1057554
**Tutor** — Sir Phillip Gajadhar

Switched it up and used postgreSQL instead of Maria. Trying something new. 

Personal note after doing this, Maria DB is superior to postgres because of how easy it is setup MAria in contrast to postgresto install.

This app is just a simple to-do app. Essentially there is just a shared list in postgres. An end user can add a taks, edit it. Open the task and read the details and even mark it as completed or not. 

Finally user can delete the task.



## How to run this app
once Django app is running open [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

We automatically redirect to the [task list](http://127.0.0.1:8000/tasks/). Reason being otherwise we were serving a 404 on application start up whihc is not nice.


## Run a fresh git clone

This assumes that you are using conda to manage your envs. IF you are using pip please use the pip equivalent commands. Also assumes you are using zsh and wezterm for your terminal emulator.

### 1. cd into the procject folder
```zsh
cd CSE3101-lab-assessment 
```

### 2. Install Python, PostgreSQL and the app dependencies and stuff

```zsh
conda create -n cse3101 --override-channels -c conda-forge python=3.12 pip postgresql=16
conda activate cse3101
python -m pip install -r requirements.txt
```

### 2. Create the local settings
We need to set up some configs. basically a pw for the DB and secret key to sign django to the db


Note we are SHOULD git ignore the `.env` file and the `.pgdata` database folder. 

But this is just a lab so we add it so it easier to run the app with a git clone

```zsh
(
  umask 077
  setopt noclobber
  python -c 'import secrets
for name in ("TODO_DB_PASSWORD", "DJANGO_SECRET_KEY"):
    print(f"export {name}={secrets.token_hex(32)}")' > .env
)
source .env
```

### 3. Set up PostgreSQL (This is the least fun part)

Start a local server on port 5433 or you can flip to any port you have free. Our simple account `todo_user` owns
`todo_db`.

```zsh
initdb -D .pgdata -E UTF8 --locale=C --auth-local=peer --auth-host=scram-sha-256
pg_ctl -D .pgdata -l .pgdata/server.log -o "-h 127.0.0.1 -p 5433 -k $PWD/.pgdata" start
psql -X -v ON_ERROR_STOP=1 -h "$PWD/.pgdata" -p 5433 -d postgres <<'SQL'
\getenv password TODO_DB_PASSWORD
CREATE ROLE todo_user LOGIN PASSWORD :'password';
CREATE DATABASE todo_db OWNER todo_user;
SQL
```

### 4. Create the tables, run the checks and start Django (here is where the real action starts)

This is where we do essentially an init of our application.

```zsh
python manage.py migrate
python manage.py check
python manage.py runserver 127.0.0.1:8000
```


## Code mapping for reference

| File | Purpose |
| --- | --- |
| [Project settings](todo_project/settings.py) | Registers my awesome app and connect to postgres |
| [Project URLs](todo_project/urls.py) and [task URLs](tasks/urls.py) | link the task taddy to a respective view |
| [Model](tasks/models.py) and [migration](tasks/migrations/0001_initial.py) | DML op create the table |
| [Form](tasks/forms.py) | form set up essentail enforce 150 char limit and accept the notes |
| [Views](tasks/views.py) | CRUD tasks and some error handling |
| [Templates](tasks/templates/tasks/) | Spin up the UI in the base.html file |
