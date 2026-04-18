-include .env
CI_PIPELINE_ID ?= latest
APP_NAME=$(REPOSITORY_URL)/ci/deps_tabular_layout:$(CI_PIPELINE_ID)
PROJECT_DIRECTORY_NAME=deps_tabular_layout
HOST_UID=$(shell id -u ${USER})
HOST_GID=$(shell id -g ${USER})
HOST_UGID=$(HOST_UID):$(HOST_GID)

NO_DEV_DOCKER_IMAGE = tabular_layout
DEV_DOCKER_IMAGE=$(APP_NAME)

REQUIREMENTS_TXT_VOLUME_PASSING = -v '$(shell pwd)/requirements.txt:/app/requirements.txt'
PROJECT_DIRECTORY_VOLUME_PASSING = -v '$(shell pwd)/$(PROJECT_DIRECTORY_NAME):/app/$(PROJECT_DIRECTORY_NAME)'
TESTS_VOLUME_PASSING = -v '$(shell pwd)/tests:/app/tests'
PYPROJECT_VOLUME_PASSING = -v '$(shell pwd)/pyproject.toml:/app/pyproject.toml'
SETUP_CFG_VOLUME_PASSING = -v '$(shell pwd)/setup.cfg:/app/setup.cfg'

.PHONY: build-tests
build-tests:
	@#@ Build project for tests
	docker build --target develop --build-arg REPOSITORY_URL=${REPOSITORY_URL} -t $(APP_NAME) .

.PHONY: poetry-bash
poetry-bash:
	@#@ Run poetry environment
	docker build --target develop -t $(APP_NAME) .
	docker run -v $(PWD):/app --rm -it $(APP_NAME) bash

.PHONY: mypy-check
mypy-check:
	@#@ Run typechecking using mypy
	docker run -t --rm $(APP_NAME) mypy deps_tabular_layout/

.PHONY: lint
lint:
	@#@ Run linter
	docker run -t --rm $(APP_NAME) flake8 deps_tabular_layout/

.PHONY: format
format:
	@#@ Run formatting using black and isort
	docker run -u $(HOST_UGID) $(PROJECT_DIRECTORY_VOLUME_PASSING) $(TESTS_VOLUME_PASSING) $(PYPROJECT_VOLUME_PASSING) --rm -it $(APP_NAME) \
		sh -c "black --config pyproject.toml . && isort --settings-path pyproject.toml ."

.PHONY: format-check
format-check:
	@#@ Run formatting using black and isort
	docker run  -t --rm $(APP_NAME) \
		sh -c "black --config pyproject.toml --check . && isort --settings-path pyproject.toml --check ."

.PHONY: tests
tests: | build-tests
	docker run -t --rm $(APP_NAME) coverage run -m pytest -vv tests/

.PHONY: tests-with-coverage
tests-with-coverage:
	@#@ Test coverage
	docker run -t --rm $(APP_NAME) sh -c "coverage run -m pytest tests/ && coverage report -m"

.PHONY: shell
shell:
	@#@ Open poetry shell
	docker run $(PROJECT_DIRECTORY_VOLUME_PASSING) $(TESTS_VOLUME_PASSING) $(PYPROJECT_VOLUME_PASSING) $(SETUP_CFG_VOLUME_PASSING) --rm -it $(APP_NAME) bash

.PHONY: ci
ci: | build-tests format-check lint mypy-check tests-with-coverage requirements-lock
	@#@ Run CI checks
	@echo "Done"

.PHONY: build-no-dev
build-no-dev:
	docker build --cache-from $(APP_NAME) --build-arg REPOSITORY_URL=${REPOSITORY_URL} --target build -t $(NO_DEV_DOCKER_IMAGE):latest .

.PHONY: requirements-lock
requirements-lock: | build-no-dev
	docker run -t --rm $(REQUIREMENTS_TXT_VOLUME_PASSING) $(NO_DEV_DOCKER_IMAGE) \
		sh -c "pip list --format=freeze > requirements.txt"
