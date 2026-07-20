from pathlib import Path
from tomllib import load


def load_project_metadata():
    path = Path('pyproject.toml').resolve()
    with open(path, 'rb') as pyproject_file:
        pyproject_data = load(pyproject_file)

    name = pyproject_data.get('project', {}).get('name')
    description = pyproject_data.get('project', {}).get('description')
    version = pyproject_data.get('project', {}).get('version')
    return name, description, version
