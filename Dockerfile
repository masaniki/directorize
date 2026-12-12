FROM python:3.11
COPY . /myapp
WORKDIR /myapp
CMD ["/bin/bash"]
# RUN pip install -r requirements.txt
