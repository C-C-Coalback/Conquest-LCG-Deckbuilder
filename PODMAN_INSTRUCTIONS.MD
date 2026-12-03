#### NOTE: If you have Docker instead, you can simply replace 'podman' with 'docker' in these instructions and be sure to have right root permissions.
#### NOTE: This site is tested with python 3.13, use that for best results.

To run the Conquest-LCG-Deckbuilder site locally in a rootless podman container;

Open up a command terminal. In it:

Git clone the repo and cd into it. To do this you can run

~~~
git clone https://github.com/C-C-Coalback/Conquest-LCG-Deckbuilder conquestdbrepo
cd conquestdbrepo
~~~

From inside our `conquestdbrepo` directory, we create new temporary container;

~~~
podman run --rm -it --network=host -v ${PWD}:/app -w /app -p 8000:8000 docker.io/python:3.13-alpine ash
~~~

# From within the new container, we run;

```
apk add --no-cache gcc g++ musl-dev linux-headers gfortran openblas-dev postgresql-dev python3-dev openblas libpq
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install --upgrade pip
pip install --no-binary=pandas pandas==2.3.0
cd conquestdb
python manage.py makemigrations
python manage.py migrate
```

As we are running this for the first time, we need to populate the models with the card data/rules clarifications data.
Still inside the container, run;
```
python manage.py import_cards conquestdb_card_data.csv
python manage.py import_cards conquest_planet_data.csv
python manage.py import_rules rules/
```

# Now, you can start the site, there are no tests to run (yet).
`daphne -b 0.0.0.0 -p 8000 conquestdb.asgi:application`

Use CTRL+C to exit the app.

### To exit the container.
`exit`

# To start the site again in a single command, you can use:

Start from the root `conquestdbrepo` directory.

```
podman run --rm -it --network=host -v ${PWD}:/app -w /app -p 8000:8000 docker.io/python:3.13-alpine ash -c \
"apk add --no-cache openblas libpq libstdc++ libgcc gfortran openblas-dev && \
source .venv/bin/activate && \
cd conquestdb && \
daphne -b 0.0.0.0 -p 8000 conquestdb.asgi:application"
```
