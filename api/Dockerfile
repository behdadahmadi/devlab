
#Python version
FROM python:3.13-slim

#Python settings for the container
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

#All commands run in the /app folderr
WORKDIR /app

#Copy requirements.txt (our packages)
COPY requirements.txt .
RUN pip install -r requirements.txt

#copy code
COPY . .

#Creating a user called appuser, to not run command by root users
RUN useradd --create-home --uid 10001 appuser
USER appuser

#Listening port
EXPOSE 8000

#Commands to run when container starts
CMD ["gunicorn", "config.wsgi:application" , "--bind", "0.0.0.0:8000" , "--workers" ,"2","--access-logfile" ,"-"]