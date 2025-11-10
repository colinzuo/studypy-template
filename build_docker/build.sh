#!/bin/bash
private_register_name=$REGISTRY_HUB

BASEDIR=$(dirname "$0")

docker_image_name=studypy

echo docker build -t $private_register_name/$docker_image_name:$1 --build-arg REGISTRY_HUB=$REGISTRY_HUB -f ${BASEDIR}/Dockerfile .
docker build -t $private_register_name/$docker_image_name:$1 --build-arg REGISTRY_HUB=$REGISTRY_HUB -f ${BASEDIR}/Dockerfile .

echo built $private_register_name/$docker_image_name:$1

#echo docker push $private_register_name/$docker_image_name:$1
#docker push $private_register_name/$docker_image_name:$1
