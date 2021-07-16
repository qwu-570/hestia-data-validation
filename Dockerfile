FROM python:3.7

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install -r requirements.txt

COPY requirements-ci.txt /app/requirements-ci.txt
RUN pip install -r requirements-ci.txt

COPY . /app

CMD run.py
