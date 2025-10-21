FROM python:3.12

WORKDIR /app

RUN pip install python-dotenv

COPY requirements.txt /app/requirements.txt
COPY requirements-ci.txt /app/requirements-ci.txt
RUN pip install -r requirements-ci.txt

COPY . /app

CMD run.py
