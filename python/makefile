image_name:=hello-python
tag:=test
container_project_dir:=/home/my_project
host_project_dir:=/home/sileyeba/Projects/docker_101/python

init:
	docker build -t $(image_name):$(tag) .

shell:
	docker run -v $(host_project_dir):$(container_project_dir) -it $(image_name):$(tag) bash

clean:
	docker rmi -f $(image_name):$(tag)	