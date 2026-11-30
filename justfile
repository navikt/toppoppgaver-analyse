# list recipes
@default:
    just --list

# install and compile requirements txt files for main and dev dependencies
@install:
    mkdir -p requirements
    mkdir -p data
    uv sync --frozen
    uv export --frozen --no-dev --no-hashes --format requirements-txt -o requirements/main.txt
    uv export --frozen --only-group dev --no-hashes --format requirements-txt -o requirements/dev.txt

# install editable version for local development
@edit-install:
    uv pip install -e .

# update dependencies in lockfile
@update:
    uv sync --upgrade
    uv export --frozen --no-dev --no-hashes --format requirements-txt -o requirements/main.txt
    uv export --frozen --only-group dev --no-hashes --format requirements-txt -o requirements/dev.txt

# check for type errors
@check:
    ruff check

# format code
@format:
    ruff format


# run all tests with pytest
@run_tests:
    pytest tests/ -v
