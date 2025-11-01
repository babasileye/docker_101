FROM pytorch/pytorch:2.7.0-cuda11.8-cudnn9-runtime

ARG PROJECT_DIR=/home/my_project

WORKDIR ${PROJECT_DIR}

ADD pyproject.toml .
ADD poetry.lock .

ENV POETRY_NO_INTERACTION=1 \
    POETRY_VIRTUALENVS_CREATE=True \
    POETRY_CACHE_DIR='/var/cache/pypoetry' \
    POETRY_HOME='/usr/local' \
    POETRY_VERSION=1.7.1

RUN pip install poetry==1.7.1 && \
    poetry install && \
    poetry run python -m ipykernel install --user --name python-docker

