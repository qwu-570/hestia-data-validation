FROM nikolaik/python-nodejs:python3.6-nodejs12

WORKDIR /app

COPY requirements-ci.txt /app/requirements.txt

RUN pip install -r requirements.txt
RUN pip install pytest-cov

COPY . /app

CMD pytest --cov-config=.coveragerc --cov-report term --cov-report html --cov=./ --cov-fail-under=95
